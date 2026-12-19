/* brute.c — независимая проверка: простой перебор по клеткам.
 *
 * Считает все расстановки ладей и слонов на доске n×n, где никакая фигура не бьёт другую,
 * по составу (r, b_white, b_black). Клетка (0,0) чёрная; белые — с нечётной суммой r + c.
 * Удары проверяются прямым перебором уже поставленных фигур, без битовых масок, чтобы код
 * не повторял основную программу armies.c.
 *
 *   gcc -O2 -o brute brute.c && ./brute 5
 * Вывод: строки "T r bw bb count" для ненулевых чисел.
 */
#include <stdio.h>
#include <stdlib.h>

#define MAXN 8
static int n;
static int pr[64], pc[64], pt[64];   /* строка, столбец, тип: 0 — ладья, 1 — слон */
static int np;
static unsigned long long cnt[MAXN + 1][2 * MAXN][2 * MAXN];

static int same_diag(int r1, int c1, int r2, int c2) {
    return (c1 - r1 == c2 - r2) || (r1 + c1 == r2 + c2);
}

/* можно ли поставить фигуру типа t в клетку (r, c) к уже стоящим */
static int can_place(int r, int c, int t) {
    for (int i = 0; i < np; i++) {
        int line = (pr[i] == r || pc[i] == c);          /* общая строка или столбец */
        int diag = same_diag(pr[i], pc[i], r, c);       /* общая диагональ */
        if (t == 0) {                       /* ставим ладью */
            if (line) return 0;                         /* ладья бьёт любую фигуру на своей линии */
            if (pt[i] == 1 && diag) return 0;           /* стоящий слон бьёт ладью */
        } else {                            /* ставим слона */
            if (diag) return 0;                         /* слон бьёт любую фигуру на диагонали */
            if (pt[i] == 0 && line) return 0;           /* стоящая ладья бьёт слона */
        }
    }
    return 1;
}

static void dfs(int cell, int r, int bw, int bb) {
    if (cell == n * n) { cnt[r][bw][bb]++; return; }
    int row = cell / n, col = cell % n;
    dfs(cell + 1, r, bw, bb);                           /* клетка пустая */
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
