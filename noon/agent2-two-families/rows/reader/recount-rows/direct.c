/* direct.c -- Chomp on R rows, widths 1..A, straight from the definition.
 *
 * Every position (r1 >= r2 >= ... >= rR), 1 <= r1 <= A, gets one bit: LOST or not.
 * Positions are taken in lexicographic order (a bite always gives a lex-smaller
 * position), and for each one EVERY bite is tried until one is found that leads
 * to a lost position.  No use is made of tails or of "one lost width per tail".
 * The bite at row 1, column 1 (the poison) is not a move; (1,0,...,0) has no
 * bite and so is lost.
 *
 * usage: direct R A out.tsv
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

#define MAXR 9
#define MAXA 120

static uint64_t C[MAXA + MAXR + 2][MAXR + 2];
static int R, A;
static uint64_t *bits;

#define GET(x) ((bits[(x) >> 6] >> ((x) & 63)) & 1ULL)
#define SET(x) (bits[(x) >> 6] |= 1ULL << ((x) & 63))

/* weight of a row of length v at place k (0-based) in the rank */
#define W(v, k) (C[(v) + R - 1 - (k)][R - (k)])

static uint64_t rank_of(const int *r)
{
    uint64_t s = 0;
    for (int k = 0; k < R; k++)
        s += W(r[k], k);
    return s;
}

int main(int argc, char **argv)
{
    if (argc != 4) {
        fprintf(stderr, "usage: direct R A out.tsv\n");
        return 2;
    }
    R = atoi(argv[1]);
    A = atoi(argv[2]);
    if (R < 2 || R > MAXR - 1 || A < 1 || A > MAXA) {
        fprintf(stderr, "bad R or A\n");
        return 2;
    }
    for (int n = 0; n < MAXA + MAXR + 2; n++) {
        C[n][0] = 1;
        for (int k = 1; k < MAXR + 2; k++)
            C[n][k] = n == 0 ? 0 : C[n - 1][k - 1] + C[n - 1][k];
    }
    uint64_t N = C[A + R][R];
    bits = calloc(N / 64 + 1, 8);
    if (!bits) {
        fprintf(stderr, "no memory\n");
        return 1;
    }

    static uint64_t cnt[MAXA + 2], hist[MAXA + 2][MAXA + 2];
    int r[MAXR] = {0};
    uint64_t pre[MAXR + 1], suf[MAXR + 1];
    uint64_t x = 0, npos = 0;
    for (;;) {
        if (r[0] >= 1) {
            /* pre[k] = weight of rows before k, suf[k] = weight of rows k.. */
            pre[0] = 0;
            for (int k = 0; k < R; k++)
                pre[k + 1] = pre[k] + W(r[k], k);
            suf[R] = 0;
            for (int k = R - 1; k >= 0; k--)
                suf[k] = suf[k + 1] + W(r[k], k);
            if (pre[R] != x) {
                fprintf(stderr, "rank out of step at %llu\n", (unsigned long long)x);
                return 1;
            }
            npos++;
            int lost = 1;
            /* last rows first: their children lie close by in memory */
            for (int i = R - 1; i >= 0 && lost; i--) {
                int lo = (i == 0) ? 1 : 0;
                for (int t = r[i] - 1; t >= lo; t--) {
                    /* rows i.. become min(r[k], t) */
                    uint64_t y = pre[i];
                    int k = i;
                    while (k < R && r[k] > t) {
                        y += W(t, k);
                        k++;
                    }
                    y += suf[k];
                    if (GET(y)) {
                        lost = 0;
                        break;
                    }
                }
            }
            if (lost) {
                SET(x);
                cnt[r[0]]++;
                hist[r[0]][r[R - 1]]++;
            }
        }
        /* next position in lexicographic order */
        int i = R - 1;
        while (i >= 0 && r[i] == (i == 0 ? A : r[i - 1]))
            i--;
        if (i < 0)
            break;
        r[i]++;
        for (int k = i + 1; k < R; k++)
            r[k] = 0;
        x++;
    }
    if (x + 1 != N || npos + 1 != N) {
        fprintf(stderr, "count of positions is off\n");
        return 1;
    }

    FILE *f = fopen(argv[3], "w");
    if (!f) {
        perror(argv[3]);
        return 1;
    }
    fprintf(f, "a\tlost\tbites\tmax_last\tmed_last\twith_last0\n");
    for (int a = 1; a <= A; a++) {
        fprintf(f, "%d\t%llu\t", a, (unsigned long long)cnt[a]);
        int first = 1;
        int q[MAXR];
        for (int i = 0; i < R; i++) {
            for (int t = (i == 0 ? 1 : 0); t < a; t++) {
                for (int k = 0; k < R; k++)
                    q[k] = k < i ? a : t;
                if (GET(rank_of(q))) {
                    fprintf(f, "%s%d:%d", first ? "" : " ", i + 1, t);
                    first = 0;
                }
            }
        }
        /* longest last row, lower median of the last row, how many with last row 0 */
        uint64_t n = cnt[a];
        int mx = -1, med = -1;
        for (int v = A; v >= 0; v--)
            if (hist[a][v]) {
                mx = v;
                break;
            }
        uint64_t want = (n + 1) / 2, seen = 0;
        for (int v = 0; v <= A; v++) {
            seen += hist[a][v];
            if (n > 0 && seen >= want) {
                med = v;
                break;
            }
        }
        fprintf(f, "\t%d\t%d\t%llu\n", mx, med, (unsigned long long)hist[a][0]);
    }
    fclose(f);
    return 0;
}
