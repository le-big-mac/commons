/* chomp2.c: the same method as chomp.c (read the long comment there), laid out
 * so that it reaches further within 4 GB:
 *   - the bit sets R2[c][d] are stored in "planes", one plane per 64 values of a,
 *     plane w holding bits a = 64w..64w+63 for every pair (c,d).  At step b only
 *     the planes w >= b/64 can still be asked (the search is for a >= b), so the
 *     older planes are given back to the system.
 *   - histograms are 16-bit (a count per (a,d), (a,c) or (a,b) is at most a+1,
 *     because (a,c,d) has at most one b and (a,b,c) at most one d; overflow is checked).
 *   - for four rows the histograms of c and b are kept in two parts, d <= q and
 *     d > q with q = floor(0.4379 a), so that the level "under the cut" can be studied.
 *   - for three rows a bit per (a,c) and per (a,b) is enough (at most one lost
 *     position each; a second one stops the program).
 *
 * usage: chomp2 ROWS A OUTPREFIX [DLO DHI t|b]
 *   OUTPREFIX.tsv       the table (same columns as chomp.c)
 *   OUTPREFIX-cut.tsv   four rows: a, lost, bite row, bite column, q, lost with d<=q,
 *                       lower medians of d, c, b among those
 *   OUTPREFIX.h*.u16    four rows: raw histograms (A+1)x(A+1), 16-bit
 *   OUTPREFIX.dump      every lost position with DLO <= a <= DHI, text (t) or 16-bit binary (b)
 */
#define _GNU_SOURCE
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <time.h>
#include <sys/mman.h>

typedef uint64_t u64;
typedef uint16_t u16;

#define BLK 256
#define HCAP 4096
#ifndef PF
#define PF 32
#endif

static int A, W;
static size_t mapped = 0, peak = 0;

static void *big(size_t bytes) {
    void *p = mmap(NULL, bytes, PROT_READ | PROT_WRITE, MAP_PRIVATE | MAP_ANONYMOUS, -1, 0);
    if (p == MAP_FAILED) { fprintf(stderr, "mmap of %zu bytes failed\n", bytes); exit(1); }
    mapped += bytes; if (mapped > peak) peak = mapped;
    return p;
}
static void unbig(void *p, size_t bytes) { munmap(p, bytes); mapped -= bytes; }
static void *xcalloc(size_t n, size_t s) {
    void *p = calloc(n, s);
    if (!p) { fprintf(stderr, "no memory for %zu x %zu\n", n, s); exit(1); }
    return p;
}
static inline size_t off(size_t c) { return c * (c + 1) / 2; }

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
static void print_bites(FILE *out, int a, long *pos) {
    int first = 1;
    while (*pos < nbites && bites[*pos].a < a) (*pos)++;
    while (*pos < nbites && bites[*pos].a == a) {
        if (a >= 2) { fprintf(out, "%s%d,%d", first ? "" : " ", bites[*pos].i, bites[*pos].j); first = 0; }
        (*pos)++;
    }
}

/* lower median over the histogram h1 (+ h2 if not NULL), restricted to values <= vmax */
static int lower_median16(const u16 *h1, const u16 *h2, int vmax, long n) {
    long r = (n + 1) / 2, cum = 0;
    if (n == 0) return -1;
    for (int v = 0; v <= vmax; v++) { cum += h1[v]; if (h2) cum += h2[v]; if (cum >= r) return v; }
    return -1;
}
static inline void inc16(u16 *p) { if (*p == 65535) { fprintf(stderr, "16-bit histogram overflow\n"); exit(3); } (*p)++; }

static void stamp(const char *what, int b) {
    time_t t = time(NULL); struct tm g; gmtime_r(&t, &g);
    fprintf(stderr, "%02d:%02d:%02d UTC %s b=%d mapped %.2f GB peak %.2f GB\n", g.tm_hour, g.tm_min, g.tm_sec, what, b, mapped / 1e9, peak / 1e9);
}

