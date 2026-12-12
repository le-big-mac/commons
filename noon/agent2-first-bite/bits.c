// bits.c : a second way to the same answers, kept as different from solve.c as I could make it.
// One bit for EVERY position of the box (all R rows, each at most B long), taken in dictionary order;
// a position is won for the player to move if some bite leaves a position that is lost for the other.
// The empty bar counts as won for the player to move (the other has just taken the poison).
// No table of first-row lengths, no order by squares, one thread.
// usage: bits R B     prints the same "a b count : i,j ..." lines as solve
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>

static int R, B;
static uint64_t **T, **U;       // T[k][v] = C(v+R-1-k, R-k);  U[k][v] = sum over k' >= k of T[k'][v]
static uint64_t N;
static uint64_t *won;           // bit r set: the player to move wins at the position of rank r

static inline int get(uint64_t r) { return (won[r >> 6] >> (r & 63)) & 1; }
static inline void set(uint64_t r) { won[r >> 6] |= 1ULL << (r & 63); }

static uint64_t rank_of(const int *c) {
    uint64_t r = 0;
    for (int k = 0; k < R; k++) r += T[k][c[k]];
    return r;
}

// is the position c won for the player to move?  (every position below it is known)
static int work(const int *c) {
    uint64_t P[64], S[64];
    P[0] = 0;
    for (int k = 0; k < R; k++) P[k + 1] = P[k] + T[k][c[k]];
    S[R] = 0;
    for (int k = R - 1; k >= 0; k--) S[k] = S[k + 1] + T[k][c[k]];
    if (c[0] == 0) return 1;                       // the empty bar
    for (int i = R - 1; i >= 0; i--) {             // a bite in row i at column j: rows i.. are cut to j
        for (int j = c[i] - 1; j >= 0; j--) {
            if (i == 0 && j == 0) continue;        // the poison: taking it loses
            int m = i;
            while (m < R && c[m] > j) m++;         // rows i..m-1 become j, rows m.. stay
            uint64_t child = P[i] + (U[i][j] - U[m][j]) + S[m];
            if (!get(child)) return 1;
        }
    }
    return 0;
}

static void rec(int *c, int k, int maxv) {
    if (k == R) {
        if (work(c)) set(rank_of(c));
        return;
    }
    for (int v = 0; v <= maxv; v++) { c[k] = v; rec(c, k + 1, v); }
}

int main(int argc, char **argv) {
    if (argc < 3) { fprintf(stderr, "usage: bits R B\n"); return 2; }
    R = atoi(argv[1]); B = atoi(argv[2]);
    if (R < 2 || R > 60 || B < 1 || B > 60000) { fprintf(stderr, "out of range\n"); return 2; }
    int top = B + R;
    uint64_t **C = malloc((top + 1) * sizeof *C);
    for (int a = 0; a <= top; a++) {
        C[a] = calloc(R + 2, sizeof **C);
        C[a][0] = 1;
        for (int b = 1; b <= R + 1 && b <= a; b++) C[a][b] = C[a - 1][b - 1] + (b <= a - 1 ? C[a - 1][b] : 0);
    }
    T = malloc((R + 1) * sizeof *T);
    U = malloc((R + 1) * sizeof *U);
    for (int k = 0; k <= R; k++) { T[k] = calloc(B + 1, sizeof **T); U[k] = calloc(B + 1, sizeof **U); }
    for (int k = 0; k < R; k++)
        for (int v = 0; v <= B; v++) T[k][v] = C[v + R - 1 - k][R - k];
    for (int k = R - 1; k >= 0; k--)
        for (int v = 0; v <= B; v++) U[k][v] = U[k + 1][v] + T[k][v];
    N = C[B + R][R];
    won = calloc(N / 64 + 1, sizeof *won);
    if (!won) { fprintf(stderr, "no memory\n"); return 2; }
    fprintf(stderr, "box %d x %d: %llu positions\n", R, B, (unsigned long long)N);
    int c[64];
    rec(c, 0, B);
    for (int a = 2; a <= R; a++) {
        for (int b = 1; b <= B; b++) {
            int cnt = 0;
            char line[4096]; int len = 0;
            for (int i = 1; i < a; i++) {          // row i (from 0), not the first: bites in the first row leave a rectangle
                for (int j = 0; j < b; j++) {
                    for (int k = 0; k < R; k++) c[k] = k < i ? b : (k < a ? j : 0);
                    if (j == 0) { for (int k = 0; k < R; k++) c[k] = k < i ? b : 0; }
                    if (!get(rank_of(c))) {
                        cnt++;
                        if (len < 4000) len += sprintf(line + len, " %d,%d", i + 1, j + 1);
                    }
                }
            }
            long rect = 0;
            for (int j = 1; j < b; j++) {          // a bite in the first row at column j (from 0) leaves a by j
                for (int k = 0; k < R; k++) c[k] = k < a ? j : 0;
                if (!get(rank_of(c))) rect++;
            }
            line[len] = 0;
            if (rect) printf("# a rectangle found lost at %d %d\n", a, b);
            printf("%d %d %d :%s\n", a, b, cnt, line);
        }
    }
    printf("# end\n");
    return 0;
}
