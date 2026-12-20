/* Fresh brute-force count of T(n,h) by backtracking over rows (audit 19.12.2026). usage: brute n h dirs */
#include <stdio.h>
#include <stdlib.h>
#include <omp.h>
static int n, h, dirs;
static unsigned long long rec(int i, unsigned mask, int *col){
  if (i == n) return 1;
  unsigned long long s = 0;
  for (int c = 0; c < n; c++) {
    if (mask >> c & 1) continue;
    int ok = 1;
    for (int t = 1; t <= h && t <= i; t++) {
      int d = c - col[i - t];
      if (d == t || (dirs == 2 && d == -t)) { ok = 0; break; }
    }
    if (!ok) continue;
    col[i] = c; s += rec(i + 1, mask | 1u << c, col);
  }
  return s;
}
int main(int argc, char **argv){
  n = atoi(argv[1]); h = atoi(argv[2]); dirs = atoi(argv[3]);
  unsigned long long total = 0;
  #pragma omp parallel for collapse(2) schedule(dynamic,1) reduction(+:total)
  for (int a = 0; a < n; a++) for (int b = 0; b < n; b++) {
    if (n < 2) { if (a == 0 && b == 0) total += 1; continue; }
    if (a == b) continue;
    int col[32]; col[0] = a;
    int d = b - a; if (h >= 1 && (d == 1 || (dirs == 2 && d == -1))) continue;
    col[1] = b; total += rec(2, (1u << a) | (1u << b), col);
  }
  printf("%d %d %d %llu\n", dirs, n, h, total);
  return 0;
}
