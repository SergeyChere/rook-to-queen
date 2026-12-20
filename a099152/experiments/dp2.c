/* Experiment 2: the same count, but with pruning by the sum of offsets (P1) on every layer
   and with processing "by the number of queens" without copies of a layer.  Prints the sizes of the layers.
   Usage: ./dp2 n      (table A: diagonals >= 0; table B: diagonals >= 1, which is also the lower part after transposition) */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <time.h>
typedef unsigned __int128 u128;
typedef struct { uint64_t k, v; } ent;
typedef struct { ent *t; uint64_t cap, cnt; } map;
static inline uint64_t hsh(uint64_t x) { x ^= x >> 33; x *= 0xff51afd7ed558ccdULL; x ^= x >> 33; x *= 0xc4ceb9fe1a85ec53ULL; x ^= x >> 33; return x; }
static void minit(map *m, uint64_t cap) { m->cap = cap; m->cnt = 0; m->t = calloc(cap, sizeof(ent)); if (!m->t) { fprintf(stderr, "out of memory\n"); exit(1); } }
static void madd(map *m, uint64_t key, uint64_t v);
static void mgrow(map *m) { map o = *m; minit(m, o.cap * 2); for (uint64_t i = 0; i < o.cap; i++) if (o.t[i].k) madd(m, o.t[i].k - 1, o.t[i].v); free(o.t); }
static void madd(map *m, uint64_t key, uint64_t v) {
    if (m->cnt * 10 > m->cap * 6) mgrow(m);
    uint64_t i = hsh(key) & (m->cap - 1);
    for (;;) { if (!m->t[i].k) { m->t[i].k = key + 1; m->t[i].v = v; m->cnt++; return; } if (m->t[i].k == key + 1) { m->t[i].v += v; return; } i = (i + 1) & (m->cap - 1); }
}
static uint64_t mget(map *m, uint64_t key) { uint64_t i = hsh(key) & (m->cap - 1); for (;;) { if (!m->t[i].k) return 0; if (m->t[i].k == key + 1) return m->t[i].v; i = (i + 1) & (m->cap - 1); } }
static void print128(u128 x) { char b[50]; int k = 49; b[k] = 0; if (!x) b[--k] = '0'; while (x) { b[--k] = '0' + (int)(x % 10); x /= 10; } fputs(b + k, stdout); }
static int n;
static inline int possum(uint64_t x) { int s = 0; while (x) { s += __builtin_ctzll(x); x &= x - 1; } return s; }
static unsigned char ok[34][34][1100];   /* ok[d][j][s]: after layer d a state with j queens and sum s can still be completed */

/* the table with the smallest offset t (0 or 1); the complement must be placed with offsets >= 1-t */
static void build(int t, map *H /* H[j], j=0..n */, int verbose) {
    int tc = 1 - t;
    memset(ok, 0, sizeof ok);
    for (int d = t; d <= n; d++)            /* diagonals left: d - t  (d-1, ..., t) */
        for (int j = 0; j <= n; j++)
            for (int q = 0; q <= d - t && j + q <= n; q++) {
                int m = n - j - q;
                long need = (long)m * tc + (long)m * (m - 1) / 2, maxl = (long)m * (2 * n - m - 1) / 2;
                long minadd = (long)q * t + (long)q * (q - 1) / 2, maxadd = (long)q * (2 * d - q - 1) / 2;
                long lo = need - maxadd, hi = maxl - minadd; if (lo < 0) lo = 0; if (hi > 1099) hi = 1099;
                for (long s = lo; s <= hi; s++) ok[d][j][s] = 1;
            }
    for (int j = 0; j <= n; j++) minit(&H[j], 64);
    madd(&H[0], 0, 1);
    if (verbose) printf(" t=%d layers:", t);
    for (int d = n - 1; d >= t; d--) {
        uint64_t rowmask = (1ULL << (n - d)) - 1, tot = 0;
        for (int j = n - 1; j >= 0; j--) {
            map *S = &H[j]; uint64_t dead = 0;
            for (uint64_t i = 0; i < S->cap; i++) if (S->t[i].k) {
                uint64_t key = S->t[i].k - 1, R = key & 0xffffffffULL, C = key >> 32, v = S->t[i].v;
                int s = possum(C) - possum(R);
                if (ok[d][j + 1][s + d]) {
                    uint64_t av = ~R & ~(C >> d) & rowmask;
                    while (av) { int r = __builtin_ctzll(av); av &= av - 1; madd(&H[j + 1], (R | 1ULL << r) | ((C | 1ULL << (r + d)) << 32), v); }
                }
                if (!ok[d][j][s]) { S->t[i].v = 0; dead++; }
            }
            if (dead) { map o = *S; minit(S, 64); for (uint64_t i = 0; i < o.cap; i++) if (o.t[i].k && o.t[i].v) madd(S, o.t[i].k - 1, o.t[i].v); free(o.t); }
        }
        for (int j = 0; j <= n; j++) tot += H[j].cnt;
        if (verbose) printf(" %llu", (unsigned long long)tot);
    }
    if (verbose) printf("\n");
}
int main(int argc, char **argv) {
    n = atoi(argv[1]); uint64_t full = (1ULL << n) - 1;
    clock_t t0 = clock();
    static map A[34], B[34];
    printf("n=%d\n", n);
    build(0, A, 1); build(1, B, 1);
    u128 tot = 0; uint64_t live = 0, na = 0, nb = 0;
    for (int j = 0; j <= n; j++) { na += A[j].cnt; nb += B[j].cnt; }
    for (int j = 0; j <= n; j++) for (uint64_t i = 0; i < A[j].cap; i++) if (A[j].t[i].k) {
        uint64_t key = A[j].t[i].k - 1, R = key & 0xffffffffULL, C = key >> 32;
        uint64_t w = mget(&B[n - j], (full ^ C) | ((full ^ R) << 32));
        if (w) { live++; tot += (u128)A[j].t[i].v * w; }
    }
    printf(" a(n)="); print128(tot);
    printf("  final A=%llu B=%llu alive=%llu  time %.2f s\n", (unsigned long long)na, (unsigned long long)nb, (unsigned long long)live, (double)(clock() - t0) / CLOCKS_PER_SEC);
    return 0;
}
