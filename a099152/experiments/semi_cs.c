/* Prototype: counting placements by splitting the board into colours (the author's ColorSplit idea)
   for rooks with one diagonal (mode 1, OEIS A099152) and for queens (mode 2, OEIS A000170).
   No symmetries and no pruning: only the formula  S(n) = sum over R, C:  W_R(C) * B_{not R}(not C)
   and the parity law for the sets of rows.  Used for cross-checking and for estimating the amount of work.
   Usage: ./semi_cs n mode      Output: n mode value number_of_white number_of_black nodes seconds */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <time.h>
typedef unsigned __int128 u128;
static int n, mode, rows[40], nr;
static uint64_t full, colpar[2], *T, wl, bl, nodes;
static uint32_t *touched;
static size_t nt;
static u128 acc;

static void white(int i, uint64_t cols, uint64_t d1, uint64_t d2) {
    if (i == nr) { if (!T[cols]) touched[nt++] = (uint32_t)cols; T[cols]++; wl++; return; }
    int r = rows[i];
    uint64_t av = colpar[r & 1] & ~cols;
    while (av) {
        int c = __builtin_ctzll(av); av &= av - 1;
        uint64_t b1 = 1ULL << (c - r + n - 1), b2 = 1ULL << (c + r);
        if ((d1 & b1) || (mode == 2 && (d2 & b2))) continue;
        nodes++; white(i + 1, cols | 1ULL << c, d1 | b1, d2 | b2);
    }
}
static void black(int i, uint64_t cols, uint64_t d1, uint64_t d2) {
    if (i == nr) { acc += T[full & ~cols]; bl++; return; }
    int r = rows[i];
    uint64_t av = colpar[!(r & 1)] & ~cols;
    while (av) {
        int c = __builtin_ctzll(av); av &= av - 1;
        uint64_t b1 = 1ULL << (c - r + n - 1), b2 = 1ULL << (c + r);
        if ((d1 & b1) || (mode == 2 && (d2 & b2))) continue;
        nodes++; black(i + 1, cols | 1ULL << c, d1 | b1, d2 | b2);
    }
}
static void print128(u128 x) { char b[50]; int k = 49; b[k] = 0; if (!x) b[--k] = '0'; while (x) { b[--k] = '0' + (int)(x % 10); x /= 10; } fputs(b + k, stdout); }

int main(int argc, char **argv) {
    n = atoi(argv[1]); mode = atoi(argv[2]);
    full = (1ULL << n) - 1;
    for (int c = 0; c < n; c++) colpar[c & 1] |= 1ULL << c;
    T = calloc((size_t)1 << n, sizeof *T); touched = malloc(((size_t)1 << n) * sizeof *touched);
    clock_t t0 = clock();
    uint64_t ev = colpar[0];
    for (uint64_t R = 0; R <= full; R++) {
        if (__builtin_popcountll(R & ev) - __builtin_popcountll(R & ~ev) != (n & 1)) continue;   /* parity law */
        nr = 0; for (int r = 0; r < n; r++) if (R >> r & 1) rows[nr++] = r;
        nt = 0; white(0, 0, 0, 0);
        if (nt) { nr = 0; for (int r = 0; r < n; r++) if (!(R >> r & 1)) rows[nr++] = r; black(0, 0, 0, 0); }
        for (size_t i = 0; i < nt; i++) T[touched[i]] = 0;
    }
    printf("%d %d ", n, mode); print128(acc);
    printf(" %llu %llu %llu %.2f\n", (unsigned long long)wl, (unsigned long long)bl, (unsigned long long)nodes, (double)(clock() - t0) / CLOCKS_PER_SEC);
    return 0;
}
