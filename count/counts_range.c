/* Число расстановок n ладей, бьющих по диагонали не дальше чем на h клеток, на пустой доске n x n.
   dirs = 1: одна диагональ (c - r); dirs = 2: обе.  Перебор по строкам.
   Запуск: ./counts_range nmax dirs     Печатает таблицу T(n, h), h = 0..n-1. */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
static int n, h, dirs, col[32];
static uint64_t cnt;
static void go(int r, uint32_t used) {
    if (r == n) { cnt++; return; }
    for (int c = 0; c < n; c++) {
        if (used >> c & 1) continue;
        int ok = 1;
        for (int t = 1; t <= h && t <= r; t++) { int q = col[r - t]; if (q == c - t || (dirs == 2 && q == c + t)) { ok = 0; break; } }
        if (!ok) continue;
        col[r] = c; go(r + 1, used | 1u << c);
    }
}
int main(int argc, char **argv) {
    int nmax = atoi(argv[1]); dirs = atoi(argv[2]);
    for (n = 1; n <= nmax; n++) { printf("n=%d:", n); for (h = 0; h < n; h++) { cnt = 0; go(0, 0); printf(" %llu", (unsigned long long)cnt); } printf("\n"); fflush(stdout); }
    return 0;
}
