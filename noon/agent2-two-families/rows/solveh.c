// solveh.c : solve.c (the solver of "The first bite", its solving part untouched) with the list of lost positions replaced by
// counts: for every number of rows R' from 2 to R, every width x and every length v, the number of lost positions of R' rows
// whose first row has x squares and whose last row has v (a position of fewer rows counts with its missing rows as empty).
// usage: solveh R B HIST.tsv   (the bars' winning first bites go to the standard output as before; HIST.tsv: lines "R' x v count")
// solve.c : the game of Chomp in a box of R rows and B columns.
//
// A position is a staircase of row lengths x >= c[0] >= c[1] >= ... >= c[n-1], n = R-1, all <= B.
// For given lower rows c there is at most one first-row length x >= c[0] that makes a position
// from which the player to move loses ("P").  The table g holds that x for every c, or OVER when
// there is none within the box.  How g(c) follows from smaller c:
//   a bite in a lower row leaves (x, c') with c' = c with its rows from some row on cut to j;
//   so x is ruled out when x = g(c') for such a c';
//   a bite in the first row at a column inside the second row leaves (j, c cut to j), and if that is P
//   (g(c cut to j) = j) every (x, c) has a winning move and there is no P at all: "blocked";
//   otherwise g(c) is the smallest x >= max(c[0],1) not ruled out.
// The lower rows are taken in order of their number of squares, so that every c' is known before c.
//
// usage: solve R B [dump]
//   prints, for every bar of a rows (2..R) and b columns (1..B), its winning first bites as
//   "a b count : i,j i,j ..."  (bite at row i, column j, both counted from 1; the poison is 1,1)
//   with "dump" it also prints every P position of the box as "P x c0 c1 ..."
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <time.h>
#include <omp.h>

#ifdef WIDE
typedef uint16_t cell;
#define OVER 65535
#define MAXB 65000
#else
typedef uint8_t cell;
#define OVER 255
#define MAXB 253
#endif

static int R, B, n;
static uint64_t **T, **U;   // T[k][v] = C(v+n-1-k, n-k);  U[k][v] = sum over k' >= k of T[k'][v]
static uint64_t N;
static cell *g;
static uint64_t reads_total = 0;

static uint64_t rank_of(const int *c) {
    uint64_t r = 0;
    for (int k = 0; k < n; k++) r += T[k][c[k]];
    return r;
}

// the value of g for lower rows c (c[0] >= 1), all smaller ones being known
static inline cell eval(const int *c, uint64_t *mask, uint64_t *reads) {
    uint64_t P[64], S[64];
    P[0] = 0;
    for (int k = 0; k < n; k++) P[k + 1] = P[k] + T[k][c[k]];
    S[n] = 0;
    for (int k = n - 1; k >= 0; k--) S[k] = S[k + 1] + T[k][c[k]];
    const int c0 = c[0];
    const int lo = c0;                      // c0 >= 1 here
    const int nw = (B - lo) / 64 + 1;
    for (int w = 0; w < nw; w++) mask[w] = 0;
    // first the bites in the second row (i = 0): they alone can block
    int m = n;
    for (int j = 0; j < c0; j++) {
        while (c[m - 1] <= j) m--;
        uint64_t r = U[0][j] - U[m][j] + S[m];
        cell v = g[r];
        if (v != OVER) {
            if (v == j) { *reads += j + 1; return OVER; }
            if (v >= lo) mask[(v - lo) >> 6] |= 1ULL << ((v - lo) & 63);
        }
    }
    *reads += c0;
    // then the bites in the rows below
    m = n;
    for (int j = 0; j < c0; j++) {
        while (c[m - 1] <= j) m--;
        const uint64_t base = S[m] - U[m][j];
        for (int i = 1; i < m; i++) {
            cell v = g[P[i] + U[i][j] + base];
            if (v != OVER && v >= lo) mask[(v - lo) >> 6] |= 1ULL << ((v - lo) & 63);
        }
        *reads += m - 1;
    }
    for (int w = 0; w < nw; w++) {
        if (~mask[w]) {
            int x = lo + 64 * w + __builtin_ctzll(~mask[w]);
            return x <= B ? (cell)x : OVER;
        }
    }
    return OVER;
}

// fill c[k..n-1] with a sum of rem, parts at most maxv, never rising, and work each out
static void rec(int *c, int k, int rem, int maxv, uint64_t *mask, uint64_t *reads) {
    if (k == n) {
        g[rank_of(c)] = eval(c, mask, reads);
        return;
    }
    int slots = n - k;
    int lo = (rem + slots - 1) / slots, hi = rem < maxv ? rem : maxv;
    for (int v = lo; v <= hi; v++) {
        c[k] = v;
        rec(c, k + 1, rem - v, v, mask, reads);
    }
}

static uint64_t *H;     // H[((R'-2) * (B+1) + x) * (B+1) + v]
static void hist_rec(int *c, int k, int maxv) {
    if (k == n) {
        cell x = g[rank_of(c)];
        if (x != OVER) {
            int m = n; while (m > 0 && c[m - 1] == 0) m--;          // the lower rows in use
            for (int rp = (m + 1 < 2 ? 2 : m + 1); rp <= R; rp++) H[((size_t)(rp - 2) * (B + 1) + x) * (B + 1) + c[rp - 2]]++;
        }
        return;
    }
    for (int v = 0; v <= maxv; v++) {
        c[k] = v;
        hist_rec(c, k + 1, v);
    }
}

static double now(void) {
    struct timespec ts;
    clock_gettime(CLOCK_MONOTONIC, &ts);
    return ts.tv_sec + 1e-9 * ts.tv_nsec;
}

