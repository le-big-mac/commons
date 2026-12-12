/* Lost positions of three-row and four-row Chomp, level by level tables.
 *
 * METHOD (four rows; three rows is the same with one coordinate fewer).
 * Write a position as (a; t) with t = (b,c,d) the "tail", a >= b.
 * Fact 1: for a given tail t there is at most one a with (a; t) lost, because
 *   from (a'; t), a' > a >= b, the bite (row 1, column a+1) leaves (a; t).
 * Call that a f(t) (or "none").
 * The bites from (a; t):
 *   - rows 2..4: leave (a; t') where t' runs over the tails reachable from t
 *     by one bite of the three-row tail (column 1 of row 2 included: t'=(0,0,0)).
 *     Such a bite leaves a lost position exactly when f(t') = a.
 *   - row 1, column k+1 with k >= b: leaves (k; t); lost exactly when f(t) = k.
 *   - row 1, column k+1 with 1 <= k < b: leaves (k; k, min(c,k), min(d,k)),
 *     which is (k; t') for the tail t' reached from t by the row-2 bite at
 *     column k+1; lost exactly when f(t') = k.  This does not depend on a.
 *     If it happens for some k, NO (a; t) is lost: the tail is "killed".
 * Hence, for a tail that is not killed,
 *     f(t) = the least a >= b that is not in F(t) = { f(t') : t' one bite below t }.
 * (For b <= a' < f(t): a' is in F(t), so (a'; t) has a bite to a lost position.)
 *
 * The program walks the tails in lexicographic order and keeps F(t) as the
 * union of three bit sets:
 *   R2[c][d] = { f(k, min(c,k), min(d,k)) : k < b }   (kept per (c,d), grows with b)
 *   R3[d]    = { f(b, k, min(d,k)) : k < c }          (kept per d, for the current b)
 *   R4       = { f(b, c, k) : k < d }                 (for the current b, c)
 * and a flag kill2[c][d] = "some k < b has f(k, min(c,k), min(d,k)) = k".
 * Only values <= A are stored; a tail whose least free a exceeds A has no
 * lost position within the table and is simply not recorded (everything that
 * IS recorded is exact, since membership of a <= A in F(t) only needs the
 * recorded values).
 *
 * usage: chomp ROWS A OUTTSV [DUMPMAX DUMPFILE [HISTPREFIX]]
 *   OUTTSV    the table, one line per level
 *   DUMPFILE  every lost position with a <= DUMPMAX (text), for comparison
 *   HISTPREFIX (four rows) raw uint32 histograms per level, for later study
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

typedef uint64_t u64;
typedef uint32_t u32;

static int A, W;

static inline void setbit(u64 *s, int v) { s[v >> 6] |= 1ULL << (v & 63); }

typedef struct { int a, i, j; } bite_t;
static bite_t *bites; static long nbites = 0, capbites = 0;
static void addbite(int a, int i, int j) {
    if (nbites == capbites) { capbites = capbites ? 2 * capbites : 1024; bites = realloc(bites, capbites * sizeof(bite_t)); }
    bites[nbites].a = a; bites[nbites].i = i; bites[nbites].j = j; nbites++;
}
static int cmpbite(const void *x, const void *y) {
    const bite_t *p = x, *q = y;
    if (p->a != q->a) return p->a < q->a ? -1 : 1;
    if (p->i != q->i) return p->i < q->i ? -1 : 1;
    if (p->j != q->j) return p->j < q->j ? -1 : 1;
    return 0;
}

static int lower_median_u32(const u32 *h, long n) {
    long r = (n + 1) / 2, cum = 0;
    for (int v = 0; v <= A; v++) { cum += h[v]; if (cum >= r) return v; }
    return -1;
}
static int lower_median_u8(const unsigned char *h, long n) {
    long r = (n + 1) / 2, cum = 0;
    for (int v = 0; v <= A; v++) { cum += h[v]; if (cum >= r) return v; }
    return -1;
}

static void *xcalloc(size_t n, size_t s) {
    void *p = calloc(n, s);
    if (!p) { fprintf(stderr, "no memory for %zu x %zu\n", n, s); exit(1); }
    return p;
}

static void print_bites(FILE *out, int a, long *pos) {
    int first = 1;
    while (*pos < nbites && bites[*pos].a < a) (*pos)++;
    while (*pos < nbites && bites[*pos].a == a) {
        if (a >= 2) { fprintf(out, "%s%d,%d", first ? "" : " ", bites[*pos].i, bites[*pos].j); first = 0; }
        (*pos)++;
    }
}

static int four(const char *outtsv, int dumpmax, const char *dumpfile, const char *histprefix) {
    size_t npairs = (size_t)(A + 1) * (A + 2) / 2;
    u64 *R2 = xcalloc(npairs * W, 8);
    unsigned char *kill2 = xcalloc(npairs, 1);
    u64 *E = xcalloc((size_t)(A + 1) * W, 8);
    unsigned char *killE = xcalloc(A + 1, 1);
    u64 *T = xcalloc(W, 8); int killT = 0;
    u64 *R3 = xcalloc((size_t)(A + 1) * W, 8);
    u64 *P3 = xcalloc(W, 8);
    u64 *R4 = xcalloc(W, 8);
    long *count = xcalloc(A + 1, sizeof(long));
    int *maxd = xcalloc(A + 1, sizeof(int));
    u32 *hd = xcalloc((size_t)(A + 1) * (A + 1), 4);
    u32 *hc = xcalloc((size_t)(A + 1) * (A + 1), 4);
    u32 *hb = xcalloc((size_t)(A + 1) * (A + 1), 4);
    for (int a = 0; a <= A; a++) maxd[a] = -1;
    FILE *dump = dumpfile ? fopen(dumpfile, "w") : NULL;
    long nkilled = 0, nbeyond = 0, ntails = 0;

    for (int b = 0; b <= A; b++) {
        int w0 = b >> 6;
        /* a >= b, and a >= 1: the poisoned square is always there */
        u64 lowmask = b == 0 ? 1ULL : (1ULL << (b & 63)) - 1;
        /* E[b] starts as T = { f(k,k,k) : k < b } */
        memcpy(E + (size_t)b * W, T, (size_t)W * 8); killE[b] = killT;
        /* R2[b][d] for the new c = b starts as E[d] = {f(k,k,k):k<d} + {f(k,k,d): d<=k<b} */
        size_t rowb = (size_t)b * (b + 1) / 2;
        for (int d = 0; d <= b; d++) {
            memcpy(R2 + (rowb + d) * W, E + (size_t)d * W, (size_t)W * 8);
            kill2[rowb + d] = killE[d];
        }
        memset(P3, 0, (size_t)W * 8);
        for (int c = 0; c <= b; c++) {
            size_t rowc = (size_t)c * (c + 1) / 2;
            /* R3[c] for the new d = c starts as P3 = { f(b,k,k) : k < c } */
            memcpy(R3 + (size_t)c * W, P3, (size_t)W * 8);
            memset(R4, 0, (size_t)W * 8);
            for (int d = 0; d <= c; d++) {
                ntails++;
                u64 *r2 = R2 + (rowc + d) * W;
                u64 *r3 = R3 + (size_t)d * W;
                int v = -1;
                if (kill2[rowc + d]) nkilled++;
                else {
                    int w = w0;
                    u64 x = r2[w] | r3[w] | R4[w] | lowmask;
                    while (x == ~0ULL) { w++; if (w >= W) break; x = r2[w] | r3[w] | R4[w]; }
                    if (w < W) { v = (w << 6) + __builtin_ctzll(~x); if (v > A) v = -1; }
                    if (v < 0) nbeyond++;
                }
                if (v >= 0) {
                    /* (v; b,c,d) is lost */
                    count[v]++;
                    if (d > maxd[v]) maxd[v] = d;
                    hd[(size_t)v * (A + 1) + d]++;
                    hc[(size_t)v * (A + 1) + c]++;
                    hb[(size_t)v * (A + 1) + b]++;
                    if (dump && v <= dumpmax) fprintf(dump, "%d\t%d\t%d\t%d\n", v, b, c, d);
                    /* winning first bites of the bar of v columns */
                    if (b == c && c == d) { if (v == b) addbite(v, 1, d + 1); else addbite(v, 2, d + 1); }
                    else if (v == b && c == d) addbite(v, 3, d + 1);
                    else if (v == b && b == c) addbite(v, 4, d + 1);
                    setbit(R4, v);
                    setbit(r3, v);
                    if (d == c) setbit(P3, v);
                    setbit(r2, v);
                    if (v == b) kill2[rowc + d] = 1;
                    if (c == b) {
                        setbit(E + (size_t)d * W, v);
                        if (v == b) killE[d] = 1;
                        if (d == b) { setbit(T, v); if (v == b) killT = 1; }
                    }
                }
            }
        }
    }
    if (dump) fclose(dump);
    qsort(bites, nbites, sizeof(bite_t), cmpbite);
    FILE *out = fopen(outtsv, "w");
    fprintf(out, "a\tlost\tbites\tmax_d\tmed_d\tmed_c\tmed_b\n");
    long pos = 0, total = 0;
    for (int a = 1; a <= A; a++) {
        total += count[a];
        fprintf(out, "%d\t%ld\t", a, count[a]);
        print_bites(out, a, &pos);
        fprintf(out, "\t%d\t%d\t%d\t%d\n", maxd[a],
                lower_median_u32(hd + (size_t)a * (A + 1), count[a]),
                lower_median_u32(hc + (size_t)a * (A + 1), count[a]),
                lower_median_u32(hb + (size_t)a * (A + 1), count[a]));
    }
    fclose(out);
    if (histprefix) {
        char name[4096];
        const char *nm[3] = {"d", "c", "b"}; u32 *hh[3] = {hd, hc, hb};
        for (int q = 0; q < 3; q++) {
            snprintf(name, sizeof name, "%s.hist_%s.u32", histprefix, nm[q]);
            FILE *f = fopen(name, "wb");
            fwrite(hh[q], 4, (size_t)(A + 1) * (A + 1), f);
            fclose(f);
        }
    }
    printf("rows 4 A %d tails %ld killed %ld beyond %ld lost(a<=A) %ld\n", A, ntails, nkilled, nbeyond, total);
    return 0;
}

