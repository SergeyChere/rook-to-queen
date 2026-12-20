/* The number of placements T(n, h) on the empty n x n board for a rook that attacks along a diagonal at distance at most h,
   by a dynamic program over rows (a check and a continuation of the search counts_range.c to large n).
   The state after row r: the occupied columns and the columns of the last h rows; a column that can no longer
   attack anything in the following rows is replaced by the mark "none" (merging of states).
   dirs = 1: one diagonal (c - r); dirs = 2: both.
   Usage: ./counts_range_dp nmin nmax dirs [hmin hmax [buffer]]   (n <= 30; n + 4h <= 64 for n <= 15 and n + 5h <= 64 for n >= 16; otherwise "?" is printed)
   The sixth parameter is the buffer size in millions of records (16 by default).
   Memory: about three layers of 24 bytes per state plus the buffer; the layer size and the memory estimate are printed to stderr. */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <time.h>
typedef unsigned __int128 u128;
typedef struct __attribute__((packed)) { uint64_t key; u128 cnt; } st;   /* key: n bits of occupied columns + B bits for each of h rows, at most 64; 128-bit counter (24 bytes per state) */
static int n, h, dirs, B;   /* B: bits per column: 4 for n <= 15, otherwise 5 (the code "none" = 2^B - 1 differs from every column) */
static int cmp(const void *a, const void *b) { uint64_t x = ((const st *)a)->key, y = ((const st *)b)->key; return x < y ? -1 : x > y; }
/* key: bits 0..n-1 are the occupied columns; then 5 bits for each of the last h rows (t = 1..h), 31 = "none" */
static uint64_t pack(uint32_t used, const int *last) { uint64_t k = used, none = (1u << B) - 1; for (int t = 0; t < h; t++) k |= (uint64_t)(last[t] == 31 ? none : (unsigned)last[t]) << (n + B * t); return k; }
static void unpack(uint64_t k, uint32_t *used, int *last) { int none = (1 << B) - 1; *used = (uint32_t)(k & ((1ull << n) - 1)); for (int t = 0; t < h; t++) { int v = (int)((k >> (n + B * t)) & none); last[t] = v == none ? 31 : v; } }
static void pr(u128 x) { char b[50]; int i = 49; b[i] = 0; if (!x) b[--i] = '0'; while (x) { b[--i] = '0' + (int)(x % 10); x /= 10; } printf("%s", b + i); }
/* the next layer is assembled in pieces: children go into a buffer, the buffer is sorted and merged
   with the sorted part already assembled; memory is a layer plus the buffer, not all children at once */
static st *acc, *tmp, *buf; static size_t accn, acccap, tmpcap, bufn, BUFCAP;
static void *grow(void *p, size_t *cap, size_t need) {
    if (need <= *cap) return p;
    size_t c = *cap ? *cap : 1024; while (c < need) c *= 2;
    p = realloc(p, c * sizeof(st)); if (!p) { fprintf(stderr, "out of memory\n"); exit(1); }
    *cap = c; return p;
}
static void flush_buf(void) {
    if (!bufn) return;
    qsort(buf, bufn, sizeof(st), cmp);
    size_t w = 0;
    for (size_t i = 0; i < bufn; i++) { if (w && buf[w - 1].key == buf[i].key) buf[w - 1].cnt += buf[i].cnt; else buf[w++] = buf[i]; }
    tmp = grow(tmp, &tmpcap, accn + w);
    size_t i = 0, j = 0, k = 0;
    while (i < accn || j < w) {
        if (j == w || (i < accn && acc[i].key < buf[j].key)) tmp[k++] = acc[i++];
        else if (i == accn || buf[j].key < acc[i].key) tmp[k++] = buf[j++];
        else { tmp[k] = acc[i++]; tmp[k++].cnt += buf[j++].cnt; }
    }
    st *t = acc; acc = tmp; tmp = t; size_t tc = acccap; acccap = tmpcap; tmpcap = tc; accn = k; bufn = 0;
}
int main(int argc, char **argv) {
    int nmin = atoi(argv[1]), nmax = atoi(argv[2]); dirs = atoi(argv[3]);
    int hmin = argc > 4 ? atoi(argv[4]) : 0, hmax = argc > 5 ? atoi(argv[5]) : 99;
    BUFCAP = (argc > 6 ? strtoull(argv[6], NULL, 10) : 16) << 20;      /* buffer, millions of records (16 million = 0.4 GB by default) */
    buf = malloc(BUFCAP * sizeof(st)); if (!buf) { fprintf(stderr, "out of memory\n"); return 1; }
    st *cur = NULL; size_t curcap = 0;
    for (n = nmin; n <= nmax; n++) {
        printf("n=%d:", n);
        for (h = 0; h < n; h++) {
            B = n <= 15 ? 4 : 5;
            if (B * h + n > 64 || n > 30 || h < hmin || h > hmax) { printf(" ?"); continue; }
            struct timespec t0, t1; clock_gettime(CLOCK_MONOTONIC, &t0);
            int last[32]; for (int t = 0; t < h; t++) last[t] = 31;
            cur = grow(cur, &curcap, 1); cur[0].key = pack(0, last); cur[0].cnt = 1;
            size_t m = 1, peak = 1;
            for (int r = 0; r < n; r++) {
                accn = 0; bufn = 0;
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
                        for (int t = 0; t < h; t++) {              /* nl[t] is the row at distance t+1 from the next one; it attacks the columns q +- d, t+1 <= d <= h */
                            int q = nl[t]; if (q == 31) continue;
                            int alive = (q + t + 1 <= n - 1) || (dirs == 2 && q - t - 1 >= 0);
                            if (!alive) nl[t] = 31;
                        }
                        if (bufn == BUFCAP) flush_buf();
                        buf[bufn].key = pack(used | 1u << c, nl); buf[bufn].cnt = cur[i].cnt; bufn++;
                    }
                }
                flush_buf();
                st *t = cur; cur = acc; acc = t; size_t tc = curcap; curcap = acccap; acccap = tc; m = accn; if (m > peak) peak = m;
            }
            u128 tot = 0; for (size_t i = 0; i < m; i++) tot += cur[i].cnt;   /* the total is at most n! < 2^128 for n <= 34 */
            printf(" "); pr(tot); fflush(stdout); clock_gettime(CLOCK_MONOTONIC, &t1);
            fprintf(stderr, "n=%d h=%d dirs=%d: largest layer %zu states (%.1f GB per layer; memory about %.1f GB), %.1f s\n", n, h, dirs, peak,
                    peak * 24.0 / 1e9, (3.0 * peak + BUFCAP) * 24.0 / 1e9, (t1.tv_sec - t0.tv_sec) + (t1.tv_nsec - t0.tv_nsec) / 1e9);
        }
        printf("\n"); fflush(stdout);
    }
    return 0;
}
