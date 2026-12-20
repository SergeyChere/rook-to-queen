/* brute_range.c: an independent search over squares for bishops of different strength.
 *
 * A rook attacks along its row and column. A bishop attacks along a diagonal at distance at most h;
 * dirs = 1: only along the diagonals c − r (semi-bishop), dirs = 2: along both directions.
 * Counts the placements in which no piece attacks another, by composition (r, b_white, b_black).
 * With slice = 1 only armies of at most n pieces are enumerated (for the main slice r + b = n).
 *
 *   gcc -O2 -o brute_range brute_range.c && ./brute_range n dirs h [slice]
 * Output: "T r bw bb count".
 */
#include <stdio.h>
#include <stdlib.h>

#define MAXN 8
static int n, dirs, h, slice;
static int pr[64], pc[64], pt[64], np;
static unsigned long long cnt[MAXN + 1][33][33];

static int diag_hit(int r1, int c1, int r2, int c2) {
    int dr = r2 - r1, dc = c2 - c1;
    int ad = dr < 0 ? -dr : dr;
    if (ad > h) return 0;
    if (dr == dc) return 1;
    return dirs == 2 && dr == -dc;
}

static int can_place(int r, int c, int t) {
    for (int i = 0; i < np; i++) {
        int line = (pr[i] == r || pc[i] == c);
        int diag = diag_hit(pr[i], pc[i], r, c);
        if (t == 0) {
            if (line) return 0;
            if (pt[i] == 1 && diag) return 0;
        } else {
            if (diag) return 0;
            if (pt[i] == 0 && line) return 0;
        }
    }
    return 1;
}

static void dfs(int cell, int r, int bw, int bb) {
    if (cell == n * n) { cnt[r][bw][bb]++; return; }
    if (slice && r + bw + bb == n) { cnt[r][bw][bb]++; return; }      /* no more pieces needed */
    if (slice && r + bw + bb + (n * n - cell) < n) return;              /* n pieces cannot be reached */
    int row = cell / n, col = cell % n;
    dfs(cell + 1, r, bw, bb);
    if (can_place(row, col, 0)) {
        pr[np] = row; pc[np] = col; pt[np] = 0; np++;
        dfs(cell + 1, r + 1, bw, bb);
        np--;
    }
    if (can_place(row, col, 1)) {
        int white = (row + col) & 1;
        pr[np] = row; pc[np] = col; pt[np] = 1; np++;
        dfs(cell + 1, r, bw + white, bb + !white);
        np--;
    }
}

int main(int argc, char **argv) {
    if (argc < 4) { fprintf(stderr, "usage: %s n dirs h [slice]\n", argv[0]); return 1; }
    n = atoi(argv[1]); dirs = atoi(argv[2]); h = atoi(argv[3]); slice = argc > 4 ? atoi(argv[4]) : 0;
    if (n < 1 || n > MAXN || (dirs != 1 && dirs != 2) || h < 0) { fprintf(stderr, "bad arguments\n"); return 1; }
    dfs(0, 0, 0, 0);
    printf("# brute_range n=%d dirs=%d h=%d slice=%d\n", n, dirs, h, slice);
    for (int r = 0; r <= n; r++)
        for (int bw = 0; bw < 33; bw++)
            for (int bb = 0; bb < 33; bb++)
                if (cnt[r][bw][bb] && (!slice || r + bw + bb == n))
                    printf("T %d %d %d %llu\n", r, bw, bb, cnt[r][bw][bb]);
    return 0;
}
