/* Third count of T(n, 2): rooks that also attack up to 2 squares along a diagonal
   (one direction: dirs = 1, both directions: dirs = 2) on the empty n x n board.
   Number of permutations sigma of 0..n-1 with sigma(i+1) - sigma(i) != 1 and sigma(i+2) - sigma(i) != 2
   (dirs = 2: also != -1 and != -2).

   Written for the recheck of 20.12.2026 to recount the two values at n = 23, for which the hash-table
   program trange.c does not fit into 8 GB of memory.  Same row-by-row scheme, different data structure:
   no hash tables; the states of a layer live in a dense array indexed by
       [colex rank of the set of used columns][position of the last column][position of the one before].
   Values are kept modulo 2^64 (mod = 0) or modulo M = 2^64 - 59 (mod = 1); the two residues give the
   exact value by the Chinese remainder theorem (see check_dense.py).

   usage: trange_dense n dirs mod        (3 <= n <= 26; about 3.2 GB of memory for n = 23)            */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>

typedef unsigned __int128 u128;
#define M 18446744073709551557ULL            /* 2^64 - 59 */

static uint64_t C[32][32];                   /* binomial coefficients */
static int n, dirs, modM;

static inline uint64_t addm(uint64_t a, uint64_t b) {       /* a, b < M  ->  (a + b) mod M */
    uint64_t s = a + b;
    if (s < a) return s + 59;                                /* wrapped: 2^64 = 59 (mod M) */
    return s >= M ? s - M : s;
}

int main(int argc, char **argv) {
    if (argc < 4) { fprintf(stderr, "usage: %s n dirs mod(0: 2^64, 1: 2^64-59)\n", argv[0]); return 1; }
    n = atoi(argv[1]); dirs = atoi(argv[2]); modM = atoi(argv[3]);
    if (n < 3 || n > 26 || dirs < 1 || dirs > 2) { fprintf(stderr, "need 3 <= n <= 26, dirs 1 or 2\n"); return 1; }
    for (int i = 0; i < 32; i++) { C[i][0] = 1; for (int j = 1; j <= i; j++) C[i][j] = C[i - 1][j - 1] + (j <= i - 1 ? C[i - 1][j] : 0); }

    /* layer r = 2: sigma(0) = b, sigma(1) = a */
    int r = 2;
    uint64_t *cur = calloc(C[n][2] * 4, sizeof(uint64_t));
    if (!cur) { fprintf(stderr, "out of memory\n"); return 2; }
    for (int b = 0; b < n; b++) for (int a = 0; a < n; a++) {
        if (a == b || a - b == 1 || (dirs == 2 && a - b == -1)) continue;
        int lo = a < b ? a : b, hi = a < b ? b : a;
        uint64_t rank = C[lo][1] + C[hi][2];
        int pa = a > b, pb = b > a;
        cur[(rank * 2 + pa) * 2 + pb] = 1;
    }

    uint64_t maxentries = 0;
    for (; r < n; r++) {
        uint64_t ncur = C[n][r], nnext = C[n][r + 1];
        int r1 = r + 1;
        uint64_t *next = calloc(nnext * r1 * r1, sizeof(uint64_t));
        if (!next) { fprintf(stderr, "out of memory at row %d\n", r); return 2; }
        if (ncur * r * r + nnext * r1 * r1 > maxentries) maxentries = ncur * r * r + nnext * r1 * r1;
        uint32_t m = (1u << r) - 1;
        for (uint64_t idx = 0; idx < ncur; idx++) {
            int p[32], cnt = 0;
            for (uint32_t t = m; t; t &= t - 1) p[cnt++] = __builtin_ctz(t);
            uint64_t L[33], U[33];                           /* rank pieces of m with one more column */
            L[0] = 0; for (int i = 0; i < r; i++) L[i + 1] = L[i] + C[p[i]][i + 1];
            U[r] = 0; for (int i = r - 1; i >= 0; i--) U[i] = U[i + 1] + C[p[i]][i + 2];
            const uint64_t *row = cur + idx * r * r;
            int k = 0;                                       /* number of used columns below c */
            for (int c = 0; c < n; c++) {
                if (m >> c & 1) { k++; continue; }
                uint64_t *trow = next + ((L[k] + C[c][k + 1] + U[k]) * r1 + k) * r1;
                for (int pa = 0; pa < r; pa++) {
                    int a = p[pa];
                    if (c - a == 1 || (dirs == 2 && c - a == -1)) continue;
                    const uint64_t *v = row + pa * r;
                    u128 acc = 0;
                    for (int pb = 0; pb < r; pb++) {
                        int b = p[pb];
                        if (c - b == 2 || (dirs == 2 && c - b == -2)) continue;
                        acc += v[pb];                        /* v[pa] is 0: the two last columns differ */
                    }
                    int pa2 = pa + (pa >= k);
                    if (modM) trow[pa2] = addm(trow[pa2], (uint64_t)(acc % M));
                    else trow[pa2] += (uint64_t)acc;
                }
            }
            uint32_t t = m | (m - 1);                        /* next set of r columns (Gosper) */
            m = (t + 1) | (((~t & -~t) - 1) >> (__builtin_ctz(m) + 1));
        }
        free(cur); cur = next;
    }
    uint64_t total = 0;
    for (int i = 0; i < n * n; i++) total = modM ? addm(total, cur[i]) : total + cur[i];
    printf("n=%d dirs=%d mod=%s residue=%llu maxentries=%llu\n", n, dirs, modM ? "2^64-59" : "2^64",
           (unsigned long long)total, (unsigned long long)maxentries);
    return 0;
}
