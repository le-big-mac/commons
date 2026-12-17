/* cubic/beyond/three-free.c : THE SEARCH OF three-free.py FOR THE FIRST KIND OF STEPS, IN C, for more hub cosets (17 December 2026).
   usage: three-free-c HUBS MODE OUT
     MODE "all"   : every combination of the generator is built (as data-search.py's skeletons('I') does), counted, tested for
                    transitivity, and put through the quick test of three-free.py (the same nine words).  For HUBS <= 4, to be
                    held against three-free.py's own numbers.
     MODE "prune" : the steps a and b are built first; if the word ab has a cycle whose length 3 divides, 3 divides the order of
                    the group on the cosets whatever the third step is, and the third step is not gone through.  Otherwise the
                    third step is gone through and the words are tried in turn.
   In both modes a skeleton (transitive) in which NONE of the words has a cycle whose length 3 divides is a SURVIVOR and is
   written to OUT (one line: the three steps as lists of the cosets); the exact order of its group is then worked out by
   three-free-exact.py.  In MODE "prune" twelve more words are tried after the nine before a skeleton counts as a survivor
   (so that few are left for the exact work); the count of those that pass the nine is printed too.

   The skeleton, as in data-search.py: hub cosets 0 .. d-1; the leaf of class c (1, 2, 3) of hub t is d + (c-1) d + t.  Hub 0
   uses its steps a, b, c for the classes 1, 2, 3; every other hub in any order (6 ways each).  The step s that leads from
   hub t to its leaf of class c leads back.  On the leaves of class c whose step to the hub is not s, the step s is any
   involution (fixed leaves allowed). */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define MAXD 6
