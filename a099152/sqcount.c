/* sqcount: the number of placements of n rooks with one diagonal ("semi-queens") on an n x n board, OEIS A099152.
   The number of permutations p in which all differences p(i) - i are distinct.

   Method (the ColorSplit idea of splitting, carried over to one diagonal).
   The diagonals c - r are split into three parts: the upper ones (d >= 1), the main one (d = 0) and the lower ones (d <= -1).
   Queens of the upper and of the lower part never attack each other along a diagonal; they interact only through rows and columns.
   F(R,C) = the number of placements on the upper diagonals with the set of rows R and the set of columns C.
   After transposition the lower part is counted by the same function F.  Hence

      a(n) = sum over (R,C):  F(R,C) * [ F(not C, not R)  +  sum over r outside R and outside C:  F(not C minus r, not R minus r) ].

   The first term counts the placements without a queen on the main diagonal, the second those with one queen (r, r).
   F is computed diagonal by diagonal from the farthest (d = n-1) to the nearest (d = 1); placements with the same (R,C)
   are merged.  The states are split into "buckets" (layer d, number of queens j, sum of offsets s);
   a bucket is discarded as a whole if its sum of offsets cannot be completed.  The buckets are kept on disk,
   with one bucket per thread in memory at a time.  The symmetry (r,c) -> (n-1-c, n-1-r) preserves every diagonal;
   one representative of each pair is stored.

   Large buckets are split into P parts by the value of a hash, so that one part fits in memory.

   Usage:  ./sqcount n work_folder [threads [P [threshold]]]
      P is the number of parts of a bucket (a power of two, 1 by default); threshold is how many records may be kept
      in memory as one piece (12 million by default, about 0.5 GB per thread).
   The total and the partial sums (j, s, without a queen on the main diagonal, with a queen on it) are written to work_folder/result_n.txt.
   A repeated run continues from the last finished value of s. */
#define _GNU_SOURCE
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <sys/stat.h>
#include <unistd.h>
#include <omp.h>
typedef unsigned __int128 u128;
typedef struct { uint64_t k, v; } ent;
typedef struct { ent *t; uint64_t cap, cnt; } map;
#define MAXS 1024
static int n, nthreads = 1, P = 1;
static uint64_t BIG = 12000000;
static long long disk_now, disk_peak;
static uint32_t full;
static char dir[400];
static unsigned char ok[36][36][MAXS];
static uint8_t rev8[256];
static void die(const char *m) { fprintf(stderr, "ERROR: %s\n", m); exit(2); }
static inline uint32_t revn(uint32_t x) { uint32_t y = ((uint32_t)rev8[x & 255] << 24) | ((uint32_t)rev8[(x >> 8) & 255] << 16) | ((uint32_t)rev8[(x >> 16) & 255] << 8) | rev8[x >> 24]; return y >> (32 - n); }
static inline uint64_t pack(uint32_t R, uint32_t C) { return (uint64_t)R | ((uint64_t)C << 32); }
/* With the compile flag -DNOSYM the symmetry is not used: all states are stored.  This is a separate path
   of computation for a cross-check (twice as many states, the same answer and the same partial sums). */
