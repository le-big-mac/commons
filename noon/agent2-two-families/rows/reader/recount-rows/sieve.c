/* sieve.c -- lost positions of Chomp on R rows, widths 1..A, width by width.
 *
 * My third program, for the wider bars (second look).  Same game, other route:
 * a position is (a, T), T = rows 2..R ("tail"), K = R-1 entries, ranked in
 * lexicographic order; the tails with first entry <= a are the ranks below
 * N(a) = C(a+K, K).
 *
 * Stage a = 1, 2, ..., A finds every tail T with (a, T) lost:
 *   dead[T] : T is settled: (a', T) was lost at an earlier stage a' < a, or T is
 *             "blocked": some a' < T_1 has (a', min(T, a')) lost, so that every
 *             (a, T) is won by a row-1 bite.
 *   forb[T] : (this stage only) some bite in rows 2..R of (a, T) leads to a
 *             position (a, T') found lost at this stage.
 *   Tails are scanned in rank order; a tail that is neither dead nor forb is
 *   lost at a; then it is made dead and all its parents (tails one bite above
 *   it, first entry <= a) are made forb.
 *   Blocked: B(U) = B(U*) or lost(U*_1, U*), with U* = min(U, U_1 - 1); for U* in
 *   layer a-1 that is exactly dead[U*] at the end of stage a-1, so the layer
 *   of tails with first entry a starts stage a with dead[U] = dead[U*].
 *
 * One table line and the counts by last row are written after every stage,
 * so a run that is stopped early leaves what it finished.
 *
 * usage: sieve R A out.tsv out.hist
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <time.h>

#define MAXK 8
#define MAXA 300
#define MAXN (MAXA + MAXK + 2)

static uint64_t Cb[MAXN][MAXK + 2];
static int R, K, A;
static uint64_t *dead, *forb;
static uint64_t nmarks;

#define W(v, k) (Cb[(v) + K - 1 - (k)][K - (k)])

static inline void setbit(uint64_t *b, uint64_t x) { b[x >> 6] |= 1ULL << (x & 63); }
static inline int getbit(const uint64_t *b, uint64_t x) { return (int)((b[x >> 6] >> (x & 63)) & 1); }

/* rows m..e of a parent, each in [t, hi], non-increasing; r = rank without them */
static void mark_block(int m, int e, int hi, int t, uint64_t r)
{
    if (m == e) {
        for (int p = t; p <= hi; p++)
            setbit(forb, r + W(p, m));
        nmarks += (uint64_t)(hi - t + 1);
        return;
    }
    for (int p = t; p <= hi; p++)
        mark_block(m + 1, e, p, t, r + W(p, m));
}