#define MAXK 24
static int d, k, prune;
static int ninv[MAXD + 1], invs[MAXD + 1][80][MAXD];
static void gen_inv(int m) {            /* all involutions on 0 .. m-1 */
    int cur[MAXD], used[MAXD]; int stack_i = 0; (void)stack_i;
    /* recursive enumeration by an explicit function */
    ninv[m] = 0;
    int a[MAXD];
    /* iterate over all maps and keep the involutions: m <= 6, at most 6^6 = 46656 maps */
    long total = 1; for (int i = 0; i < m; i++) total *= m;
    for (long x = 0; x < total; x++) {
        long y = x; int ok = 1;
        for (int i = 0; i < m; i++) { a[i] = (int)(y % m); y /= m; }
        for (int i = 0; i < m && ok; i++) if (a[a[i]] != i) ok = 0;
        if (ok) { for (int i = 0; i < m; i++) invs[m][ninv[m]][i] = a[i]; ninv[m]++; }
    }
    (void)cur; (void)used;
}
static inline int has3(const int *p) {  /* a cycle whose length 3 divides? */
    int seen = 0;
    for (int i = 0; i < k; i++) if (!((seen >> i) & 1)) {
        int n = 0, j = i;
        while (!((seen >> j) & 1)) { seen |= 1 << j; j = p[j]; n++; }
        if (n % 3 == 0) return 1;
    }
    return 0;
}
static int P[3][MAXK];                  /* the steps a, b, c on the cosets */
static inline int word3(const char *w) { /* does the word (the steps one after another) have such a cycle? */
    int p[MAXK];
    for (int i = 0; i < k; i++) p[i] = i;
    for (const char *s = w; *s; s++) { const int *q = P[*s - 'a']; for (int i = 0; i < k; i++) p[i] = q[p[i]]; }
    return has3(p);
}
static int transitive(void) {
    int seen = 1, todo[MAXK], n = 1; todo[0] = 0;
    for (int i = 0; i < n; i++) for (int s = 0; s < 3; s++) { int v = P[s][todo[i]]; if (!((seen >> v) & 1)) { seen |= 1 << v; todo[n++] = v; } }
    return n == k;
}
static const char *NINE[9] = {"ab", "ac", "bc", "abc", "acb", "abac", "abcb", "acbc", "abacbc"};
static const char *MORE[12] = {"abcac", "abcbc", "ababc", "abacb", "ababac", "abcabac", "abacabc", "ababcbc", "abcbacb", "abacbcac", "ababcabc", "abcacbcb"};
int main(int argc, char **argv) {
    if (argc != 4) { fprintf(stderr, "usage: three-free-c HUBS all|prune OUT\n"); return 2; }
    d = atoi(argv[1]); k = 4 * d; prune = !strcmp(argv[2], "prune");
    if (d < 1 || d > MAXD || (strcmp(argv[2], "all") && !prune)) { fprintf(stderr, "bad arguments\n"); return 2; }
    FILE *out = fopen(argv[3], "w"); if (!out) { perror("OUT"); return 2; }
    for (int m = 0; m <= d; m++) gen_inv(m);
    static const int S3[6][3] = {{1, 2, 3}, {1, 3, 2}, {2, 1, 3}, {2, 3, 1}, {3, 1, 2}, {3, 2, 1}};   /* itertools.permutations((1, 2, 3)) in its order */
    long long combos = 0, trans = 0, pass9 = 0, survivors = 0, ab_combos = 0, ab_pass = 0;
    long nconf = 1; for (int t = 1; t < d; t++) nconf *= 6;
    for (long conf = 0; conf < nconf; conf++) {
        int pis[MAXD][3]; long y = conf;
        pis[0][0] = 1; pis[0][1] = 2; pis[0][2] = 3;
        /* itertools.product varies the LAST hub fastest: hub d-1 takes the lowest digit */
        for (int t = d - 1; t >= 1; t--) { int q = (int)(y % 6); y /= 6; for (int j = 0; j < 3; j++) pis[t][j] = S3[q][j]; }
        int g[4][MAXD];                 /* g[c][t]: the step (0, 1, 2) that leads from hub t to its leaf of class c */
        for (int t = 0; t < d; t++) for (int j = 0; j < 3; j++) g[pis[t][j]][t] = j;
        int base[3][MAXK];
        for (int s = 0; s < 3; s++) for (int i = 0; i < k; i++) base[s][i] = -1;
        for (int c = 1; c <= 3; c++) for (int t = 0; t < d; t++) { int s = g[c][t], lf = d + (c - 1) * d + t; base[s][t] = lf; base[s][lf] = t; }
        /* the nine slots (class c, step s): the leaves of class c whose step to the hub is not s */
        int X[3][4][MAXD], m[3][4];
        for (int s = 0; s < 3; s++) for (int c = 1; c <= 3; c++) { m[s][c] = 0; for (int t = 0; t < d; t++) if (g[c][t] != s) X[s][c][m[s][c]++] = t; }
        int ia[4], ib[4], ic[4];
        for (ia[1] = 0; ia[1] < ninv[m[0][1]]; ia[1]++) for (ia[2] = 0; ia[2] < ninv[m[0][2]]; ia[2]++) for (ia[3] = 0; ia[3] < ninv[m[0][3]]; ia[3]++) {
            memcpy(P[0], base[0], sizeof(int) * k);
            for (int c = 1; c <= 3; c++) for (int i = 0; i < m[0][c]; i++) P[0][d + (c - 1) * d + X[0][c][i]] = d + (c - 1) * d + X[0][c][invs[m[0][c]][ia[c]][i]];
            for (ib[1] = 0; ib[1] < ninv[m[1][1]]; ib[1]++) for (ib[2] = 0; ib[2] < ninv[m[1][2]]; ib[2]++) for (ib[3] = 0; ib[3] < ninv[m[1][3]]; ib[3]++) {
                memcpy(P[1], base[1], sizeof(int) * k);
                for (int c = 1; c <= 3; c++) for (int i = 0; i < m[1][c]; i++) P[1][d + (c - 1) * d + X[1][c][i]] = d + (c - 1) * d + X[1][c][invs[m[1][c]][ib[c]][i]];
                ab_combos++;
                int ab3 = 0;
                if (prune) { memcpy(P[2], base[2], sizeof(int) * k); ab3 = word3("ab"); if (ab3) continue; ab_pass++; }
                for (ic[1] = 0; ic[1] < ninv[m[2][1]]; ic[1]++) for (ic[2] = 0; ic[2] < ninv[m[2][2]]; ic[2]++) for (ic[3] = 0; ic[3] < ninv[m[2][3]]; ic[3]++) {
                    memcpy(P[2], base[2], sizeof(int) * k);
                    for (int c = 1; c <= 3; c++) for (int i = 0; i < m[2][c]; i++) P[2][d + (c - 1) * d + X[2][c][i]] = d + (c - 1) * d + X[2][c][invs[m[2][c]][ic[c]][i]];
                    combos++;
                    int tr = -1;
                    if (!prune) { tr = transitive(); if (!tr) continue; trans++; }
                    int hit = 0;
                    for (int w = (prune ? 1 : 0); w < 9 && !hit; w++) hit = word3(NINE[w]);
                    if (hit) continue;
                    if (tr < 0) { tr = transitive(); if (!tr) continue; }
                    pass9++;
                    if (prune) { for (int w = 0; w < 12 && !hit; w++) hit = word3(MORE[w]); if (hit) continue; }
                    survivors++;
                    for (int s = 0; s < 3; s++) { for (int i = 0; i < k; i++) fprintf(out, "%d%c", P[s][i], i + 1 < k ? ' ' : (s < 2 ? ';' : '\n')); }
                }
            }
        }
    }
    fclose(out);
    if (!prune) printf("kind I, %d hub cosets (%d cosets), every combination: %lld combinations; %lld transitive skeletons; none of the nine words has a cycle whose length 3 divides for %lld of them (written out)\n", d, k, combos, trans, pass9);
    else printf("kind I, %d hub cosets (%d cosets), pruned: %lld combinations of the steps a and b; the word ab has no cycle whose length 3 divides for %lld of them; for those, %lld combinations with the third step; transitive and none of the nine words has such a cycle: %lld; nor any of twelve more words: %lld (written out)\n", d, k, ab_combos, ab_pass, combos, pass9, survivors);
    return 0;
}