#ifdef NOSYM
static inline uint64_t canon(uint64_t key) { return key; }
#else
static inline uint64_t canon(uint64_t key) { uint64_t a = pack(revn((uint32_t)(key >> 32)), revn((uint32_t)key)); return a < key ? a : key; }
#endif
static inline uint64_t hsh(uint64_t x) { x ^= x >> 33; x *= 0xff51afd7ed558ccdULL; x ^= x >> 33; x *= 0xc4ceb9fe1a85ec53ULL; x ^= x >> 33; return x; }
static void minit(map *m, uint64_t cap) { uint64_t c = 64; while (c < cap) c <<= 1; m->cap = c; m->cnt = 0; m->t = calloc(c, sizeof(ent)); if (!m->t) die("out of memory"); }
static void madd_h(map *m, uint64_t key, uint64_t v, uint64_t h);
static void mgrow(map *m) { map o = *m; minit(m, o.cap * 2); for (uint64_t i = 0; i < o.cap; i++) if (o.t[i].k) madd_h(m, o.t[i].k - 1, o.t[i].v, hsh(o.t[i].k - 1)); free(o.t); }
static void madd_h(map *m, uint64_t key, uint64_t v, uint64_t h) {
    if (m->cnt * 10 >= m->cap * 7) mgrow(m);
    uint64_t i = h & (m->cap - 1);
    for (;;) { ent *e = &m->t[i];
        if (!e->k) { e->k = key + 1; e->v = v; m->cnt++; return; }
        if (e->k == key + 1) { if (__builtin_add_overflow(e->v, v, &e->v)) die("overflow of a 64-bit counter"); return; }
        i = (i + 1) & (m->cap - 1); }
}
/* queue of delayed insertions: the address of the slot is requested in advance */
#define RING 16
typedef struct { uint64_t k, v, h; } pend;
typedef struct { pend q[RING]; int pos, fill; } ring;
static inline void rpush(map *m, ring *g, uint64_t k, uint64_t v, uint64_t h) {
    __builtin_prefetch(&m->t[h & (m->cap - 1)]);
    if (g->fill == RING) { pend *o = &g->q[g->pos]; madd_h(m, o->k, o->v, o->h); } else g->fill++;
    g->q[g->pos].k = k; g->q[g->pos].v = v; g->q[g->pos].h = h; g->pos = (g->pos + 1) & (RING - 1);
}
static inline void rflush(map *m, ring *g) { for (int i = 0; i < g->fill; i++) { pend *o = &g->q[(g->pos - 1 - i) & (RING - 1)]; madd_h(m, o->k, o->v, o->h); } g->fill = 0; g->pos = 0; }
static inline uint64_t mget_h(const map *m, uint64_t key, uint64_t h) { uint64_t i = h & (m->cap - 1); for (;;) { const ent *e = &m->t[i]; if (!e->k) return 0; if (e->k == key + 1) return e->v; i = (i + 1) & (m->cap - 1); } }
static inline unsigned partof(uint64_t h) { return (unsigned)(h >> 52) & (unsigned)(P - 1); }
static void bname(char *p, int d, int j, int s, int part) { sprintf(p, "%s/L%02d_J%02d_S%04d_P%03d.bin", dir, d, j, s, part); }
static uint64_t fcount(const char *p) { struct stat st; if (stat(p, &st)) return 0; return (uint64_t)st.st_size / sizeof(ent); }
static uint64_t bcount(int d, int j, int s) { uint64_t c = 0; char p[500]; for (int q = 0; q < P; q++) { bname(p, d, j, s, q); c += fcount(p); } return c; }
static void bunlink(int d, int j, int s) { char p[500]; for (int q = 0; q < P; q++) { bname(p, d, j, s, q); long long c = (long long)fcount(p) * (long long)sizeof(ent); if (c) { unlink(p); 
    #pragma omp atomic
    disk_now -= c; } } }
