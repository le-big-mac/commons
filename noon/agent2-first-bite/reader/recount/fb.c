/* fb.c -- winning first bites of every Chomp bar inside a box of R rows by B columns.
 *
 * A position is a staircase (r1 >= r2 >= ... >= rR), row lengths, 0 <= r <= B.
 * "rest" = rows 2..R = (r2, x_1, ..., x_n) with n = R-2.
 * For a fixed rest at most one first-row length r1 makes (r1, rest) a LOST position
 * for the player to move (two such lengths would be joined by a first-row bite).
 * f(rest) = that length if it is <= B, else INFV.
 *
 * (r1, rest) is lost for the mover iff no bite leads to a lost position. Bites:
 *  (a) row 1, column j > r2      -> (j-1, rest)                      lost iff f(rest) == j-1
 *  (b) row 1, column 2 <= j <= r2-> (j-1, j-1, min(x, j-1))          lost iff f(j-1, min(x,j-1)) == j-1
 *  (c) row 2, column j <= r2     -> (r1, j-1, min(x, j-1))           lost iff f(j-1, min(x,j-1)) == r1
 *  (d) row i+2, column j <= x_i  -> (r1, r2, x') x' = x bitten at i,j lost iff f(r2, x') == r1
 * Hence: if some c in 1..r2-1 has f(c, min(x,c)) == c, no r1 works (INFV);
 * otherwise f(rest) = the least r1 >= max(r2,1) that is not among
 *     { f(c, min(x,c)) : 0 <= c < r2 }  and  { f(r2, x') : x' one bite below x }.
 *
 * Storage: one byte per rest, C(R-1+B, R-1) bytes.  The bytes of one x (all r2 = x_1..B)
 * are contiguous: index = G[x_1] + (B-x_1+1)*rank(x_2..x_n) + (r2-x_1), rank = lexicographic.
 *
 * Order of work: x is cut into a prefix (first K rows) and a suffix. All x with the same
 * prefix form a block, done by one thread in lexicographic order. Blocks whose prefixes
 * have the same sum of squares never read one another, so they run in parallel, sum by sum.
 *
 * Build: gcc -O2 -fopenmp -DNW=1 (B <= 62) or -DNW=4 (B <= 254).
 */
#define _GNU_SOURCE
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <sys/mman.h>
#include <omp.h>

#ifndef NW
#define NW 1
#endif
#define INFV (64 * NW - 1)
#define MAXR 40
#define MAXB 254
#define POISON 0xFE

static int R, B, n, K;
static uint64_t W[MAXR + 3][MAXB + 2];  /* W[k][v] = C(v+n-k, n-k+1), k = 2..n */
static uint64_t CW[MAXR + 3][MAXB + 2]; /* CW[m][c] = sum_{k=2..m} W[k][c]      */
static uint64_t G[MAXB + 3];
static uint8_t *f;
static uint64_t total;

static uint64_t bn[MAXB + MAXR + 4][MAXR + 3];
static uint64_t sat_add(uint64_t a, uint64_t b) { return (a > UINT64_MAX - b) ? UINT64_MAX : a + b; }
static void make_binom(void) {
    for (int a = 0; a < MAXB + MAXR + 4; a++)
        for (int b = 0; b < MAXR + 3; b++)
            bn[a][b] = (b == 0) ? 1 : (a == 0) ? 0 : sat_add(bn[a - 1][b - 1], bn[a - 1][b]);
}

typedef struct { uint64_t w[NW]; } mask;

static inline void mset(mask *m, unsigned v) {
#if NW == 1
    m->w[0] |= 1ull << v;
#else
    m->w[v >> 6] |= 1ull << (v & 63);
#endif
}

/* least bit position >= lo that is clear in (a|b); 64*NW if none */
static inline int first_zero_from(const mask *a, const mask *b, int lo) {
    for (int w = lo >> 6; w < NW; w++) {
        uint64_t m = ~(a->w[w] | b->w[w]);
        if (w == (lo >> 6)) m &= ~0ull << (lo & 63);
        if (m) return w * 64 + __builtin_ctzll(m);
    }
    return 64 * NW;
}

static void die(const char *s) { fprintf(stderr, "FATAL: %s\n", s); exit(2); }

