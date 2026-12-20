/* An independent check of the partial sums: enumeration of all placements (n <= 13).
   For every placement: j = the number of queens above the main diagonal (c > r), s = the sum of their offsets c - r,
   and whether there is a queen on the main diagonal.  Prints lines of the same form as result_n.txt of sqcount. */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
static int n; static uint64_t S[2][36][1024], tot;
static void go(int r, uint32_t cols, uint64_t dg, int j, int s, int fp) {
    if (r == n) { S[fp][j][s]++; tot++; return; }
    for (int c = 0; c < n; c++) { uint64_t b = 1ULL << (c - r + n - 1); if ((cols >> c & 1) || (dg & b)) continue;
        go(r + 1, cols | 1u << c, dg | b, j + (c > r), s + (c > r ? c - r : 0), fp + (c == r)); }
}
int main(int argc, char **argv) { n = atoi(argv[1]); go(0, 0, 0, 0, 0, 0);
    for (int s = 0; s < 1024; s++) for (int j = 0; j <= n; j++) if (S[0][j][s] || S[1][j][s]) printf("SUM j=%d s=%d %llu %llu\n", j, s, (unsigned long long)S[0][j][s], (unsigned long long)S[1][j][s]);
    fprintf(stderr, "n=%d total %llu\n", n, (unsigned long long)tot); return 0; }
