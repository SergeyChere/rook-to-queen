// Independent brute force: T(n,h) = number of placements of n rooks whose pieces also attack
// h squares along the diagonal(s), on the empty n x n board.  Written from the definition in the paper.
// Output: "dirs n h count" for dirs = 1, 2.
#include <stdio.h>
#include <stdlib.h>

static int n, h, two;
static int sig[32];
static unsigned long long cnt;

static void rec(int i, unsigned used) {
    if (i == n) { cnt++; return; }
    for (int c = 0; c < n; c++) {
        if ((used >> c) & 1u) continue;
        int ok = 1;
        for (int t = 1; t <= h && t <= i; t++) {
            int p = sig[i - t];            // piece in row i - t
            if (p == c - t) { ok = 0; break; }          // same diagonal c - r
            if (two && p == c + t) { ok = 0; break; }   // the other diagonal r + c
        }
        if (!ok) continue;
        sig[i] = c;
        rec(i + 1, used | (1u << c));
    }
}

int main(int argc, char **argv) {
    int nmax = atoi(argv[1]);
    for (int d = 1; d <= 2; d++) {
        two = (d == 2);
        for (n = 1; n <= nmax; n++) {
            int hmax = n - 1 > 0 ? n - 1 : 0;
            for (h = 0; h <= hmax; h++) {
                cnt = 0;
                rec(0, 0);
                printf("%d %d %d %llu\n", d, n, h, cnt);
            }
        }
    }
    return 0;
}