#define BUF 32768
/* writing a bucket in parts */
typedef struct { FILE **f; ent **buf; size_t *fill; char base[500]; uint64_t total; } pwriter;
static void pw_open(pwriter *w, const char *fmt_base) { w->f = calloc(P, sizeof(FILE *)); w->buf = calloc(P, sizeof(ent *)); w->fill = calloc(P, sizeof(size_t)); strcpy(w->base, fmt_base); w->total = 0; }
static inline void pw_put(pwriter *w, unsigned part, uint64_t k, uint64_t v) {
    if (!w->buf[part]) { w->buf[part] = malloc(BUF * sizeof(ent)); if (!w->buf[part]) die("out of memory"); }
    ent *e = &w->buf[part][w->fill[part]++]; e->k = k; e->v = v;
    if (w->fill[part] == BUF) {
        if (!w->f[part]) { char p[560]; sprintf(p, "%s_P%03d.bin.tmp", w->base, part); w->f[part] = fopen(p, "wb"); if (!w->f[part]) die("cannot create a bucket file"); }
        if (fwrite(w->buf[part], sizeof(ent), BUF, w->f[part]) != BUF) die("write to disk"); w->total += BUF; w->fill[part] = 0; }
}
/* close; if final, rename to the final names, otherwise keep the temporary ones (*.tmp) */
static void pw_close(pwriter *w, int final) {
    for (int q = 0; q < P; q++) {
        char p[560], p2[560]; sprintf(p, "%s_P%03d.bin.tmp", w->base, q); sprintf(p2, "%s_P%03d.bin", w->base, q);
        if (w->fill[q]) { if (!w->f[q]) { w->f[q] = fopen(p, "wb"); if (!w->f[q]) die("cannot create a bucket file"); }
            if (fwrite(w->buf[q], sizeof(ent), w->fill[q], w->f[q]) != w->fill[q]) die("write to disk"); w->total += w->fill[q]; }
        if (w->f[q]) { if (fclose(w->f[q])) die("write to disk"); if (final && rename(p, p2)) die("rename"); }
        free(w->buf[q]);
    }
    free(w->f); free(w->buf); free(w->fill);
}
/* children of a state along the diagonal d; emit(key, value) */
#ifdef NOSYM
#define SUCC(R, C, v, d, rowmask, EMIT) do { \
    uint32_t av_ = ~(R) & ~((C) >> (d)) & (rowmask); \
    while (av_) { int r_ = __builtin_ctz(av_); av_ &= av_ - 1; \
        uint64_t y_ = pack((R) | (1u << r_), (C) | (1u << (r_ + (d)))); EMIT(y_, (v)); } } while (0)
#else
#define SUCC(R, C, v, d, rowmask, EMIT) do { \
    int self_ = (revn(C) == (R)); uint32_t av_ = ~(R) & ~((C) >> (d)) & (rowmask); \
    while (av_) { int r_ = __builtin_ctz(av_); av_ &= av_ - 1; \
        uint32_t R2_ = (R) | (1u << r_), C2_ = (C) | (1u << (r_ + (d))); \
        uint64_t y_ = pack(R2_, C2_), ay_ = pack(revn(C2_), revn(R2_)); \
        if (self_) { if (y_ <= ay_) { EMIT(y_, (v)); } } \
        else if (y_ == ay_) { uint64_t v2_; if (__builtin_add_overflow((v), (v), &v2_)) die("overflow"); EMIT(y_, v2_); } \
        else { uint64_t z_ = y_ < ay_ ? y_ : ay_; EMIT(z_, (v)); } } } while (0)
