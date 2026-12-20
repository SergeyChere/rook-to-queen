/* The check modulo 4 through symmetric placements.
   The symmetry group of the problem (rooks with the diagonal c - r): the identity, the transposition T,
   the rotation by 180 degrees R and their product A: (r,c) -> (n-1-c, n-1-r).
   Orbits have size 4, 2 or 1, hence  a(n) = fixT + fixR + fixA - 2*N1  (mod 4),
   where fixX is the number of placements fixed by X and N1 the number fixed by all of them.
   The map A preserves every diagonal, so only the antidiagonal placement is fixed by it:
   fixA = N1 = 1.  Hence  a(n) = fixT + fixR - 1 (mod 4).
   fixT: involutions in which all two-element cycles have different lengths and there is at most one fixed point.
   fixR: centrally symmetric permutations with distinct differences.
   Usage: ./sym_mod4 nmax */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
static int n;
static uint64_t cT, cR;
static void goT(uint32_t used, uint32_t lens, int fixed) {
    if (used == (uint32_t)((1ULL << n) - 1)) { cT++; return; }
    int i = __builtin_ctz(~used);
    if (!fixed) goT(used | 1u << i, lens, 1);
    for (int j = i + 1; j < n; j++) if (!(used >> j & 1) && !(lens >> (j - i) & 1)) goT(used | 1u << i | 1u << j, lens | 1u << (j - i), fixed);
}
static void goR(int i, uint32_t cols, uint64_t ds) {      /* ds: occupied differences, shifted by n-1 */
    if (2 * i >= n - 1) {
        if (n & 1) { int m = (n - 1) / 2; if ((cols >> m & 1) || (ds >> (n - 1) & 1)) return; }
        cR++; return;
    }
    for (int c = 0; c < n; c++) {
        int c2 = n - 1 - c, d = c - i;
        if (c == c2 || d == 0) continue;
        if ((cols >> c & 1) || (cols >> c2 & 1)) continue;
        uint64_t b = (1ULL << (d + n - 1)) | (1ULL << (-d + n - 1));
        if (ds & b) continue;
        goR(i + 1, cols | 1u << c | 1u << c2, ds | b);
    }
}
int main(int argc, char **argv) {
    int nmax = atoi(argv[1]), from = argc > 2 ? atoi(argv[2]) : 1;
    for (n = from; n <= nmax; n++) { cT = cR = 0; goT(0, 0, 0); goR(0, 0, 0);
        printf("n=%d fixT=%llu fixR=%llu  a(n) mod 4 = %llu\n", n, (unsigned long long)cT, (unsigned long long)cR, (unsigned long long)((cT + cR + 3) % 4)); fflush(stdout); }
    return 0;
}
