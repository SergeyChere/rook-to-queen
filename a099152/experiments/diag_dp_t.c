/* Experiment: counting A099152 by splitting the diagonals into two parts (above and below the main one) and merging
   the placements that have the same set of rows R and the same set of columns C.
   F_d(R,C) = the number of placements on the diagonals c-r >= d with rows R and columns C.
   a(n) = sum over (R,C):  F_0(R,C) * F_1(not C, not R)   (the lower part = the upper part after transposition).
   No pruning. Prints the sizes of the layers.   Usage: ./diag_dp n */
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


static int n_g;
/* necessary conditions for a lower placement to exist on the rows Rl and the columns Cl */
static int lower_ok(uint64_t Rl, uint64_t Cl, int level) {
    int r[40], c[40], m = 0, mc = 0;
    for (int i = 0; i < n_g; i++) { if (Rl >> i & 1) r[m++] = i; if (Cl >> i & 1) c[mc++] = i; }
    if (m != mc) return 0;
    long sr = 0, sc = 0;
    for (int i = 0; i < m; i++) {                       /* N1: column strictly less than row; N3a: sums over prefixes */
        if (level >= 1 && c[i] >= r[i]) return 0;
        sr += r[i]; sc += c[i];
        if (level >= 3 && sr - sc < (long)(i + 1) * (i + 2) / 2) return 0;
    }
    if (level >= 2 && sr - sc < (long)m * (m + 1) / 2) return 0;   /* N2 */
    if (level >= 3) { sr = sc = 0; for (int i = 1; i <= m; i++) { sr += r[m - i]; sc += c[m - i]; if (sr - sc < (long)i * (i + 1) / 2) return 0; } }
    return 1;
}
int main(int argc, char **argv) {
    int n = atoi(argv[1]); n_g = n; uint64_t full = (1ULL << n) - 1;
    clock_t t0 = clock();
    map F; minit(&F, 1 << 16); madd(&F, 0, 1);
    map F1; F1.t = NULL;
    printf("n=%d  layers (d: number of states):", n);
    for (int d = n - 1; d >= 0; d--) {
        if (d == 0) { F1 = F; F1.t = malloc(F.cap * sizeof(ent)); memcpy(F1.t, F.t, F.cap * sizeof(ent)); }
        uint64_t ns = F.cnt, j = 0; ent *snap = malloc(ns * sizeof(ent));
        for (uint64_t i = 0; i < F.cap; i++) if (F.t[i].k) snap[j++] = F.t[i];
        uint64_t rowmask = (1ULL << (n - d)) - 1;
        for (uint64_t i = 0; i < ns; i++) {
            uint64_t key = snap[i].k - 1, R = key & 0xffffffffULL, C = key >> 32;
            uint64_t av = ~R & ~(C >> d) & rowmask;
            while (av) { int r = __builtin_ctzll(av); av &= av - 1; madd(&F, (R | 1ULL << r) | ((C | 1ULL << (r + d)) << 32), snap[i].v); }
        }
        free(snap);
        printf(" %d:%llu", d, (unsigned long long)F.cnt);
    }
    u128 tot = 0; uint64_t live = 0, p1 = 0, p2 = 0, p3 = 0, bad = 0;
    for (uint64_t i = 0; i < F.cap; i++) if (F.t[i].k) {
        uint64_t key = F.t[i].k - 1, R = key & 0xffffffffULL, C = key >> 32;
        uint64_t w = mget(&F1, (full ^ C) | ((full ^ R) << 32));
        int o1 = lower_ok(full ^ R, full ^ C, 1), o2 = lower_ok(full ^ R, full ^ C, 2), o3 = lower_ok(full ^ R, full ^ C, 3); p1 += o1; p2 += o2; p3 += o3;
        if (w) { live++; tot += (u128)F.t[i].v * w; if (!o3) bad++; }
    }
    printf("\nn=%d a(n)=", n); print128(tot);
    printf("  F0=%llu alive=%llu  passed N1=%llu N1+N2=%llu N1+N2+N3=%llu (wrongly discarded %llu)  time %.2f s\n", (unsigned long long)F.cnt, (unsigned long long)live, (unsigned long long)p1, (unsigned long long)p2, (unsigned long long)p3, (unsigned long long)bad, (double)(clock() - t0) / CLOCKS_PER_SEC);
    return 0;
}