#endif
static void load_into(map *M, ring *g, const char *path, ent *buf) {
    FILE *f = fopen(path, "rb"); if (!f) return; size_t got;
    while ((got = fread(buf, sizeof(ent), BUF, f)) > 0) for (size_t i = 0; i < got; i++) rpush(M, g, buf[i].k, buf[i].v, hsh(buf[i].k));
    fclose(f);
}
static void write_map(map *M, int d, int j, int s) {
    char base[500]; sprintf(base, "%s/L%02d_J%02d_S%04d", dir, d, j, s);
    pwriter w; pw_open(&w, base);
    for (uint64_t i = 0; i < M->cap; i++) if (M->t[i].k) { uint64_t k = M->t[i].k - 1; pw_put(&w, P == 1 ? 0 : partof(hsh(k)), k, M->t[i].v); }
    pw_close(&w, 1);
}
/* build the bucket (d, j, s) from the buckets of layer d+1 */
static uint64_t build(int d, int j, int s) {
    uint64_t n1 = bcount(d + 1, j, s), n2 = (j >= 1 && s >= d) ? bcount(d + 1, j - 1, s - d) : 0;
    if (!n1 && !n2) return 0;
    uint32_t rowmask = (uint32_t)((1ULL << (n - d)) - 1);
    ent *buf = malloc(BUF * sizeof(ent)); char path[560]; uint64_t cnt = 0; size_t got;
    if (P == 1 || n1 + 3 * n2 <= BIG) {                       /* entirely in memory */
        map M; minit(&M, (n1 + 2 * n2) * 2); ring g = { .pos = 0, .fill = 0 };
        for (int q = 0; q < P; q++) { bname(path, d + 1, j, s, q); load_into(&M, &g, path, buf); }
        #define EMIT1(K, V) rpush(&M, &g, (K), (V), hsh(K))
        if (n2) for (int q = 0; q < P; q++) {
            bname(path, d + 1, j - 1, s - d, q); FILE *f = fopen(path, "rb"); if (!f) continue;
            while ((got = fread(buf, sizeof(ent), BUF, f)) > 0) for (size_t i = 0; i < got; i++) { uint32_t R = (uint32_t)buf[i].k, C = (uint32_t)(buf[i].k >> 32); uint64_t v = buf[i].v; SUCC(R, C, v, d, rowmask, EMIT1); }
            fclose(f); }
        rflush(&M, &g); cnt = M.cnt; if (cnt) write_map(&M, d, j, s); free(M.t);
    } else {                                                  /* through temporary files, part by part */
        char tbase[500]; sprintf(tbase, "%s/T%02d_J%02d_S%04d", dir, d, j, s);
        pwriter w; pw_open(&w, tbase);
        #define EMIT2(K, V) pw_put(&w, partof(hsh(K)), (K), (V))
        if (n2) for (int q = 0; q < P; q++) {
            bname(path, d + 1, j - 1, s - d, q); FILE *f = fopen(path, "rb"); if (!f) continue;
            while ((got = fread(buf, sizeof(ent), BUF, f)) > 0) for (size_t i = 0; i < got; i++) { uint32_t R = (uint32_t)buf[i].k, C = (uint32_t)(buf[i].k >> 32); uint64_t v = buf[i].v; SUCC(R, C, v, d, rowmask, EMIT2); }
            fclose(f); }
        pw_close(&w, 0);
        char obase[500]; sprintf(obase, "%s/L%02d_J%02d_S%04d", dir, d, j, s);
        for (int q = 0; q < P; q++) {
            char tp[560]; sprintf(tp, "%s_P%03d.bin.tmp", tbase, q); bname(path, d + 1, j, s, q);
            uint64_t a = fcount(path), b = fcount(tp); if (!a && !b) continue;
            map M; minit(&M, (a + b / 2) * 2); ring g = { .pos = 0, .fill = 0 };
            load_into(&M, &g, path, buf); load_into(&M, &g, tp, buf); rflush(&M, &g); unlink(tp);
            char op[560], op2[560]; sprintf(op, "%s_P%03d.bin.tmp", obase, q); sprintf(op2, "%s_P%03d.bin", obase, q);
            FILE *f = fopen(op, "wb"); if (!f) die("cannot create a bucket file"); size_t bf = 0;
            for (uint64_t i = 0; i < M.cap; i++) if (M.t[i].k) { buf[bf].k = M.t[i].k - 1; buf[bf].v = M.t[i].v; if (++bf == BUF) { if (fwrite(buf, sizeof(ent), bf, f) != bf) die("write to disk"); bf = 0; } }
            if (bf && fwrite(buf, sizeof(ent), bf, f) != bf) die("write to disk");
            if (fclose(f)) die("write to disk"); if (rename(op, op2)) die("rename");
            cnt += M.cnt; free(M.t);
        }
    }
    free(buf);
    long long bytes = (long long)cnt * (long long)sizeof(ent);
    #pragma omp critical(disk)
    { disk_now += bytes; if (disk_now > disk_peak) disk_peak = disk_now; }
    return cnt;
}
/* join: the bucket (1, j, s) with the buckets (1, n-j, s) and (1, n-j-1, s) */
typedef struct { uint64_t k, v, h; unsigned w; } probe;
static void joinb(int j, int s, u128 *S1, u128 *S2) {
    *S1 = *S2 = 0; uint64_t nx = bcount(1, j, s); if (!nx) return;
    ent *buf = malloc(BUF * sizeof(ent)); char path[560]; size_t got;
    for (int pass = 0; pass < 2; pass++) {
        int jj = n - j - pass; if (jj < 0) continue; uint64_t ny = bcount(1, jj, s); if (!ny) continue;
        int whole = (P == 1 || ny <= BIG); u128 acc = 0;
        for (int part = 0; part < (whole ? 1 : P); part++) {
            map M; ring g = { .pos = 0, .fill = 0 };
            if (whole) { minit(&M, ny * 2); for (int q = 0; q < P; q++) { bname(path, 1, jj, s, q); load_into(&M, &g, path, buf); } }
            else { bname(path, 1, jj, s, part); uint64_t c = fcount(path); if (!c) continue; minit(&M, c * 2); load_into(&M, &g, path, buf); }
            rflush(&M, &g);
            probe pq[RING]; int pp = 0, pf = 0;
            #define PROBE(K, V, W) do { uint64_t k_ = canon(K); uint64_t h_ = hsh(k_); if (whole || partof(h_) == (unsigned)part) { \
                __builtin_prefetch(&M.t[h_ & (M.cap - 1)]); \
                if (pf == RING) { probe *o = &pq[pp]; uint64_t fv = mget_h(&M, o->k, o->h); if (fv) acc += (u128)o->v * fv * o->w; } else pf++; \
                pq[pp].k = k_; pq[pp].v = (V); pq[pp].h = h_; pq[pp].w = (W); pp = (pp + 1) & (RING - 1); } } while (0)
            for (int q = 0; q < P; q++) {
                bname(path, 1, j, s, q); FILE *f = fopen(path, "rb"); if (!f) continue;
                while ((got = fread(buf, sizeof(ent), BUF, f)) > 0) for (size_t i = 0; i < got; i++) {
                    uint32_t R = (uint32_t)buf[i].k, C = (uint32_t)(buf[i].k >> 32); uint64_t v = buf[i].v;
                    uint32_t Rb = full & ~R, Cb = full & ~C;
#ifdef NOSYM
                    unsigned w = 1;
#else
                    unsigned w = (revn(C) == R) ? 1 : 2;
#endif
                    if (pass == 0) PROBE(pack(Cb, Rb), v, w);
                    else { uint32_t fp = Rb & Cb; while (fp) { uint32_t b = fp & -fp; fp ^= b; PROBE(pack(Cb ^ b, Rb ^ b), v, w); } }
                }
                fclose(f);
            }
            for (int i = 0; i < pf; i++) { probe *o = &pq[(pp - 1 - i) & (RING - 1)]; uint64_t fv = mget_h(&M, o->k, o->h); if (fv) acc += (u128)o->v * fv * o->w; }
            free(M.t);
        }
        if (pass == 0) *S1 = acc; else *S2 = acc;
    }
    free(buf);
}
static void p128(char *out, u128 x) { char b[50]; int k = 49; b[k] = 0; if (!x) b[--k] = '0'; while (x) { b[--k] = '0' + (int)(x % 10); x /= 10; } strcpy(out, b + k); }
static u128 parse128(const char *s) { u128 x = 0; while (*s >= '0' && *s <= '9') x = x * 10 + (*s++ - '0'); return x; }
int main(int argc, char **argv) {
    if (argc < 3) { fprintf(stderr, "usage: %s n work_folder [threads [P [threshold]]]\n", argv[0]); return 1; }
    n = atoi(argv[1]); if (n < 1 || n > 31) die("need 1 <= n <= 31");
    snprintf(dir, sizeof dir, "%s", argv[2]); mkdir(dir, 0755);
    if (argc > 3) nthreads = atoi(argv[3]); omp_set_num_threads(nthreads);
    if (argc > 4) P = atoi(argv[4]); if (P < 1 || P > 512 || (P & (P - 1))) die("P must be a power of two from 1 to 512");
    if (argc > 5) BIG = strtoull(argv[5], NULL, 10);
    full = (uint32_t)((1ULL << n) - 1);
    for (int i = 0; i < 256; i++) { int r = 0; for (int b = 0; b < 8; b++) if (i >> b & 1) r |= 1 << (7 - b); rev8[i] = (uint8_t)r; }
    /* can it be completed: layer d (diagonals n-1..d done, d-1..1 left), j queens, sum s */
    int smax = 0;
    for (int d = 1; d <= n; d++) for (int j = 0; j <= n; j++) for (int q = 0; q <= d - 1 && j + q <= n; q++) {
        int jf = j + q, m = n - jf;
        long addmin = (long)q * (q + 1) / 2, addmax = (long)q * (2 * d - q - 1) / 2;
        for (int alt = 0; alt < 2; alt++) {              /* partner: m queens (no queen on the main diagonal) or m-1 (with a queen) */
            int mm = m - alt; if (mm < 0) continue;
            long lo = (long)mm * (mm + 1) / 2, hi = (long)mm * (2 * n - mm - 1) / 2;   /* admissible final sum */
            long a = lo - addmax, b = hi - addmin; long self = (long)j * (j + 1) / 2; if (a < self) a = self; if (b >= MAXS) b = MAXS - 1;
            for (long s = a; s <= b; s++) { ok[d][j][s] = 1; if (d == 1 && s > smax) smax = (int)s; }
        }
    }
    char pres[500]; sprintf(pres, "%s/result_%d.txt", dir, n);
    int s0 = 0; u128 total = 0;
    { FILE *f = fopen(pres, "r"); long keep = 0; if (f) { char line[300]; while (fgets(line, sizeof line, f)) { int sd; char tb[100]; if (sscanf(line, "ROUND %d DONE %99s", &sd, tb) == 2) { s0 = sd + 1; total = parse128(tb); keep = ftell(f); } } fclose(f); if (truncate(pres, keep)) die("cannot truncate the result file"); } }
    if (s0 == 0) { char p[560]; ent e = { 0, 1 }; bname(p, n, 0, 0, P == 1 ? 0 : (int)partof(hsh(0))); FILE *f = fopen(p, "wb"); if (!f) die("cannot create a bucket"); fwrite(&e, sizeof e, 1, f); fclose(f); }
    else fprintf(stderr, "continuing from s = %d\n", s0);
    double t0 = omp_get_wtime(); uint64_t visited = 0, maxb = 0;
    for (int s = s0; s <= smax; s++) {
        uint64_t l1 = 0;
        for (int d = n - 1; d >= 1; d--) {
            #pragma omp parallel for schedule(dynamic, 1) reduction(+:visited, l1) reduction(max:maxb)
            for (int j = 0; j <= n; j++) if (ok[d][j][s]) { uint64_t c = build(d, j, s); visited += c; if (d == 1) l1 += c; if (c > maxb) maxb = c; }
        }
        static u128 S1[36], S2[36];
        #pragma omp parallel for schedule(dynamic, 1)
        for (int j = 0; j <= n; j++) joinb(j, s, &S1[j], &S2[j]);
        FILE *f = fopen(pres, "a"); if (!f) die("cannot open the result file");
        for (int j = 0; j <= n; j++) if (S1[j] || S2[j]) { char a[50], b[50]; p128(a, S1[j]); p128(b, S2[j]); fprintf(f, "SUM j=%d s=%d %s %s\n", j, s, a, b); total += S1[j] + S2[j]; }
        char tb[50]; p128(tb, total); fprintf(f, "ROUND %d DONE %s\n", s, tb); fflush(f); fsync(fileno(f)); fclose(f);
        for (int j = 0; j <= n; j++) bunlink(1, j, s);
        for (int l = 2; l <= n; l++) { int sd = s - (l - 1); if (sd < 0) continue; for (int j = 0; j <= n; j++) bunlink(l, j, sd); }
        if (l1 && (n >= 20)) fprintf(stderr, "s=%d/%d layer1=%llu total=%llu max.bucket=%llu disk=%.1f GB (max %.1f) time=%.0f s\n", s, smax, (unsigned long long)l1, (unsigned long long)visited, (unsigned long long)maxb, disk_now / 1e9, disk_peak / 1e9, omp_get_wtime() - t0);
    }
    char tb[50]; p128(tb, total);
    FILE *f = fopen(pres, "a"); fprintf(f, "RESULT n=%d a(n)=%s\n", n, tb); fclose(f);
    printf("n=%d a(n)=%s  states=%llu largest bucket=%llu disk up to %.2f GB time=%.1f s\n", n, tb, (unsigned long long)visited, (unsigned long long)maxb, disk_peak / 1e9, omp_get_wtime() - t0);
    return 0;
}
