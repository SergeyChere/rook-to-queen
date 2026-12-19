/* Число расстановок T(n, h) на пустой доске n x n для ладьи, бьющей по диагонали не дальше чем на h клеток,
   динамикой по строкам (проверка и продолжение перебора counts_range.c на большие n).
   Состояние после строки r: занятые столбцы и столбцы последних h строк; столбец, который уже
   ничего не может побить в следующих строках, заменяется пометкой «нет» (объединение состояний).
   dirs = 1: одна диагональ (c - r); dirs = 2: обе.
   Запуск: ./counts_range_dp nmin nmax dirs [hmin hmax]   (n <= 15, n + 4h <= 64; иначе печатается «?») */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
typedef unsigned __int128 u128;
typedef struct { uint64_t key; uint64_t cnt; } st;   /* при n <= 14: 4 бита на столбец, ключ влезает в 64 бита при n + 4h <= 64 */
static int n, h, dirs;
static int cmp(const void *a, const void *b) { uint64_t x = ((const st *)a)->key, y = ((const st *)b)->key; return x < y ? -1 : x > y; }
/* ключ: биты 0..n-1 — занятые столбцы; дальше по 5 бит на каждую из последних h строк (t = 1..h), 31 = «нет» */
static uint64_t pack(uint32_t used, const int *last) { uint64_t k = used; for (int t = 0; t < h; t++) k |= (uint64_t)(unsigned)(last[t] == 31 ? 15 : last[t]) << (n + 4 * t); return k; }
static void unpack(uint64_t k, uint32_t *used, int *last) { *used = (uint32_t)(k & ((1u << n) - 1)); for (int t = 0; t < h; t++) { int v = (int)((k >> (n + 4 * t)) & 15); last[t] = v == 15 ? 31 : v; } }
static void pr(u128 x) { char b[50]; int i = 49; b[i] = 0; if (!x) b[--i] = '0'; while (x) { b[--i] = '0' + (int)(x % 10); x /= 10; } printf("%s", b + i); }
int main(int argc, char **argv) {
    int nmin = atoi(argv[1]), nmax = atoi(argv[2]); dirs = atoi(argv[3]);
    int hmin = argc > 4 ? atoi(argv[4]) : 0, hmax = argc > 5 ? atoi(argv[5]) : 99;
    size_t cap = 1u << 20; st *cur = malloc(cap * sizeof(st)), *nxt = malloc(cap * sizeof(st));
    for (n = nmin; n <= nmax; n++) {
        printf("n=%d:", n);
        for (h = 0; h < n; h++) {
            if (4 * h + n > 64 || n > 15 || h < hmin || h > hmax) { printf(" ?"); continue; }
            size_t m = 1; int last[32]; for (int t = 0; t < h; t++) last[t] = 31;
            cur[0].key = pack(0, last); cur[0].cnt = 1;
            size_t peak = 1;
            for (int r = 0; r < n; r++) {
                size_t k = 0;
                for (size_t i = 0; i < m; i++) {
                    uint32_t used; unpack(cur[i].key, &used, last);
                    for (int c = 0; c < n; c++) {
                        if (used >> c & 1) continue;
                        int ok = 1;
                        for (int t = 0; t < h && ok; t++) { int q = last[t]; if (q == 31) continue; int dt = t + 1; if (q == c - dt || (dirs == 2 && q == c + dt)) ok = 0; }
                        if (!ok) continue;
                        int nl[32];
                        nl[0] = c;
                        for (int t = 1; t < h; t++) nl[t] = last[t - 1];
                        for (int t = 0; t < h; t++) {              /* nl[t] — строка на расстоянии t+1 от следующей; бьёт столбцы q ± d, t+1 <= d <= h */
                            int q = nl[t]; if (q == 31) continue;
                            int alive = (q + t + 1 <= n - 1) || (dirs == 2 && q - t - 1 >= 0);
                            if (!alive) nl[t] = 31;
                        }
                        if (k == cap) { cap *= 2; cur = realloc(cur, cap * sizeof(st)); nxt = realloc(nxt, cap * sizeof(st)); if (!cur || !nxt) { fprintf(stderr, "мало памяти\n"); return 1; } }
                        nxt[k].key = pack(used | 1u << c, nl); nxt[k].cnt = cur[i].cnt; k++;
                    }
                }
                qsort(nxt, k, sizeof(st), cmp);
                size_t w = 0;
                for (size_t i = 0; i < k; i++) { if (w && nxt[w - 1].key == nxt[i].key) nxt[w - 1].cnt += nxt[i].cnt; else nxt[w++] = nxt[i]; }
                st *tmp = cur; cur = nxt; nxt = tmp; m = w; if (m > peak) peak = m;
            }
            u128 tot = 0; for (size_t i = 0; i < m; i++) tot += cur[i].cnt;   /* счётчики 64-битные: при n <= 14 итог меньше 14! < 2^37 */
            printf(" "); pr(tot); fflush(stdout);
        }
        printf("\n"); fflush(stdout);
    }
    return 0;
}
