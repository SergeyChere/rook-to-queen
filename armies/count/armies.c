/* armies.c — число расстановок r ладей и b слонов на пустой доске n×n, по цветам слонов.
 *
 * Никакая фигура не бьёт другую: ладья одна в своей строке и в своём столбце, слон один на своих
 * диагоналях (заслонение ничего не меняет: ближайшая фигура на общей линии уже под ударом).
 * Клетка (0,0) чёрная, как в OEIS A274106; белые — клетки с нечётной суммой номеров строки и столбца.
 *
 * Метод. Перебираются расстановки ладей (частичные перестановки, по строкам). Для каждой слоны
 * стоят только на свободных клетках: в строках и столбцах без ладей и не на диагоналях ладей.
 * Слоны разных цветов друг друга не бьют, поэтому число их расстановок — произведение двух чисел,
 * по одному на цвет. Для цвета считается многочлен по числу слонов: динамика по диагоналям «/»
 * (на каждой не больше одного слона) с маской занятых диагоналей «\».
 *
 *   gcc -O3 -march=native -fopenmp -o armies armies.c && ./armies 8
 * Вывод: "T r bw bb count" — ненулевые числа; "W r leaves work" — сколько расстановок ладей с r
 * ладьями перебрано и сколько шагов динамики на них ушло; "# time" — время.
 */
#include <omp.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define MAXN 12
typedef unsigned __int128 u128;

typedef struct {
    u128 t[MAXN + 1][MAXN + 1][MAXN + 1];      /* [r][b_white][b_black] */
    unsigned long long leaves[MAXN + 1];
    unsigned long long work[MAXN + 1];
} Acc;

static int n;

/* Многочлен числа расстановок слонов одного цвета по числу слонов.
 * Клетки заданы номерами диагоналей d1 = c - r + n - 1 («\») и d2 = r + c («/»). */
static int bishop_poly(int m, const int *d1, const int *d2, unsigned long long *out,
                       unsigned long long *work) {
    int map[2 * MAXN], k = 0;
    for (int i = 0; i < 2 * n - 1; i++) map[i] = -1;
    for (int i = 0; i < m; i++)
        if (map[d1[i]] < 0) map[d1[i]] = k++;
    for (int s = 0; s <= MAXN; s++) out[s] = 0;
    if (m == 0) { out[0] = 1; return 0; }
    static __thread unsigned long long dp[1 << MAXN];
    int full = 1 << k;
    memset(dp, 0, sizeof(unsigned long long) * full);
    dp[0] = 1;
    for (int g = 0; g < 2 * n - 1; g++) {          /* диагонали «/» по очереди */
        int bits[MAXN], nb = 0;
        for (int i = 0; i < m; i++)
            if (d2[i] == g) bits[nb++] = 1 << map[d1[i]];
        if (!nb) continue;
        /* не больше одного слона на этой диагонали: идём по маскам сверху вниз,
           каждая маска читается раньше, чем в неё что-то добавят на этом шаге */
        for (int mask = full - 1; mask >= 0; mask--) {
            unsigned long long v = dp[mask];
            if (!v) continue;
            for (int b = 0; b < nb; b++)
                if (!(mask & bits[b])) dp[mask | bits[b]] += v;
        }
        *work += (unsigned long long)full * nb;
    }
    int top = 0;
    for (int mask = 0; mask < full; mask++)
        if (dp[mask]) {
            int s = __builtin_popcount(mask);
            out[s] += dp[mask];
            if (s > top) top = s;
        }
    return top;
}

