/* brute.c: an independent check by plain search over squares.
 *
 * Counts all placements of rooks and bishops on an n×n board in which no piece attacks another,
 * by composition (r, b_white, b_black). The square (0,0) is black; white squares have an odd sum r + c.
 * Attacks are checked by a direct pass over the pieces already placed, without bit masks, so that the code
 * does not repeat the main program armies.c.
 *
 *   gcc -O2 -o brute brute.c && ./brute 5
 * Output: lines "T r bw bb count" for nonzero numbers.
 */
#include <stdio.h>
#include <stdlib.h>

#define MAXN 8
static int n;
static int pr[64], pc[64], pt[64];   /* row, column, type: 0 rook, 1 bishop */
static int np;
static unsigned long long cnt[MAXN + 1][2 * MAXN][2 * MAXN];

static int same_diag(int r1, int c1, int r2, int c2) {
    return (c1 - r1 == c2 - r2) || (r1 + c1 == r2 + c2);
}

/* can a piece of type t be put on the square (r, c) next to those already standing */
static int can_place(int r, int c, int t) {
    for (int i = 0; i < np; i++) {
        int line = (pr[i] == r || pc[i] == c);          /* common row or column */
        int diag = same_diag(pr[i], pc[i], r, c);       /* common diagonal */
        if (t == 0) {                       /* placing a rook */
            if (line) return 0;                         /* a rook attacks any piece on its line */
            if (pt[i] == 1 && diag) return 0;           /* a standing bishop attacks the rook */
        } else {                            /* placing a bishop */
            if (diag) return 0;                         /* a bishop attacks any piece on its diagonal */
            if (pt[i] == 0 && line) return 0;           /* a standing rook attacks the bishop */
        }
    }
    return 1;
}

static void dfs(int cell, int r, int bw, int bb) {
    if (cell == n * n) { cnt[r][bw][bb]++; return; }
    int row = cell / n, col = cell % n;
    dfs(cell + 1, r, bw, bb);                           /* the square stays empty */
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
    if (argc < 2) { fprintf(stderr, "usage: %s n\n", argv[0]); return 1; }
    n = atoi(argv[1]);
    if (n < 1 || n > MAXN) { fprintf(stderr, "n must be 1..%d\n", MAXN); return 1; }
    dfs(0, 0, 0, 0);
    printf("# brute n=%d\n", n);
    for (int r = 0; r <= n; r++)
        for (int bw = 0; bw < 2 * MAXN; bw++)
            for (int bb = 0; bb < 2 * MAXN; bb++)
                if (cnt[r][bw][bb]) printf("T %d %d %d %llu\n", r, bw, bb, cnt[r][bw][bb]);
    return 0;
}
