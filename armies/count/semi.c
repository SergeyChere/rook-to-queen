/* semi.c: rooks and semi-bishops on the empty n×n board: the number of placements by composition and colours.
 *
 * A semi-bishop attacks only along the diagonals of one direction (c − r). No piece attacks another:
 * a rook is alone in its row and its column, a semi-bishop alone on its diagonal c − r.
 * Method: enumeration of the placements of rooks; semi-bishops stand in rows and columns without rooks and not on
 * diagonals of rooks; every diagonal holds at most one semi-bishop and there are no other conditions, so
 * the polynomial in the number of semi-bishops is the product of (1 + k·x) over the diagonals, where k is the number of free
 * squares of the diagonal. The squares of one diagonal have one colour; the square (0,0) is black.
 *
 *   gcc -O3 -march=native -fopenmp -o semi semi.c && ./semi 8
 * Output: "T r bw bb count".
 */
#include <omp.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define MAXN 12
typedef unsigned __int128 u128;
typedef struct { u128 t[MAXN + 1][MAXN + 2][MAXN + 2]; } Acc;
static int n;

static void leaf(uint32_t usedCols, uint32_t rookRows, uint64_t D1, int r, Acc *acc) {
    int cnt[2 * MAXN];
    memset(cnt, 0, sizeof cnt);
    for (int i = 0; i < n; i++) {
        if (rookRows >> i & 1) continue;
        for (int j = 0; j < n; j++) {
            if (usedCols >> j & 1) continue;
            int a = j - i + n - 1;
            if (D1 >> a & 1) continue;
            cnt[a]++;
        }
    }
    unsigned long long p[2][MAXN + 2];
    memset(p, 0, sizeof p);
    p[0][0] = p[1][0] = 1;
    int top[2] = {0, 0};
    for (int a = 0; a < 2 * n - 1; a++) {
        if (!cnt[a]) continue;
        int col = (a - (n - 1)) & 1;                 /* an odd difference c − r means white squares */
        int w = col ? 0 : 1;                         /* p[0] white, p[1] black */
        for (int s = top[w]; s >= 0; s--) p[w][s + 1] += p[w][s] * (unsigned long long)cnt[a];
        top[w]++;
    }
    for (int x = 0; x <= top[0]; x++)
        if (p[0][x])
            for (int y = 0; y <= top[1]; y++)
                if (p[1][y]) acc->t[r][x][y] += (u128)p[0][x] * p[1][y];
}

static void rec(int row, uint32_t usedCols, uint32_t rookRows, uint64_t D1, int r, Acc *acc) {
    if (row == n) { leaf(usedCols, rookRows, D1, r, acc); return; }
    rec(row + 1, usedCols, rookRows, D1, r, acc);
    for (int c = 0; c < n; c++)
        if (!(usedCols >> c & 1))
            rec(row + 1, usedCols | 1u << c, rookRows | 1u << row, D1 | 1ull << (c - row + n - 1), r + 1, acc);
}

static void print_u128(u128 x) {
    char s[50]; int p = 49; s[p] = 0;
    if (!x) { putchar('0'); return; }
    while (x) { s[--p] = '0' + (int)(x % 10); x /= 10; }
    fputs(s + p, stdout);
}

int main(int argc, char **argv) {
    if (argc < 2) { fprintf(stderr, "usage: %s n\n", argv[0]); return 1; }
    n = atoi(argv[1]);
    if (n < 1 || n > MAXN) { fprintf(stderr, "n must be 1..%d\n", MAXN); return 1; }
    double t0 = omp_get_wtime();
    int nth = omp_get_max_threads();
    Acc *acc = calloc(nth, sizeof(Acc));
    #pragma omp parallel for schedule(dynamic, 1)
    for (int a = -1; a < n; a++) {                  /* the choice in the first row */
        Acc *A = &acc[omp_get_thread_num()];
        if (a < 0) rec(1, 0, 0, 0, 0, A);
        else rec(1, 1u << a, 1u, 1ull << (a + n - 1), 1, A);
    }
    for (int i = 1; i < nth; i++)
        for (int r = 0; r <= n; r++)
            for (int x = 0; x <= MAXN + 1; x++)
                for (int y = 0; y <= MAXN + 1; y++) acc[0].t[r][x][y] += acc[i].t[r][x][y];
    printf("# semi n=%d threads=%d\n", n, nth);
    for (int r = 0; r <= n; r++)
        for (int x = 0; x <= MAXN + 1; x++)
            for (int y = 0; y <= MAXN + 1; y++)
                if (acc[0].t[r][x][y]) { printf("T %d %d %d ", r, x, y); print_u128(acc[0].t[r][x][y]); putchar('\n'); }
    printf("# time %.2f s\n", omp_get_wtime() - t0);
    return 0;
}
