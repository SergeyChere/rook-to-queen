/* Independent recount of T(n,h): number of permutations sigma of 0..n-1 such that
   for every pair of rows i<j with j-i<=h: sigma(j)-sigma(i) != (j-i)        (dirs>=1)
                                           sigma(j)-sigma(i) != -(j-i)       (dirs==2)
   Written from scratch for the audit of 19.12.2026 (not derived from range_counts/counts_range_dp.c).
   Row by row; state = (set of used columns, columns of the last h rows).
   Values are kept modulo 2^64 (default) or exactly in 128 bits (-DEXACT).
   usage: trange n h dirs [threads]                                                     */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <omp.h>

#ifdef EXACT
typedef unsigned __int128 val_t;
#else
typedef uint64_t val_t;
#endif

typedef struct { uint64_t *key; val_t *val; uint64_t cap, used; } tab_t;

static inline uint64_t mix(uint64_t x){ x ^= x >> 33; x *= 0xff51afd7ed558ccdULL; x ^= x >> 33;
  x *= 0xc4ceb9fe1a85ec53ULL; x ^= x >> 33; return x; }

static void tab_init(tab_t *t, uint64_t want){
  uint64_t cap = want < 1024 ? 1024 : want;
  t->cap = cap; t->used = 0;
  t->key = calloc(cap, sizeof(uint64_t)); t->val = malloc(cap * sizeof(val_t));
  if (!t->key || !t->val) { fprintf(stderr, "out of memory (cap=%llu)\n", (unsigned long long)cap); exit(2); }
}
static void tab_free(tab_t *t){ free(t->key); free(t->val); t->key = NULL; t->val = NULL; t->cap = 0; }

static inline void tab_add(tab_t *t, uint64_t k, val_t v){   /* k != 0 */
  uint64_t p = (uint64_t)(((unsigned __int128)mix(k) * t->cap) >> 64);   /* high bits choose the slot */
  for (;;) {
    uint64_t q = t->key[p];
    if (q == k) { t->val[p] += v; return; }
    if (q == 0) { t->key[p] = k; t->val[p] = v; t->used++;
      if (t->used * 10 > t->cap * 9) { fprintf(stderr, "table overflow\n"); exit(3); }
      return; }
    if (++p == t->cap) p = 0;
  }
}

static double binom(int n, int k){ double r = 1; for (int i = 1; i <= k; i++) r = r * (n - k + i) / i; return r; }

int main(int argc, char **argv){
  if (argc < 4) { fprintf(stderr, "usage: %s n h dirs [threads]\n", argv[0]); return 1; }
  int n = atoi(argv[1]), h = atoi(argv[2]), dirs = atoi(argv[3]);
  int T = argc > 4 ? atoi(argv[4]) : omp_get_max_threads();
  if (n < 1 || n > 23 || h < 0 || h > 8 || dirs < 1 || dirs > 2) { fprintf(stderr, "bad arguments\n"); return 1; }
  if (h > n - 1) h = n - 1;
  /* key: bit 63 set (so key != 0); bits 0..22 mask; then h fields of 5 bits: column of row i-1, i-2, ...; 31 = none */
  const uint64_t NONE = 31;
  tab_t *cur = malloc(T * sizeof(tab_t)), *nxt = malloc(T * sizeof(tab_t));
  for (int s = 0; s < T; s++) tab_init(&cur[s], 1024);
  uint64_t k0 = 1ULL << 63; for (int t = 0; t < h; t++) k0 |= NONE << (23 + 5 * t);
  tab_add(&cur[mix(k0) % T], k0, 1);
  uint64_t maxstates = 1;
  for (int i = 0; i < n; i++) {
    /* bound on the number of states of layer i+1 */
    double st = binom(n, i + 1); for (int t = 0; t < h && t < i + 1; t++) st *= (i + 1 - t);
    uint64_t want = (uint64_t)(st / T * 1.3) + 4096;
    for (int s = 0; s < T; s++) tab_init(&nxt[s], want);
    #pragma omp parallel num_threads(T)
    {
      int me = omp_get_thread_num();
      tab_t *dst = &nxt[me];
      for (int s = 0; s < T; s++) {
        tab_t *src = &cur[s];
        for (uint64_t p = 0; p < src->cap; p++) {
          uint64_t k = src->key[p]; if (!k) continue;
          val_t v = src->val[p];
          uint32_t mask = (uint32_t)(k & 0x7fffff);
          int last[8];
          for (int t = 0; t < h; t++) last[t] = (int)((k >> (23 + 5 * t)) & 31);
          for (int c = 0; c < n; c++) {
            if (mask >> c & 1) continue;
            int ok = 1;
            for (int t = 0; t < h; t++) {
              if (last[t] == 31) break;
              int d = c - last[t];
              if (d == t + 1 || (dirs == 2 && d == -(t + 1))) { ok = 0; break; }
            }
            if (!ok) continue;
            uint64_t nk = (1ULL << 63) | (uint64_t)(mask | (1u << c));
            if (h > 0) {
              nk |= (uint64_t)c << 23;
              for (int t = 1; t < h; t++) nk |= (uint64_t)last[t - 1] << (23 + 5 * t);
            }
            if ((int)(mix(nk) % T) != me) continue;
            tab_add(dst, nk, v);
          }
        }
      }
    }
    uint64_t tot = 0;
    for (int s = 0; s < T; s++) { tab_free(&cur[s]); cur[s] = nxt[s]; tot += cur[s].used; }
    if (tot > maxstates) maxstates = tot;
  }
  val_t total = 0;
  for (int s = 0; s < T; s++) for (uint64_t p = 0; p < cur[s].cap; p++) if (cur[s].key[p]) total += cur[s].val[p];
#ifdef EXACT
  char buf[64]; int L = 0; unsigned __int128 x = total; if (!x) buf[L++] = '0';
  while (x) { buf[L++] = '0' + (int)(x % 10); x /= 10; }
  printf("%d %d %d ", dirs, n, h); while (L) putchar(buf[--L]); printf(" exact maxstates=%llu\n", (unsigned long long)maxstates);
#else
  printf("%d %d %d %llu mod2^64 maxstates=%llu\n", dirs, n, h, (unsigned long long)total, (unsigned long long)maxstates);
#endif
  return 0;
}
