/* Completion for a diagonal of bounded range: exhaustive search on small boards.
   For every admissible partial placement (the pieces pairwise do not attack each other; the piece is a rook
   that attacks along a diagonal at distance at most h) we check whether it can be completed to n pieces.
   Prints, by the number of free rows m: how many admissible partial placements there are and how many of them
   cannot be completed.     Usage: ./complete_range n h dirs */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
static int n, h, dirs, col[32];
static uint64_t tot[33], bad[33];
static inline int attacked(int r, int c) {
    for (int t = 1; t <= h; t++) {
        if (r - t >= 0 && col[r - t] >= 0) { int q = col[r - t]; if (q == c - t || (dirs == 2 && q == c + t)) return 1; }
        if (r + t < n && col[r + t] >= 0) { int q = col[r + t]; if (q == c + t || (dirs == 2 && q == c - t)) return 1; }
    }
    return 0;
}
static int freerow[32], nfree;
static int complete(int i, uint32_t used) {
    if (i == nfree) return 1;
    int r = freerow[i];
    for (int c = 0; c < n; c++) {
        if ((used >> c & 1) || attacked(r, c)) continue;
        col[r] = c; int ok = complete(i + 1, used | 1u << c); col[r] = -1;
        if (ok) return 1;
    }
    return 0;
}
static void go(int r, uint32_t used, int m) {
    if (r == n) {
        nfree = 0; for (int i = 0; i < n; i++) if (col[i] < 0) freerow[nfree++] = i;
        tot[m]++; if (!complete(0, used)) bad[m]++;
        return;
    }
    col[r] = -1; go(r + 1, used, m + 1);
    for (int c = 0; c < n; c++) {
        if (used >> c & 1) continue;
        int ok = 1;
        for (int t = 1; t <= h && t <= r; t++) if (col[r - t] >= 0) { int q = col[r - t]; if (q == c - t || (dirs == 2 && q == c + t)) { ok = 0; break; } }
        if (!ok) continue;
        col[r] = c; go(r + 1, used | 1u << c, m);
    }
    col[r] = -1;
}
int main(int argc, char **argv) {
    n = atoi(argv[1]); h = atoi(argv[2]); dirs = atoi(argv[3]);
    for (int i = 0; i < 32; i++) col[i] = -1;
    go(0, 0, 0);
    int last = -1;
    printf("n=%d h=%d dirs=%d  (free rows: admissible / not completable)", n, h, dirs);
    for (int m = 0; m <= n; m++) { printf(" %d: %llu/%llu", m, (unsigned long long)tot[m], (unsigned long long)bad[m]); if (bad[m]) last = m; }
    printf("\n  largest number of free rows with a placement that cannot be completed: %d\n", last);
    return 0;
}