/* one block: all x with the given first K rows */
static uint64_t run_block(const uint8_t *pre, const uint8_t **q, const uint8_t **tp, mask *forb) {
    int x[MAXR + 4];
    uint64_t Pre[MAXR + 4], Suf[MAXR + 5];
    uint64_t pairs = 0;
    for (int i = 1; i <= K; i++) x[i] = pre[i - 1];
    for (int i = K + 1; i <= n; i++) x[i] = 0;
    const int x1 = x[1], L = B - x1 + 1;
    uint64_t rank = 0;
    for (int i = 2; i <= n; i++) rank += W[i][x[i]];
    const uint8_t *fx = f + G[x1];
    uint8_t *out = f + G[x1] + (uint64_t)L * rank;

    for (;;) {
        Pre[2] = 0;
        for (int i = 2; i <= n; i++) Pre[i + 1] = Pre[i] + W[i][x[i]];
        Suf[n + 1] = 0;
        for (int i = n; i >= 2; i--) Suf[i] = Suf[i + 1] + W[i][x[i]];

        /* pass 1: where the bytes of every x' (one bite below x) stand */
        int nq = 0, h = n;
        for (int c = 0; c < x1; c++) {
            while (x[h] <= c) h--; /* h = number of rows of x longer than c */
            uint64_t common = Suf[h + 1] + CW[h][c];
            const uint8_t *b1 = f + G[c] + (uint64_t)(B - c + 1) * common; /* bite in row 1 of x: x'_1 = c */
            tp[c] = b1;
            __builtin_prefetch(b1);
            q[nq] = b1 + (x1 - c);
            __builtin_prefetch(q[nq]);
            nq++;
            for (int i = 2; i <= h; i++) {
                q[nq] = fx + (uint64_t)L * (Pre[i] - CW[i - 1][c] + common);
                __builtin_prefetch(q[nq]);
                nq++;
            }
        }
        pairs += nq;

        /* pass 2: forbidden first-row lengths, for every r2 = x1 + d */
        memset(forb, 0, sizeof(mask) * L);
        for (int s = 0; s < nq; s++) {
            const uint8_t *p = q[s];
            for (int d = 0; d < L; d++) {
#ifdef CHECK
                if (p[d] == POISON) die("read of a byte not yet written (pass 2)");
#endif
                mset(&forb[d], p[d]);
            }
        }
        mask used;
        memset(&used, 0, sizeof used);
        int dead = 0;
        for (int c = 0; c < x1; c++) {
            unsigned t = *tp[c];
#ifdef CHECK
            if (t == POISON) die("read of a byte not yet written (row-2 bites)");
#endif
            mset(&used, t);
            if (t == (unsigned)c) dead = 1;
        }

        /* pass 3: the least allowed length */
        for (int d = 0; d < L; d++) {
            int r2 = x1 + d;
            if (dead) { out[d] = INFV; continue; }
            int lo = r2 > 1 ? r2 : 1;
            int v = first_zero_from(&used, &forb[d], lo);
            if (v > B) { out[d] = INFV; continue; }
            out[d] = (uint8_t)v;
            mset(&used, v);
            if (v == r2) dead = 1;
        }

        /* next x in the block */
        out += L;
        int t = n;
        while (t > K && x[t] == x[t - 1]) t--;
        if (t == K) break;
        x[t]++;
        for (int u = t + 1; u <= n; u++) x[u] = 0;
    }
    return pairs;
}

static uint8_t f_at(const int *rows /* rows[1..R] */) {
    /* rest = rows 2..R ; x_k = rows[k+2] */
    int x1 = rows[3];
    uint64_t rank = 0;
    for (int k = 2; k <= n; k++) rank += W[k][rows[k + 2]];
    uint8_t v = f[G[x1] + (uint64_t)(B - x1 + 1) * rank + (rows[2] - x1)];
#ifdef CHECK
    if (v == POISON) die("read of a byte not yet written (answers)");
#endif
    return v;
}

/* prefixes */
static uint8_t *pfx;
static uint64_t npfx;
static void gen_prefix(int pos, int bound, uint8_t *cur, uint8_t *dst, uint64_t *cnt) {
    if (pos == K) {
        if (dst) memcpy(dst + (*cnt) * K, cur, K);
        (*cnt)++;
        return;
    }
    for (int v = 0; v <= bound; v++) {
        cur[pos] = (uint8_t)v;
        gen_prefix(pos + 1, v, cur, dst, cnt);
    }
}

