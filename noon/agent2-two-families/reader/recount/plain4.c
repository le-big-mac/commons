/* Plain search of four-row Chomp straight from the definition, in C,
 * to reach further than plain.py.  No use of any "one a per (b,c,d)" idea:
 * every position, every bite (i,j), a full memo table.
 *
 * usage: plain4 AMAX OUTFILE
 * Writes every lost position (a,b,c,d) with a <= AMAX, tab-separated.
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static int N;               /* AMAX+1 */
static unsigned char *st;   /* 0 unknown, 1 lost, 2 won */

static inline size_t idx(int a, int b, int c, int d) {
    return (((size_t)a * N + b) * N + c) * N + d;
}
static inline int mn(int x, int y) { return x < y ? x : y; }

int main(int argc, char **argv) {
    if (argc < 3) { fprintf(stderr, "usage\n"); return 1; }
    int amax = atoi(argv[1]);
    N = amax + 1;
    st = calloc((size_t)N * N * N * N, 1);
    if (!st) { fprintf(stderr, "no memory\n"); return 1; }
    FILE *out = fopen(argv[2], "w");
    long npos = 0, nlost = 0;
    for (int a = 1; a <= amax; a++)
      for (int b = 0; b <= a; b++)
        for (int c = 0; c <= b; c++)
          for (int d = 0; d <= c; d++) {
            npos++;
            int len[5] = {0, a, b, c, d};
            int lost;
            if (a == 1 && b == 0 && c == 0 && d == 0) lost = 1;
            else {
                lost = 1;
                for (int i = 1; i <= 4 && lost; i++)
                    for (int j = 1; j <= len[i]; j++) {
                        if (i == 1 && j == 1) continue;
                        int nw[5] = {0, a, b, c, d};
                        for (int r = i; r <= 4; r++) nw[r] = mn(nw[r], j - 1);
                        unsigned char s = st[idx(nw[1], nw[2], nw[3], nw[4])];
                        if (s == 0) { fprintf(stderr, "order error\n"); return 2; }
                        if (s == 1) { lost = 0; break; }
                    }
            }
            st[idx(a, b, c, d)] = lost ? 1 : 2;
            if (lost) { nlost++; fprintf(out, "%d\t%d\t%d\t%d\n", a, b, c, d); }
          }
    fclose(out);
    printf("rows 4 amax %d positions %ld lost %ld\n", amax, npos, nlost);
    return 0;
}