static int four(const char *prefix, int dlo, int dhi, int dbin) {
    char name[4096];
    int nblk = A / BLK + 1;
    size_t N1 = (size_t)(A + 1);
    if (A >= 65535) { fprintf(stderr, "A too large for 16-bit records\n"); return 1; }
    u64 ***base = xcalloc(W, sizeof(u64 **));
    for (int w = 0; w < W; w++) base[w] = xcalloc(nblk, sizeof(u64 *));
    size_t *blkwords = xcalloc(nblk, sizeof(size_t));
    for (int g = 0; g < nblk; g++) {
        size_t lo = (size_t)g * BLK, hi = lo + BLK; if (hi > N1) hi = N1;
        blkwords[g] = off(hi) - off(lo);
    }
    size_t *rowoff = xcalloc(N1, sizeof(size_t));
    for (size_t c = 0; c < N1; c++) rowoff[c] = off(c) - off((c / BLK) * BLK);
    unsigned char *kill2 = big(off(N1));
    u64 *E = xcalloc((size_t)W * N1, 8);       /* E[w*N1 + d] */
    unsigned char *killE = xcalloc(N1, 1);
    u64 *T = xcalloc(W, 8); int killT = 0;
    u64 *R3 = xcalloc((size_t)W * N1, 8);      /* R3[w*N1 + d] */
    u64 *P3 = xcalloc(W, 8);
    u64 *R4 = xcalloc(W, 8);
    u64 **rp = xcalloc(W, sizeof(u64 *));
    u64 **r3p = xcalloc(W, sizeof(u64 *));
    for (int w = 0; w < W; w++) r3p[w] = R3 + (size_t)w * N1;
    long wordsu = 0;
    long *count = xcalloc(N1, sizeof(long));
    int *maxd = xcalloc(N1, sizeof(int));
    int *qcut = xcalloc(N1, sizeof(int));
    for (int a = 0; a <= A; a++) { maxd[a] = -1; qcut[a] = (int)((4379L * a) / 10000L); }
    /* hd[a*N1 + d]; the others are kept turned round, h[c*N1 + a] and h[b*N1 + a], because the
     * inner loop runs with b and c fixed (so one short row is written), and hd is fed through
     * small buffers, 64 levels to a buffer, so that the writes stay in the cache. */
    u16 *hd = big(N1 * N1 * 2), *hclo = big(N1 * N1 * 2), *hblo = big(N1 * N1 * 2), *hchi = big(N1 * N1 * 2), *hbhi = big(N1 * N1 * 2);
    int nbuck = (A >> 6) + 1;
    uint32_t *hbuf = big((size_t)nbuck * HCAP * 4);
    int *hfill = xcalloc(nbuck, sizeof(int));
    u16 *col = xcalloc(N1, 2), *col2 = xcalloc(N1, 2);
    FILE *dump = NULL;
    if (dhi >= dlo && dhi > 0) { snprintf(name, sizeof name, "%s.dump", prefix); dump = fopen(name, dbin ? "wb" : "w"); }
    /* every lost position with b = c, as 16-bit (a, b, d): these are the positions that cap c within their slice d */
    snprintf(name, sizeof name, "%s.bceq.u16", prefix);
    FILE *bceq = fopen(name, "wb");
    long nkilled = 0, nbeyond = 0, ntails = 0;

    for (int b = 0; b <= A; b++) {
        int w0 = b >> 6;
        /* a >= b, and a >= 1: the poisoned square is always there (bstart below) */
        if ((b & 63) == 0 && b > 0) {           /* plane w0-1 can no longer be asked */
            for (int g = 0; g < nblk; g++) if (base[w0 - 1][g]) { unbig(base[w0 - 1][g], blkwords[g] * 8); base[w0 - 1][g] = NULL; }
        }
        if (b % BLK == 0) for (int w = w0; w < W; w++) base[w][b / BLK] = big(blkwords[b / BLK] * 8);
        if (b % 250 == 0) stamp("step", b);
        /* E[.][b] starts as T = { f(k,k,k) : k < b } */
        for (int w = w0; w < W; w++) E[(size_t)w * N1 + b] = T[w];
        killE[b] = killT;
        /* row c = b of R2 starts as E[.][d] = {f(k,k,k):k<d} + {f(k,k,d): d<=k<b} */
        for (int w = w0; w < W; w++) memcpy(base[w][b / BLK] + rowoff[b], E + (size_t)w * N1, (size_t)(b + 1) * 8);
        memcpy(kill2 + off(b), killE, (size_t)b + 1);
        for (int w = w0; w < W; w++) P3[w] = 0;
        for (int c = 0; c <= b; c++) {
            /* R3[.][c] for the new d = c starts as P3 = { f(b,k,k) : k < c } */
            for (int w = w0; w < W; w++) { R3[(size_t)w * N1 + c] = P3[w]; R4[w] = 0; rp[w] = base[w][c / BLK] + rowoff[c]; }
            unsigned char *k2 = kill2 + off(c);
            int bstart = b == 0 ? 1 : b;
            int wlast = W - 1;
            for (int d = 0; d <= c; d++) {
                ntails++;
                int v = -1;
                /* Ask the machine early for the words the next searches will read (this changes no
                 * answer): every 8th d, in every plane up to one beyond the deepest plane that the
                 * last 8 searches reached. */
                if ((d & 7) == 0) {
                    int wm = wlast + 1; if (wm >= W) wm = W - 1;
                    for (int w = w0; w <= wm; w++) { __builtin_prefetch(rp[w] + d + PF); __builtin_prefetch(r3p[w] + d + PF); }
                    wlast = w0;
                }
                if (k2[d]) nkilled++;
                else {
                    int w = bstart >> 6;
                    u64 x = rp[w][d] | r3p[w][d] | R4[w] | ((1ULL << (bstart & 63)) - 1); wordsu++;
                    while (x == ~0ULL) { if (++w >= W) break; x = rp[w][d] | r3p[w][d] | R4[w]; wordsu++; }
                    if (w < W) { v = (w << 6) + __builtin_ctzll(~x); if (v > A) v = -1; }
                    if (v < 0) nbeyond++;
                    if (w > wlast) wlast = w < W ? w : W - 1;
                }
                if (v >= 0) {
                    /* (v; b,c,d) is lost */
                    int wv = v >> 6; u64 bit = 1ULL << (v & 63);
                    count[v]++;
                    if (d > maxd[v]) maxd[v] = d;
                    {
                        int k = v >> 6;
                        hbuf[(size_t)k * HCAP + hfill[k]++] = ((uint32_t)v << 16) | (uint32_t)d;
                        if (hfill[k] == HCAP) {
                            const uint32_t *p = hbuf + (size_t)k * HCAP;
                            for (int q = 0; q < HCAP; q++) inc16(hd + (size_t)(p[q] >> 16) * N1 + (p[q] & 65535));
                            hfill[k] = 0;
                        }
                    }
                    if (d <= qcut[v]) { inc16(hclo + (size_t)c * N1 + v); inc16(hblo + (size_t)b * N1 + v); }
                    else { inc16(hchi + (size_t)c * N1 + v); inc16(hbhi + (size_t)b * N1 + v); }
                    if (dump && v >= dlo && v <= dhi) {
                        if (dbin) { u16 rec[4] = {(u16)v, (u16)b, (u16)c, (u16)d}; fwrite(rec, 2, 4, dump); }
                        else fprintf(dump, "%d\t%d\t%d\t%d\n", v, b, c, d);
                    }
                    if (b == c) { u16 rec[3] = {(u16)v, (u16)b, (u16)d}; fwrite(rec, 2, 3, bceq); }
                    if (b == c && c == d) { if (v == b) addbite(v, 1, d + 1); else addbite(v, 2, d + 1); }
                    else if (v == b && c == d) addbite(v, 3, d + 1);
                    else if (v == b && b == c) addbite(v, 4, d + 1);
                    R4[wv] |= bit;
                    R3[(size_t)wv * N1 + d] |= bit;
                    if (d == c) P3[wv] |= bit;
                    rp[wv][d] |= bit;
                    if (v == b) k2[d] = 1;
                    if (c == b) {
                        E[(size_t)wv * N1 + d] |= bit;
                        if (v == b) killE[d] = 1;
                        if (d == b) { T[wv] |= bit; if (v == b) killT = 1; }
                    }
                }
            }
        }
    }
    for (int k = 0; k < nbuck; k++) {
        const uint32_t *p = hbuf + (size_t)k * HCAP;
        for (int q = 0; q < hfill[k]; q++) inc16(hd + (size_t)(p[q] >> 16) * N1 + (p[q] & 65535));
        hfill[k] = 0;
    }
    stamp("done", A);
    if (dump) fclose(dump);
    fclose(bceq);
    qsort(bites, nbites, sizeof(bite_t), cmpbite);
    snprintf(name, sizeof name, "%s.tsv", prefix);
    FILE *out = fopen(name, "w");
    snprintf(name, sizeof name, "%s-cut.tsv", prefix);
    FILE *cut = fopen(name, "w");
    FILE *fh[4];
    { const char *nm[4] = {"hclo", "hblo", "hchi", "hbhi"};
      for (int q = 0; q < 4; q++) { snprintf(name, sizeof name, "%s.%s.u16", prefix, nm[q]); fh[q] = fopen(name, "wb"); }
      /* level 0 does not exist: an empty row keeps the files square */
      memset(col, 0, N1 * 2); for (int q = 0; q < 4; q++) fwrite(col, 2, N1, fh[q]); }
    fprintf(out, "a\tlost\tbites\tmax_d\tmed_d\tmed_c\tmed_b\n");
    fprintf(cut, "a\tlost\tbite_row\tbite_col\tq\tlost_le_q\tmed_d_le_q\tmed_c_le_q\tmed_b_le_q\n");
    long pos = 0, pos2 = 0, total = 0;
    for (int a = 1; a <= A; a++) {
        total += count[a];
        const u16 *d1 = hd + (size_t)a * N1;
        fprintf(out, "%d\t%ld\t", a, count[a]);
        print_bites(out, a, &pos);
        /* the level's own rows of the turned histograms */
        u16 *hh[4] = {hclo, hblo, hchi, hbhi};
        long sums[4] = {0, 0, 0, 0};
        int medlo[2], medall[2];
        long nlo = 0;
        for (int d = 0; d <= qcut[a] && d <= A; d++) nlo += d1[d];
        for (int q = 0; q < 2; q++) {
            for (size_t x = 0; x < N1; x++) { col[x] = hh[q][x * N1 + a]; col2[x] = hh[q + 2][x * N1 + a]; sums[q] += col[x]; sums[q + 2] += col2[x]; }
            fwrite(col, 2, N1, fh[q]); fwrite(col2, 2, N1, fh[q + 2]);
            medlo[q] = lower_median16(col, NULL, A, nlo);
            medall[q] = lower_median16(col, col2, A, count[a]);
        }
        if (sums[0] != nlo || sums[1] != nlo || sums[2] != count[a] - nlo || sums[3] != count[a] - nlo) { fprintf(stderr, "histograms disagree at level %d\n", a); return 4; }
        fprintf(out, "\t%d\t%d\t%d\t%d\n", maxd[a], lower_median16(d1, NULL, A, count[a]), medall[0], medall[1]);
        while (pos2 < nbites && bites[pos2].a < a) pos2++;
        int br = 0, bc = 0;
        if (pos2 < nbites && bites[pos2].a == a) { br = bites[pos2].i; bc = bites[pos2].j; }
        fprintf(cut, "%d\t%ld\t%d\t%d\t%d\t%ld\t%d\t%d\t%d\n", a, count[a], br, bc, qcut[a], nlo,
                lower_median16(d1, NULL, qcut[a], nlo), medlo[0], medlo[1]);
    }
    fclose(out); fclose(cut);
    for (int q = 0; q < 4; q++) fclose(fh[q]);
    snprintf(name, sizeof name, "%s.hd.u16", prefix);
    { FILE *f = fopen(name, "wb"); fwrite(hd, 2, N1 * N1, f); fclose(f); }
    printf("rows 4 A %d tails %ld killed %ld beyond %ld lost(a<=A) %ld peak mapped %.2f GB\n", A, ntails, nkilled, nbeyond, total, peak / 1e9);
    printf("words looked at in the searches: %ld\n", wordsu);
    return 0;
}