int main(int argc, char **argv) {
    if (argc < 4) { fprintf(stderr, "usage: solveh R B HIST.tsv\n"); return 2; }
    R = atoi(argv[1]); B = atoi(argv[2]);
    FILE *fh = fopen(argv[3], "w"); if (!fh) { fprintf(stderr, "cannot write %s\n", argv[3]); return 2; }
    n = R - 1;
    if (R < 2 || R > 60 || B < 1 || B > MAXB) { fprintf(stderr, "out of range\n"); return 2; }
    // Pascal's triangle up to B+n over n
    int top = B + n;
    uint64_t **C = malloc((top + 1) * sizeof *C);
    for (int a = 0; a <= top; a++) {
        C[a] = calloc(n + 2, sizeof **C);
        C[a][0] = 1;
        for (int b = 1; b <= n + 1 && b <= a; b++) {
            C[a][b] = C[a - 1][b - 1] + (b <= a - 1 ? C[a - 1][b] : 0);
            if (C[a][b] < C[a - 1][b - 1]) { fprintf(stderr, "binomial overflow\n"); return 2; }
        }
    }
    T = malloc((n + 1) * sizeof *T);
    U = malloc((n + 1) * sizeof *U);
    for (int k = 0; k <= n; k++) { T[k] = calloc(B + 1, sizeof **T); U[k] = calloc(B + 1, sizeof **U); }
    for (int k = 0; k < n; k++)
        for (int v = 0; v <= B; v++) T[k][v] = C[v + n - 1 - k][n - k];
    for (int k = n - 1; k >= 0; k--)
        for (int v = 0; v <= B; v++) U[k][v] = U[k + 1][v] + T[k][v];
    N = C[B + n][n];
    g = malloc(N * sizeof *g);
    if (!g) { fprintf(stderr, "no memory for %llu cells\n", (unsigned long long)N); return 2; }
    double t0 = now();
    fprintf(stderr, "box %d x %d: %llu settings of the lower rows, %d threads\n", R, B, (unsigned long long)N, omp_get_max_threads());
    // the empty lower rows: the single row; (1) alone is the poison: P
    g[0] = 1;
    int (*pairs)[2] = malloc((size_t)(B + 1) * (B + 1) * sizeof *pairs);
    for (int s = 1; s <= n * B; s++) {
        int np = 0;
        int lo0 = (s + n - 1) / n, hi0 = s < B ? s : B;
        for (int c0 = lo0; c0 <= hi0; c0++) {
            if (n == 1) { pairs[np][0] = c0; pairs[np][1] = 0; np++; continue; }
            int rem = s - c0, slots = n - 1;
            int lo1 = (rem + slots - 1) / slots, hi1 = rem < c0 ? rem : c0;
            for (int c1 = lo1; c1 <= hi1; c1++) { pairs[np][0] = c0; pairs[np][1] = c1; np++; }
        }
        uint64_t reads_layer = 0;
        #pragma omp parallel reduction(+:reads_layer)
        {
            int c[64];
            uint64_t mask[(MAXB + 64) / 64 + 1];
            uint64_t reads = 0;
            #pragma omp for schedule(dynamic, 1) nowait
            for (int q = 0; q < np; q++) {
                c[0] = pairs[q][0];
                if (n == 1) { g[rank_of(c)] = eval(c, mask, &reads); continue; }
                c[1] = pairs[q][1];
                rec(c, 2, s - c[0] - c[1], c[1], mask, &reads);
            }
            reads_layer += reads;
        }
        reads_total += reads_layer;
    }
    double t1 = now();
    fprintf(stderr, "solved in %.1f s; %llu table reads\n", t1 - t0, (unsigned long long)reads_total);
    // the bars
    int c[64];
    long rect_P = 0;
    for (int a = 2; a <= R; a++) {
        for (int b = 1; b <= B; b++) {
            int cnt = 0;
            char line[4096]; int len = 0;
            for (int p = 1; p <= a - 1; p++) {
                for (int t = 0; t <= b - 1; t++) {
                    for (int k = 0; k < n; k++) c[k] = k < p - 1 ? b : (k < a - 1 ? t : 0);
                    if (g[rank_of(c)] == b) {
                        cnt++;
                        if (len < 4000) len += sprintf(line + len, " %d,%d", p + 1, t + 1);
                    }
                }
            }
            // a bite in the first row leaves a rectangle of a rows: never P when a >= 2 (Gale)
            for (int t = 1; t <= b - 1; t++) {
                for (int k = 0; k < n; k++) c[k] = k < a - 1 ? t : 0;
                if (g[rank_of(c)] == t) rect_P++;
            }
            line[len] = 0;
            printf("%d %d %d :%s\n", a, b, cnt, line);
        }
    }
    printf("# rectangles of two or more rows found to be P (must be 0): %ld\n", rect_P);
    fflush(stdout);
    H = calloc((size_t)(R - 1) * (B + 1) * (B + 1), sizeof *H); if (!H) { fprintf(stderr, "no memory for the counts\n"); return 2; }
    hist_rec(c, 0, B);
    for (int rp = 2; rp <= R; rp++) for (int x = 1; x <= B; x++) for (int v = 0; v <= x; v++) { uint64_t q = H[((size_t)(rp - 2) * (B + 1) + x) * (B + 1) + v]; if (q) fprintf(fh, "%d\t%d\t%d\t%llu\n", rp, x, v, (unsigned long long)q); }
    fclose(fh);
    fprintf(stderr, "done in %.1f s\n", now() - t0);
    return 0;
}
