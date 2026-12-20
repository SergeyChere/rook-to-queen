/* Time and number of nodes of backtracking when counting ALL solutions on the empty n x n board
   for a rook with a diagonal of range h (dirs = 1: one diagonal c - r, dirs = 2: both).
   Search over rows: in row r the columns are tried in order; occupied columns and attacked squares are skipped.
   A node is every placed piece (a partial admissible placement).
   Usage: ./time_range nmin nmax [dirs [hmin hmax]]     prints: dirs n h nodes solutions time_s
   (dirs = 0 or not given: both numbers of diagonals; hmin, hmax: the bounds of the range) */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <time.h>
static int n, h, dirs, col[32];
static uint64_t sol, nodes;
static void go(int r, uint32_t used) {
    if (r == n) { sol++; return; }
    for (int c = 0; c < n; c++) {
        if (used >> c & 1) continue;
        int ok = 1;
        for (int t = 1; t <= h && t <= r; t++) { int q = col[r - t]; if (q == c - t || (dirs == 2 && q == c + t)) { ok = 0; break; } }
        if (!ok) continue;
        nodes++; col[r] = c; go(r + 1, used | 1u << c);
    }
}
int main(int argc, char **argv) {
    int nmin = atoi(argv[1]), nmax = atoi(argv[2]);
    int only = argc > 3 ? atoi(argv[3]) : 0, hmin = argc > 4 ? atoi(argv[4]) : 0, hmax = argc > 5 ? atoi(argv[5]) : 99;
    for (n = nmin; n <= nmax; n++)
        for (dirs = 1; dirs <= 2; dirs++)
            for (h = 0; h < n; h++) {
                if (h == 0 && dirs == 2) continue;          /* rooks: the same */
                if ((only && dirs != only) || h < hmin || h > hmax) continue;
                struct timespec a, b; clock_gettime(CLOCK_MONOTONIC, &a);
                sol = nodes = 0; go(0, 0);
                clock_gettime(CLOCK_MONOTONIC, &b);
                printf("%d %d %d %llu %llu %.4f\n", dirs, n, h, (unsigned long long)nodes, (unsigned long long)sol,
                       (b.tv_sec - a.tv_sec) + (b.tv_nsec - a.tv_nsec) / 1e9);
                fflush(stdout);
            }
    return 0;
}
