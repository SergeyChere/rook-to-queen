/* Experiment: over all solutions (n <= 13) we count the number of different "signatures" (set of rows, set of columns)
   of the queens standing on a given set of diagonals.  This is the smallest possible number of states of a layer.
   inc[j]: diagonals 0..j;  dec[j]: diagonals j..n-1;  band[j]: |d| < j.   Usage: ./sigcount n */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
typedef struct { uint64_t *t; uint64_t cap, cnt; } set;
static inline uint64_t hsh(uint64_t x) { x ^= x >> 33; x *= 0xff51afd7ed558ccdULL; x ^= x >> 33; x *= 0xc4ceb9fe1a85ec53ULL; x ^= x >> 33; return x; }
static void sinit(set *s, uint64_t cap) { s->cap = cap; s->cnt = 0; s->t = calloc(cap, 8); }
static void sadd(set *s, uint64_t key) {
    if (s->cnt * 10 > s->cap * 6) { set o = *s; sinit(s, o.cap * 2); for (uint64_t i = 0; i < o.cap; i++) if (o.t[i]) sadd(s, o.t[i] - 1); free(o.t); }
    uint64_t i = hsh(key) & (s->cap - 1);
    for (;;) { if (!s->t[i]) { s->t[i] = key + 1; s->cnt++; return; } if (s->t[i] == key + 1) return; i = (i + 1) & (s->cap - 1); }
}
static int n, p[32];
static set inc[32], dec[32], band[34];
static uint64_t nsol;
static void leaf(void) {
    nsol++;
    static int rowAt[64];
    for (int d = 0; d < 2 * n; d++) rowAt[d] = -1;
    for (int r = 0; r < n; r++) rowAt[p[r] - r + n - 1] = r;
    uint64_t R = 0, C = 0;
    for (int j = 0; j < n; j++) { int r = rowAt[j + n - 1]; if (r >= 0) { R |= 1ULL << r; C |= 1ULL << p[r]; } sadd(&inc[j], R | C << 32); }
    R = C = 0;
    for (int j = n - 1; j >= 0; j--) { int r = rowAt[j + n - 1]; if (r >= 0) { R |= 1ULL << r; C |= 1ULL << p[r]; } sadd(&dec[j], R | C << 32); }
    R = C = 0; sadd(&band[0], 0);
    for (int j = 1; j <= n; j++) {       /* |d| < j: add d = j-1 and d = -(j-1) */
        int r = rowAt[(j - 1) + n - 1]; if (r >= 0) { R |= 1ULL << r; C |= 1ULL << p[r]; }
        r = rowAt[-(j - 1) + n - 1]; if (r >= 0) { R |= 1ULL << r; C |= 1ULL << p[r]; }
        sadd(&band[j], R | C << 32);
    }
}
static void go(int r, uint64_t cols, uint64_t dg) {
    if (r == n) { leaf(); return; }
    for (int c = 0; c < n; c++) { uint64_t b = 1ULL << (c - r + n - 1); if ((cols >> c & 1) || (dg & b)) continue; p[r] = c; go(r + 1, cols | 1ULL << c, dg | b); }
}
int main(int argc, char **argv) {
    n = atoi(argv[1]);
    for (int j = 0; j < 32; j++) { sinit(&inc[j], 1024); sinit(&dec[j], 1024); } for (int j = 0; j < 34; j++) sinit(&band[j], 1024);
    go(0, 0, 0);
    printf("n=%d solutions %llu\n inc (diagonals 0..j):", n, (unsigned long long)nsol);
    for (int j = 0; j < n; j++) printf(" %llu", (unsigned long long)inc[j].cnt);
    printf("\n dec (diagonals j..n-1), j from n-1 to 0:");
    for (int j = n - 1; j >= 0; j--) printf(" %llu", (unsigned long long)dec[j].cnt);
    printf("\n band (|d|<j), j from 0 to n:");
    for (int j = 0; j <= n; j++) printf(" %llu", (unsigned long long)band[j].cnt);
    printf("\n"); return 0;
}