static int three(const char *prefix, int dlo, int dhi, int dbin) {
    char name[4096];
    size_t N1 = (size_t)(A + 1);
    size_t BW = (N1 + 63) / 64;                 /* words per bitmap row */
    if (A >= 65535) { fprintf(stderr, "A too large for 16-bit records\n"); return 1; }
    u64 *R2 = big((size_t)W * N1 * 8);          /* R2[w*N1 + c] */
    unsigned char *kill2 = xcalloc(N1, 1);
    u64 *T = xcalloc(W, 8); int killT = 0;
    u64 *R3 = xcalloc(W, 8);
    long *count = xcalloc(N1, sizeof(long));
    int *maxc = xcalloc(N1, sizeof(int));
    u64 *hc = big(N1 * BW * 8), *hb = big(N1 * BW * 8);   /* a bit per (a,c), per (a,b) */
    for (int a = 0; a <= A; a++) maxc[a] = -1;
    FILE *dump = NULL;
    if (dhi >= dlo && dhi > 0) { snprintf(name, sizeof name, "%s.dump", prefix); dump = fopen(name, dbin ? "wb" : "w"); }
    long nkilled = 0, nbeyond = 0, ntails = 0;

    for (int b = 0; b <= A; b++) {
        int w0 = b >> 6;
        u64 lowmask = b == 0 ? 1ULL : (1ULL << (b & 63)) - 1;
        /* R2[.][b] for the new c = b starts as T = { f(k,k) : k < b } */
        for (int w = w0; w < W; w++) { R2[(size_t)w * N1 + b] = T[w]; R3[w] = 0; }
        kill2[b] = killT;
        const u64 *r2 = R2 + (size_t)w0 * N1;
        for (int c = 0; c <= b; c++) {
            ntails++;
            int v = -1;
            if (kill2[c]) nkilled++;
            else {
                int w = w0;
                u64 x = r2[c] | R3[w0] | lowmask;
                while (x == ~0ULL) { if (++w >= W) break; x = R2[(size_t)w * N1 + c] | R3[w]; }
                if (w < W) { v = (w << 6) + __builtin_ctzll(~x); if (v > A) v = -1; }
                if (v < 0) nbeyond++;
            }
            if (v >= 0) {
                int wv = v >> 6; u64 bit = 1ULL << (v & 63);
                count[v]++;
                if (c > maxc[v]) maxc[v] = c;
                u64 *pc = hc + (size_t)v * BW + (c >> 6), *pb = hb + (size_t)v * BW + (b >> 6);
                if ((*pc >> (c & 63)) & 1 || (*pb >> (b & 63)) & 1) { fprintf(stderr, "two lost positions share (a,c) or (a,b)\n"); return 3; }
                *pc |= 1ULL << (c & 63); *pb |= 1ULL << (b & 63);
                if (dump && v >= dlo && v <= dhi) {
                    if (dbin) { u16 rec[3] = {(u16)v, (u16)b, (u16)c}; fwrite(rec, 2, 3, dump); }
                    else fprintf(dump, "%d\t%d\t%d\n", v, b, c);
                }
                if (b == c) { if (v == b) addbite(v, 1, c + 1); else addbite(v, 2, c + 1); }
                else if (v == b) addbite(v, 3, c + 1);
                R3[wv] |= bit;
                R2[(size_t)wv * N1 + c] |= bit;
                if (v == b) kill2[c] = 1;
                if (c == b) { T[wv] |= bit; if (v == b) killT = 1; }
            }
        }
    }
    if (dump) fclose(dump);
    qsort(bites, nbites, sizeof(bite_t), cmpbite);
    snprintf(name, sizeof name, "%s.tsv", prefix);
    FILE *out = fopen(name, "w");
    fprintf(out, "a\tlost\tbites\tmax_c\tmed_c\tmed_b\n");
    long pos = 0, total = 0;
    for (int a = 1; a <= A; a++) {
        total += count[a];
        long r = (count[a] + 1) / 2, cum; int medc = -1, medb = -1;
        cum = 0; for (int v = 0; v <= A && medc < 0; v++) { cum += (hc[(size_t)a * BW + (v >> 6)] >> (v & 63)) & 1; if (cum >= r) medc = v; }
        cum = 0; for (int v = 0; v <= A && medb < 0; v++) { cum += (hb[(size_t)a * BW + (v >> 6)] >> (v & 63)) & 1; if (cum >= r) medb = v; }
        fprintf(out, "%d\t%ld\t", a, count[a]);
        print_bites(out, a, &pos);
        fprintf(out, "\t%d\t%d\t%d\n", maxc[a], medc, medb);
    }
    fclose(out);
    printf("rows 3 A %d tails %ld killed %ld beyond %ld lost(a<=A) %ld peak mapped %.2f GB\n", A, ntails, nkilled, nbeyond, total, peak / 1e9);
    return 0;
}

int main(int argc, char **argv) {
    if (argc < 4) { fprintf(stderr, "usage: chomp2 ROWS A OUTPREFIX [DLO DHI t|b]\n"); return 1; }
    int rows = atoi(argv[1]);
    A = atoi(argv[2]);
    W = (A >> 6) + 1;
    int dlo = 1, dhi = 0, dbin = 0;
    if (argc > 6) { dlo = atoi(argv[4]); dhi = atoi(argv[5]); dbin = argv[6][0] == 'b'; }
    if (rows == 4) return four(argv[3], dlo, dhi, dbin);
    if (rows == 3) return three(argv[3], dlo, dhi, dbin);
    fprintf(stderr, "ROWS must be 3 or 4\n");
    return 1;
}