static int three(const char *outtsv, int dumpmax, const char *dumpfile) {
    u64 *R2 = xcalloc((size_t)(A + 1) * W, 8);
    unsigned char *kill2 = xcalloc(A + 1, 1);
    u64 *T = xcalloc(W, 8); int killT = 0;
    u64 *R3 = xcalloc(W, 8);
    long *count = xcalloc(A + 1, sizeof(long));
    int *maxc = xcalloc(A + 1, sizeof(int));
    unsigned char *hc = xcalloc((size_t)(A + 1) * (A + 1), 1);
    unsigned char *hb = xcalloc((size_t)(A + 1) * (A + 1), 1);
    for (int a = 0; a <= A; a++) maxc[a] = -1;
    FILE *dump = dumpfile ? fopen(dumpfile, "w") : NULL;
    long nkilled = 0, nbeyond = 0, ntails = 0;

    for (int b = 0; b <= A; b++) {
        int w0 = b >> 6;
        /* a >= b, and a >= 1: the poisoned square is always there */
        u64 lowmask = b == 0 ? 1ULL : (1ULL << (b & 63)) - 1;
        /* R2[b] for the new c = b starts as T = { f(k,k) : k < b } */
        memcpy(R2 + (size_t)b * W, T, (size_t)W * 8); kill2[b] = killT;
        memset(R3, 0, (size_t)W * 8);
        for (int c = 0; c <= b; c++) {
            ntails++;
            u64 *r2 = R2 + (size_t)c * W;
            int v = -1;
            if (kill2[c]) nkilled++;
            else {
                int w = w0;
                u64 x = r2[w] | R3[w] | lowmask;
                while (x == ~0ULL) { w++; if (w >= W) break; x = r2[w] | R3[w]; }
                if (w < W) { v = (w << 6) + __builtin_ctzll(~x); if (v > A) v = -1; }
                if (v < 0) nbeyond++;
            }
            if (v >= 0) {
                count[v]++;
                if (c > maxc[v]) maxc[v] = c;
                if (hc[(size_t)v * (A + 1) + c] == 255 || hb[(size_t)v * (A + 1) + b] == 255) { fprintf(stderr, "hist overflow\n"); return 3; }
                hc[(size_t)v * (A + 1) + c]++;
                hb[(size_t)v * (A + 1) + b]++;
                if (dump && v <= dumpmax) fprintf(dump, "%d\t%d\t%d\n", v, b, c);
                if (b == c) { if (v == b) addbite(v, 1, c + 1); else addbite(v, 2, c + 1); }
                else if (v == b) addbite(v, 3, c + 1);
                setbit(R3, v);
                setbit(r2, v);
                if (v == b) kill2[c] = 1;
                if (c == b) { setbit(T, v); if (v == b) killT = 1; }
            }
        }
    }
    if (dump) fclose(dump);
    qsort(bites, nbites, sizeof(bite_t), cmpbite);
    FILE *out = fopen(outtsv, "w");
    fprintf(out, "a\tlost\tbites\tmax_c\tmed_c\tmed_b\n");
    long pos = 0, total = 0;
    for (int a = 1; a <= A; a++) {
        total += count[a];
        fprintf(out, "%d\t%ld\t", a, count[a]);
        print_bites(out, a, &pos);
        fprintf(out, "\t%d\t%d\t%d\n", maxc[a],
                lower_median_u8(hc + (size_t)a * (A + 1), count[a]),
                lower_median_u8(hb + (size_t)a * (A + 1), count[a]));
    }
    fclose(out);
    printf("rows 3 A %d tails %ld killed %ld beyond %ld lost(a<=A) %ld\n", A, ntails, nkilled, nbeyond, total);
    return 0;
}

int main(int argc, char **argv) {
    if (argc < 4) { fprintf(stderr, "usage: chomp ROWS A OUTTSV [DUMPMAX DUMPFILE [HISTPREFIX]]\n"); return 1; }
    int rows = atoi(argv[1]);
    A = atoi(argv[2]);
    W = (A >> 6) + 1;
    int dumpmax = argc > 5 ? atoi(argv[4]) : 0;
    const char *dumpfile = argc > 5 ? argv[5] : NULL;
    const char *histprefix = argc > 6 ? argv[6] : NULL;
    if (rows == 4) return four(argv[3], dumpmax, dumpfile, histprefix);
    if (rows == 3) return three(argv[3], dumpmax, dumpfile);
    fprintf(stderr, "ROWS must be 3 or 4\n");
    return 1;
}