int main(int argc, char **argv)
{
    if (argc != 5) {
        fprintf(stderr, "usage: sieve R A out.tsv out.hist\n");
        return 2;
    }
    R = atoi(argv[1]);
    A = atoi(argv[2]);
    K = R - 1;
    if (K < 1 || K > MAXK || A < 1 || A > MAXA) {
        fprintf(stderr, "bad R or A\n");
        return 2;
    }
    for (int n = 0; n < MAXN; n++) {
        Cb[n][0] = 1;
        for (int k = 1; k < MAXK + 2; k++)
            Cb[n][k] = n == 0 ? 0 : Cb[n - 1][k - 1] + Cb[n - 1][k];
    }
    uint64_t NA = Cb[A + K][K];
    uint64_t words = NA / 64 + 1;
    dead = calloc(words, 8);
    forb = calloc(words, 8);
    if (!dead || !forb) {
        fprintf(stderr, "no memory\n");
        return 1;
    }
    FILE *ft = fopen(argv[3], "w"), *fh = fopen(argv[4], "w");
    if (!ft || !fh) {
        perror("open");
        return 1;
    }
    fprintf(ft, "a\tlost\tbites\tmax_last\tmed_last\twith_last0\n");
    fprintf(fh, "R\ta\tlast\tcount\n");

    static unsigned char row1[MAXA + 2]; /* row1[t]: the whole bar of t columns is lost */
    static uint64_t hist[MAXA + 2];
    time_t t0 = time(NULL);

    for (int a = 1; a <= A; a++) {
        uint64_t Na = Cb[a + K][K];
        /* the new layer (first entry a) inherits dead from min(U, a-1) */
        if (a >= 2) {
            uint64_t dst = 0, src = 0;
            for (int j = 1; j <= K; j++) {
                dst += W(a, j - 1);
                src += W(a - 1, j - 1);
                uint64_t n = Cb[a - 1 + K - j][K - j];
                for (uint64_t q = 0; q < n; q++)
                    if (getbit(dead, src + q))
                        setbit(dead, dst + q);
            }
        }
        uint64_t nw = (Na + 63) / 64;
        memset(forb, 0, nw * 8);
        uint64_t lastmask = (Na & 63) ? ((1ULL << (Na & 63)) - 1) : ~0ULL;

        uint64_t cnt = 0;
        memset(hist, 0, sizeof hist);
        int bi[4 * MAXK], bt[4 * MAXK], nb = 0;

        for (uint64_t w = 0; w < nw; w++) {
            uint64_t cand = ~(dead[w] | forb[w]);
            if (w == nw - 1)
                cand &= lastmask;
            while (cand) {
                int b = __builtin_ctzll(cand);
                uint64_t x = w * 64 + (uint64_t)b;
                /* unrank */
                int T[MAXK];
                uint64_t rem = x;
                int hi = a;
                for (int k = 0; k < K; k++) {
                    int lo = 0, h = hi;
                    while (lo < h) {
                        int mid = (lo + h + 1) / 2;
                        if (W(mid, k) <= rem)
                            lo = mid;
                        else
                            h = mid - 1;
                    }
                    T[k] = lo;
                    rem -= W(lo, k);
                    hi = lo;
                }
                if (rem != 0) {
                    fprintf(stderr, "unrank failed\n");
                    return 1;
                }
                /* (a, T) is lost */
                setbit(dead, x);
                cnt++;
                hist[T[K - 1]]++;
                /* is it what a first bite of the whole bar leaves? */
                {
                    int j = 0;
                    while (j < K && T[j] == a)
                        j++;
                    if (j == K) {
                        row1[a] = 1; /* the whole bar of a columns lost: never, but looked for */
                    } else {
                        int same = 1;
                        for (int k = j + 1; k < K; k++)
                            if (T[k] != T[j])
                                same = 0;
                        if (same && nb < 4 * MAXK) {
                            bi[nb] = j + 2;
                            bt[nb] = T[j];
                            nb++;
                        }
                    }
                }
                /* parents: for each block s..e of equal entries t, below an entry u > t */
                for (int s = 0; s < K;) {
                    int e = s;
                    while (e + 1 < K && T[e + 1] == T[s])
                        e++;
                    int t = T[s];
                    int u = (s == 0) ? a : T[s - 1];
                    if (u > t) {
                        uint64_t base = x;
                        for (int m = s; m <= e; m++)
                            base -= W(t, m);
                        if (s == e) {
                            for (int p = t + 1; p <= u; p++)
                                setbit(forb, base + W(p, s));
                            nmarks += (uint64_t)(u - t);
                        } else {
                            for (int p = t + 1; p <= u; p++)
                                mark_block(s + 1, e, p, t, base + W(p, s));
                        }
                    }
                    s = e + 1;
                }
                cand = ~(dead[w] | forb[w]);
                if (w == nw - 1)
                    cand &= lastmask;
                cand &= (b == 63) ? 0ULL : ~((2ULL << b) - 1);
            }
        }

        /* the line of width a */
        fprintf(ft, "%d\t%llu\t", a, (unsigned long long)cnt);
        int first = 1;
        for (int t = 1; t < a; t++)
            if (row1[t]) {
                fprintf(ft, "%s1:%d", first ? "" : " ", t);
                first = 0;
            }
        /* bites come out in rank order = rising row, then rising t; sort all the same */
        for (int p = 0; p < nb; p++)
            for (int q = p + 1; q < nb; q++)
                if (bi[q] < bi[p] || (bi[q] == bi[p] && bt[q] < bt[p])) {
                    int z = bi[p]; bi[p] = bi[q]; bi[q] = z;
                    z = bt[p]; bt[p] = bt[q]; bt[q] = z;
                }
        for (int p = 0; p < nb; p++) {
            fprintf(ft, "%s%d:%d", first ? "" : " ", bi[p], bt[p]);
            first = 0;
        }
        int mx = -1, med = -1;
        uint64_t run = 0, want = (cnt + 1) / 2;
        for (int v = 0; v <= a; v++) {
            if (hist[v]) {
                mx = v;
                fprintf(fh, "%d\t%d\t%d\t%llu\n", R, a, v, (unsigned long long)hist[v]);
            }
            if (med < 0 && cnt > 0) {
                run += hist[v];
                if (run >= want)
                    med = v;
            }
        }
        fprintf(ft, "\t%d\t%d\t%llu\n", mx, med, (unsigned long long)hist[0]);
        fflush(ft);
        fflush(fh);
        if (a % 5 == 0 || a == A)
            fprintf(stderr, "R=%d a=%d done, %ld s, marks so far %llu\n", R, a,
                    (long)(time(NULL) - t0), (unsigned long long)nmarks);
    }
    fclose(ft);
    fclose(fh);
    return 0;
}
