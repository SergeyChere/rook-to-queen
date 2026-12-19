/* xc.c -- exact cover with required (primary) and optional (secondary) elements.
 *
 * Instance ("candidates--elements" form): elements 0..np-1 are required, np..np+ns-1 are optional;
 * every candidate is a set of elements (any size).  A solution is a set of pairwise disjoint
 * candidates that contains every required element.
 *
 * Algorithm X with dancing links, the element with the fewest candidates is branched on first (MRV).
 * The only pruning rule is local: "some required element has no candidate left".
 *
 * stdin:  np ns m, then m lines "k e1 ... ek"
 * usage:  xc count|first [node_limit] [time_limit_sec]
 * stdout: status solutions nodes seconds      (status: DONE, SAT, UNSAT or LIMIT)
 * A node is one candidate put into the partial solution.
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>

static int *U, *D, *TOP, *FIRST, *LAST, *L, *R, *LEN;
static long long nodes = 0, sols = 0, node_limit = 0;
static double tlimit = 0;
static clock_t t0;
static int stop = 0, find_first = 0;

static void cover(int c) {
    L[R[c]] = L[c]; R[L[c]] = R[c];
    for (int i = D[c]; i != c; i = D[i])
        for (int j = FIRST[i]; j <= LAST[i]; j++) {
            if (j == i) continue;
            U[D[j]] = U[j]; D[U[j]] = D[j]; LEN[TOP[j]]--;
        }
}

static void uncover(int c) {
    for (int i = U[c]; i != c; i = U[i])
        for (int j = LAST[i]; j >= FIRST[i]; j--) {
            if (j == i) continue;
            LEN[TOP[j]]++; U[D[j]] = j; D[U[j]] = j;
        }
    L[R[c]] = c; R[L[c]] = c;
}

static void search(void) {
    if (stop) return;
    if (R[0] == 0) { sols++; if (find_first) stop = 1; return; }
    int c = R[0], best = LEN[c];
    for (int i = R[0]; i != 0; i = R[i]) if (LEN[i] < best) { best = LEN[i]; c = i; }
    if (best == 0) return;
    cover(c);
    for (int r = D[c]; r != c; r = D[r]) {
        nodes++;
        if (node_limit && nodes > node_limit) stop = 2;
        if ((nodes & 0xFFFF) == 0 && tlimit > 0 && (double)(clock() - t0) / CLOCKS_PER_SEC > tlimit) stop = 2;
        if (stop) break;
        for (int j = FIRST[r]; j <= LAST[r]; j++) if (j != r) cover(TOP[j]);
        search();
        for (int j = LAST[r]; j >= FIRST[r]; j--) if (j != r) uncover(TOP[j]);
        if (stop) break;
    }
    uncover(c);
}

int main(int argc, char **argv) {
    if (argc < 2) { fprintf(stderr, "usage: xc count|first [node_limit] [time_limit]\n"); return 2; }
    find_first = strcmp(argv[1], "first") == 0;
    if (argc > 2) node_limit = atoll(argv[2]);
    if (argc > 3) tlimit = atof(argv[3]);
    int np, ns, m;
    if (scanf("%d %d %d", &np, &ns, &m) != 3) return 2;
    int n = np + ns;
    long long total = 0;
    int **opt = malloc(sizeof(int *) * (m > 0 ? m : 1));
    int *osz = malloc(sizeof(int) * (m > 0 ? m : 1));
    for (int i = 0; i < m; i++) {
        if (scanf("%d", &osz[i]) != 1) return 2;
        opt[i] = malloc(sizeof(int) * (osz[i] > 0 ? osz[i] : 1));
        for (int j = 0; j < osz[i]; j++) {
            if (scanf("%d", &opt[i][j]) != 1) return 2;
            if (opt[i][j] < 0 || opt[i][j] >= n) { fprintf(stderr, "bad element\n"); return 2; }
        }
        total += osz[i];
    }
    long long sz = n + 1 + total + 1;
    U = malloc(sizeof(int) * sz); D = malloc(sizeof(int) * sz); TOP = malloc(sizeof(int) * sz);
    FIRST = malloc(sizeof(int) * sz); LAST = malloc(sizeof(int) * sz);
    L = malloc(sizeof(int) * (n + 1)); R = malloc(sizeof(int) * (n + 1)); LEN = calloc(n + 1, sizeof(int));
    for (int i = 0; i <= n; i++) { U[i] = D[i] = i; TOP[i] = i; }
    /* header list: 0 = root, 1..np = required elements; optional ones are self-linked */
    L[0] = np; R[0] = (np > 0) ? 1 : 0;
    for (int i = 1; i <= np; i++) { L[i] = i - 1; R[i] = (i == np) ? 0 : i + 1; }
    for (int i = np + 1; i <= n; i++) { L[i] = R[i] = i; }
    int p = n + 1;
    for (int i = 0; i < m; i++) {
        int f = p, l = p + osz[i] - 1;
        for (int j = 0; j < osz[i]; j++, p++) {
            int c = opt[i][j] + 1;
            TOP[p] = c; FIRST[p] = f; LAST[p] = l;
            U[p] = U[c]; D[p] = c; D[U[c]] = p; U[c] = p; LEN[c]++;
        }
    }
    t0 = clock();
    search();
    double dt = (double)(clock() - t0) / CLOCKS_PER_SEC;
    const char *st = stop == 2 ? "LIMIT" : find_first ? (sols ? "SAT" : "UNSAT") : "DONE";
    printf("%s %lld %lld %.3f\n", st, sols, nodes, dt);
    return 0;
}
