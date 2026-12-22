// Independent count of armies of rooks and bishops on the empty n x n board, from the rules only.
// A rook attacks everything in its row and column; a bishop attacks everything on its two diagonals.
// An army: no piece attacks another.  Output: n, then M(n,b) for b = 0..n (r = n-b rooks, b bishops).
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static int n;
static int need_r, need_b;
static unsigned long long total;
// masks: rows/columns with a rook (forbid everything), rows/columns with a bishop (forbid rooks only),
// diagonals with a bishop (forbid everything), diagonals with a rook (forbid bishops only)
static unsigned rowR, colR, rowB, colB;
static unsigned long long d1B, d1R, d2B, d2R;   // up to 2n-1 <= 63 diagonals

static void rec(int sq, int r, int b) {
    if (r == need_r && b == need_b) { total++; return; }
    if (sq == n * n) return;
    if ((n * n - sq) < (need_r - r) + (need_b - b)) return;
    int row = sq / n, col = sq % n;
    int a1 = col - row + n - 1, a2 = row + col;
    // skip this square
    rec(sq + 1, r, b);
    // rook here
    if (r < need_r) {
        if (!((rowR | rowB) >> row & 1u) && !((colR | colB) >> col & 1u)
            && !(d1B >> a1 & 1ull) && !(d2B >> a2 & 1ull)) {
            unsigned sr = rowR, sc = colR; unsigned long long s1 = d1R, s2 = d2R;
            rowR |= 1u << row; colR |= 1u << col; d1R |= 1ull << a1; d2R |= 1ull << a2;
            rec(sq + 1, r + 1, b);
            rowR = sr; colR = sc; d1R = s1; d2R = s2;
        }
    }
    // bishop here
    if (b < need_b) {
        if (!(rowR >> row & 1u) && !(colR >> col & 1u)
            && !((d1B | d1R) >> a1 & 1ull) && !((d2B | d2R) >> a2 & 1ull)) {
            unsigned sr = rowB, sc = colB; unsigned long long s1 = d1B, s2 = d2B;
            rowB |= 1u << row; colB |= 1u << col; d1B |= 1ull << a1; d2B |= 1ull << a2;
            rec(sq + 1, r, b + 1);
            rowB = sr; colB = sc; d1B = s1; d2B = s2;
        }
    }
}

int main(int argc, char **argv) {
    n = atoi(argv[1]);
    printf("n = %d:", n);
    for (int b = 0; b <= n; b++) {
        need_b = b; need_r = n - b; total = 0;
        rowR = colR = rowB = colB = 0; d1B = d1R = d2B = d2R = 0;
        rec(0, 0, 0);
        printf(" %llu%s", total, b < n ? "," : "\n");
        fflush(stdout);
    }
    return 0;
}