static void leaf(uint32_t usedCols, uint32_t rookRows, uint64_t D1, uint64_t D2, int r, Acc *acc) {
    int wd1[MAXN * MAXN], wd2[MAXN * MAXN], bd1[MAXN * MAXN], bd2[MAXN * MAXN];
    int nw = 0, nbk = 0;
    for (int i = 0; i < n; i++) {
        if (rookRows >> i & 1) continue;
        for (int j = 0; j < n; j++) {
            if (usedCols >> j & 1) continue;
            int a = j - i + n - 1, b = i + j;
            if ((D1 >> a & 1) || (D2 >> b & 1)) continue;   /* на диагонали ладьи */
            if ((i + j) & 1) { wd1[nw] = a; wd2[nw] = b; nw++; }
            else { bd1[nbk] = a; bd2[nbk] = b; nbk++; }
        }
    }
    unsigned long long pw[MAXN + 1], pb[MAXN + 1];
    int tw = bishop_poly(nw, wd1, wd2, pw, &acc->work[r]);
    int tb = bishop_poly(nbk, bd1, bd2, pb, &acc->work[r]);
    for (int x = 0; x <= tw; x++)
        if (pw[x])
            for (int y = 0; y <= tb; y++)
                if (pb[y]) acc->t[r][x][y] += (u128)pw[x] * pb[y];
    acc->leaves[r]++;
}

static void rec(int row, uint32_t usedCols, uint32_t rookRows, uint64_t D1, uint64_t D2, int r,
                Acc *acc) {
    if (row == n) { leaf(usedCols, rookRows, D1, D2, r, acc); return; }
    rec(row + 1, usedCols, rookRows, D1, D2, r, acc);              /* в строке нет ладьи */
    for (int c = 0; c < n; c++)
        if (!(usedCols >> c & 1))
            rec(row + 1, usedCols | 1u << c, rookRows | 1u << row, D1 | 1ull << (c - row + n - 1),
                D2 | 1ull << (row + c), r + 1, acc);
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
    /* задачи — выбор в первых двух строках: -1 (нет ладьи) или столбец */
    int tasks[(MAXN + 1) * (MAXN + 1)][2], nt = 0;
    for (int a = -1; a < n; a++)
        for (int b = -1; b < n; b++)
            if (n == 1 ? b == -1 : (a < 0 || b < 0 || a != b)) { tasks[nt][0] = a; tasks[nt][1] = b; nt++; }
    int nth = omp_get_max_threads();
    Acc *acc = calloc(nth, sizeof(Acc));
    #pragma omp parallel for schedule(dynamic, 1)
    for (int ti = 0; ti < nt; ti++) {
        Acc *A = &acc[omp_get_thread_num()];
        int a = tasks[ti][0], b = tasks[ti][1];
        uint32_t used = 0, rows = 0; uint64_t D1 = 0, D2 = 0; int r = 0;
        if (a >= 0) { used |= 1u << a; rows |= 1u; D1 |= 1ull << (a + n - 1); D2 |= 1ull << a; r++; }
        if (n == 1) { leaf(used, rows, D1, D2, r, A); continue; }
        if (b >= 0) { used |= 1u << b; rows |= 2u; D1 |= 1ull << (b - 1 + n - 1); D2 |= 1ull << (1 + b); r++; }
        rec(2, used, rows, D1, D2, r, A);
    }
    for (int i = 1; i < nth; i++) {
        for (int r = 0; r <= n; r++) {
            acc[0].leaves[r] += acc[i].leaves[r]; acc[0].work[r] += acc[i].work[r];
            for (int x = 0; x <= MAXN; x++)
                for (int y = 0; y <= MAXN; y++) acc[0].t[r][x][y] += acc[i].t[r][x][y];
        }
    }
    printf("# armies n=%d threads=%d\n", n, nth);
    for (int r = 0; r <= n; r++)
        for (int x = 0; x <= MAXN; x++)
            for (int y = 0; y <= MAXN; y++)
                if (acc[0].t[r][x][y]) { printf("T %d %d %d ", r, x, y); print_u128(acc[0].t[r][x][y]); putchar('\n'); }
    for (int r = 0; r <= n; r++)
        printf("W %d %llu %llu\n", r, acc[0].leaves[r], acc[0].work[r]);
    printf("# time %.2f s\n", omp_get_wtime() - t0);
    return 0;
}