int main(int argc, char **argv) {
    if (argc < 4) { fprintf(stderr, "usage: %s R B outfile [K]\n", argv[0]); return 1; }
    R = atoi(argv[1]);
    B = atoi(argv[2]);
    const char *outname = argv[3];
    n = R - 2;
    if (R < 3 || R > MAXR) die("need 3 <= R <= 40");
    if (B < 1 || B > 64 * NW - 2 || B > MAXB) die("B too large for this build (NW)");
    K = (argc > 4) ? atoi(argv[4]) : (n + 1) / 2;
    if (K < 1) K = 1;
    if (K > n) K = n;
    double t0 = omp_get_wtime();

    make_binom();
    for (int k = 2; k <= n; k++)
        for (int v = 0; v <= B; v++) W[k][v] = bn[v + n - k][n - k + 1];
    for (int c = 0; c <= B; c++) {
        CW[1][c] = 0;
        for (int m = 2; m <= n; m++) CW[m][c] = CW[m - 1][c] + W[m][c];
    }
    G[0] = 0;
    for (int c = 0; c <= B; c++) G[c + 1] = G[c] + (uint64_t)(B - c + 1) * bn[c + n - 1][n - 1];
    total = G[B + 1];
    if (total != bn[B + R - 1][R - 1] || total == UINT64_MAX) die("size of the table does not match C(R-1+B, R-1)");
    fprintf(stderr, "box %d x %d : n=%d K=%d NW=%d threads=%d table bytes=%llu\n", R, B, n, K, NW,
            omp_get_max_threads(), (unsigned long long)total);

    size_t alloc = (total + (2u << 20)) & ~(size_t)((2u << 20) - 1);
    f = aligned_alloc(2u << 20, alloc);
    if (!f) die("no memory");
    madvise(f, alloc, MADV_HUGEPAGE);
#ifdef CHECK
    memset(f, POISON, alloc);
#endif

    /* prefixes, sorted by their sum */
    uint8_t cur[MAXR];
    npfx = 0;
    gen_prefix(0, B, cur, NULL, &npfx);
    if (npfx != bn[K + B][K]) die("prefix count");
    uint8_t *tmp = malloc(npfx * K);
    pfx = malloc(npfx * K);
    uint64_t cnt = 0;
    gen_prefix(0, B, cur, tmp, &cnt);
    int nlev = K * B + 1;
    uint64_t *start = calloc(nlev + 2, sizeof(uint64_t));
    for (uint64_t i = 0; i < npfx; i++) {
        int s = 0;
        for (int j = 0; j < K; j++) s += tmp[i * K + j];
        start[s + 2]++;
    }
    for (int s = 2; s < nlev + 2; s++) start[s] += start[s - 1];
    for (uint64_t i = 0; i < npfx; i++) {
        int s = 0;
        for (int j = 0; j < K; j++) s += tmp[i * K + j];
        memcpy(pfx + (start[s + 1]++) * K, tmp + i * K, K);
    }
    free(tmp);
    /* now level s occupies [start[s], start[s+1]) */

    uint64_t pairs = 0;
    #pragma omp parallel reduction(+ : pairs)
    {
        const uint8_t **q = malloc(sizeof(uint8_t *) * (size_t)(n * B + 1));
        const uint8_t **tp = malloc(sizeof(uint8_t *) * (size_t)(B + 1));
        mask *forb = malloc(sizeof(mask) * (size_t)(B + 1));
        for (int s = 0; s < nlev; s++) {
            #pragma omp for schedule(dynamic, 1)
            for (uint64_t i = start[s]; i < start[s + 1]; i++) pairs += run_block(pfx + i * K, q, tp, forb);
            #pragma omp master
            if (s % 10 == 0 || s == nlev - 1)
                fprintf(stderr, "  level %d of %d done at %.1f s\n", s, nlev - 1, omp_get_wtime() - t0);
        }
        free(q); free(tp); free(forb);
    }
    double t1 = omp_get_wtime();

    /* number of lost positions in the box (one per rest whose f <= B) */
    uint64_t nlost = 0;
    #pragma omp parallel for reduction(+ : nlost) schedule(static)
    for (uint64_t i = 0; i < total; i++) nlost += (f[i] != INFV);

    /* answers */
    FILE *o = fopen(outname, "w");
    if (!o) die("cannot write the output file");
    int rows[MAXR + 4];
    long nbars = 0, nmulti = 0, nzero = 0;
    for (int a = 2; a <= R; a++)
        for (int b = 1; b <= B; b++) {
            static int bi[MAXR * MAXB + 4], bj[MAXR * MAXB + 4];
            int count = 0;
            for (int i = 1; i <= a; i++)
                for (int j = 1; j <= b; j++) {
                    if (i == 1 && j == 1) continue;
                    for (int t = 1; t <= R; t++) rows[t] = (t < i) ? b : (t <= a) ? j - 1 : 0;
                    if (f_at(rows) == rows[1]) { bi[count] = i; bj[count] = j; count++; }
                }
            fprintf(o, "%d %d %d :", a, b, count);
            for (int s = 0; s < count; s++) fprintf(o, " %d,%d", bi[s], bj[s]);
            fprintf(o, "\n");
            nbars++;
            if (count > 1) nmulti++;
            if (count == 0) nzero++;
        }
    fclose(o);
    fprintf(stderr,
            "DONE box %d x %d : bars=%ld with_more_than_one=%ld with_none=%ld lost_positions_in_box=%llu "
            "pairs=%llu table_seconds=%.1f total_seconds=%.1f\n",
            R, B, nbars, nmulti, nzero, (unsigned long long)nlost, (unsigned long long)pairs, t1 - t0,
            omp_get_wtime() - t0);
    return 0;
}
