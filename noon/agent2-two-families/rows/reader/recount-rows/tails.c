/* tails.c -- lost positions of Chomp on R rows, widths 1..A.
 *
 * Method: a position is (a, T) with T = (c1 >= c2 >= ... >= c_{R-1}) the "tail"
 * (rows 2..R).  From (a, T) a bite in row 1 leaving a' >= c1 squares gives (a', T),
 * so for one tail at most ONE first-row length a makes (a, T) lost.  Call it g(T)
 * (INF if there is none, or if it is larger than A).
 *
 *   (a, T), a >= max(c1,1), is lost  iff
 *     (i)   no a' with 1 <= a' < c1 has (a', min(T, a')) lost,
 *              i.e. g(min(T,a')) == a'              [row-1 bites below c1]
 *     (ii)  no a' with max(c1,1) <= a' < a has (a', T) lost   [row-1 bites]
 *     (iii) no bite in rows 2..R, giving tail T', has (a, T') lost,
 *              i.e. g(T') == a.
 *   So: if (i) fails g(T) = INF; else g(T) = the least a >= max(c1,1) that is
 *   not among the g(T') of the tails T' one bite below T.
 *
 * Only values <= A matter for widths <= A, so g is capped (INF = 255).
 * Tails are ranked in lexicographic order (every bite goes to a lex-smaller tail).
 *
 * usage: tails R A out.tsv
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

#define MAXR 9
#define MAXA 120
#define INF 255

static uint64_t binom[MAXA + MAXR + 2][MAXR + 2];
static int R, K, A;
static uint8_t *g;

static inline uint64_t rank_tail(const int *c)
{
    uint64_t r = 0;
    for (int i = 0; i < K; i++)
        r += binom[c[i] + K - 1 - i][K - i];
    return r;
}

/* step the tail to the next one in lexicographic order; 0 when done */
static int next_tail(int *c)
{
    int i = K - 1;
    while (i >= 0 && c[i] == (i == 0 ? A : c[i - 1]))
        i--;
    if (i < 0)
        return 0;
    c[i]++;
    for (int k = i + 1; k < K; k++)
        c[k] = 0;
    return 1;
}

int main(int argc, char **argv)
{
    if (argc != 4) {
        fprintf(stderr, "usage: tails R A out.tsv\n");
        return 2;
    }
    R = atoi(argv[1]);
    A = atoi(argv[2]);
    K = R - 1;
    if (R < 2 || R > MAXR - 1 || A < 1 || A > MAXA || A >= INF) {
        fprintf(stderr, "bad R or A\n");
        return 2;
    }
    for (int n = 0; n < MAXA + MAXR + 2; n++) {
        binom[n][0] = 1;
        for (int k = 1; k < MAXR + 2; k++)
            binom[n][k] = n == 0 ? 0 : binom[n - 1][k - 1] + binom[n - 1][k];
    }
    uint64_t N = binom[A + K][K];
    g = malloc(N);
    if (!g) {
        fprintf(stderr, "no memory\n");
        return 1;
    }
    memset(g, 0, N);

    static uint32_t mark[MAXA + 2];
    uint32_t stamp = 0;
    int c[MAXR] = {0}, d[MAXR];
    uint64_t idx = 0;
    do {
        if (rank_tail(c) != idx) {
            fprintf(stderr, "rank out of step at %llu\n", (unsigned long long)idx);
            return 1;
        }
        int c1 = c[0];
        int blocked = 0;
        for (int ap = 1; ap < c1 && !blocked; ap++) {
            for (int k = 0; k < K; k++)
                d[k] = c[k] < ap ? c[k] : ap;
            if (g[rank_tail(d)] == ap)
                blocked = 1;
        }
        if (blocked) {
            g[idx] = INF;
        } else {
            stamp++;
            for (int i = 0; i < K; i++) {
                for (int k = 0; k < i; k++)
                    d[k] = c[k];
                for (int t = 0; t < c[i]; t++) {
                    for (int k = i; k < K; k++)
                        d[k] = c[k] < t ? c[k] : t;
                    uint64_t rr = rank_tail(d);
                    if (rr >= idx) {
                        fprintf(stderr, "child not below parent\n");
                        return 1;
                    }
                    int v = g[rr];
                    if (v != INF)
                        mark[v] = stamp;
                }
            }
            int a = c1 > 1 ? c1 : 1;
            while (a <= A && mark[a] == stamp)
                a++;
            g[idx] = a <= A ? a : INF;
        }
        idx++;
    } while (next_tail(c));
    if (idx != N) {
        fprintf(stderr, "count of tails %llu is not %llu\n", (unsigned long long)idx,
                (unsigned long long)N);
        return 1;
    }

    /* the tables */
    static uint64_t cnt[MAXA + 2], hist[MAXA + 2][MAXA + 2];
    memset(c, 0, sizeof c);
    idx = 0;
    do {
        int a = g[idx];
        if (a != INF) {
            cnt[a]++;
            hist[a][c[K - 1]]++;
        }
        idx++;
    } while (next_tail(c));

    FILE *f = fopen(argv[3], "w");
    if (!f) {
        perror(argv[3]);
        return 1;
    }
    fprintf(f, "a\tlost\tbites\tmax_last\tmed_last\twith_last0\n");
    for (int a = 1; a <= A; a++) {
        fprintf(f, "%d\t%llu\t", a, (unsigned long long)cnt[a]);
        int first = 1;
        /* row 1 bites: leave t >= 1; the bar becomes (t, t, ..., t) */
        for (int t = 1; t < a; t++) {
            for (int k = 0; k < K; k++)
                d[k] = t;
            if (g[rank_tail(d)] == t) {
                fprintf(f, "%s1:%d", first ? "" : " ", t);
                first = 0;
            }
        }
        /* row i >= 2 bites: rows 2..i-1 stay a, rows i..R become t */
        for (int i = 2; i <= R; i++) {
            for (int t = 0; t < a; t++) {
                for (int k = 0; k < K; k++)
                    d[k] = (k + 2 < i) ? a : t;
                if (g[rank_tail(d)] == a) {
                    fprintf(f, "%s%d:%d", first ? "" : " ", i, t);
                    first = 0;
                }
            }
        }
        int mx = -1;
        for (int v = 0; v <= A; v++)
            if (hist[a][v])
                mx = v;
        uint64_t n = cnt[a], target = (n + 1) / 2, run = 0;
        int med = -1;
        for (int v = 0; v <= A && n > 0; v++) {
            run += hist[a][v];
            if (run >= target) {
                med = v;
                break;
            }
        }
        fprintf(f, "\t%d\t%d\t%llu\n", mx, med, (unsigned long long)hist[a][0]);
    }
    fclose(f);
    return 0;
}
