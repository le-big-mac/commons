/* chomp3.c: four-row Chomp, the same method as chomp.c and chomp2.c (read the long comment
 * in chomp.c), laid out once more for speed:
 *   - the bit sets R2[c][d] live in THICK planes: plane t holds, for every pair (c,d), the four
 *     64-bit words with the values a = 256t .. 256t+255, side by side (32 bytes per pair), so that
 *     a search reads them four words at a time (AVX2) from one cache line;
 *   - at step b only planes t >= b/256 can still be asked; older planes are given back;
 *   - R3 (per d) and E (per d) are laid out the same way; R4, P3, T are plain bit sets.
 * Outputs as chomp2.c:
 *   OUTPREFIX.tsv, OUTPREFIX-cut.tsv, OUTPREFIX.{hd,hclo,hblo,hchi,hbhi}.u16,
 *   OUTPREFIX.bceq.u16 (16-bit a,b,d of every lost position with b = c),
 *   OUTPREFIX.dump (lost positions with DLO <= a <= DHI; text or 16-bit binary)
 *
 * usage: chomp3 A OUTPREFIX [DLO DHI t|b]
 */
#define _GNU_SOURCE
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <time.h>
#include <sys/mman.h>
#include <immintrin.h>

typedef uint64_t u64;
typedef uint16_t u16;

#define BLK 256
#define HCAP 4096
#define PFD 16

static int A, W, NT, WW;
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

int main(int argc, char **argv) {
    if (argc < 3) { fprintf(stderr, "usage: chomp3 A OUTPREFIX [DLO DHI t|b]\n"); return 1; }
    A = atoi(argv[1]);
    const char *prefix = argv[2];
    int dlo = 1, dhi = 0, dbin = 0;
    if (argc > 5) { dlo = atoi(argv[3]); dhi = atoi(argv[4]); dbin = argv[5][0] == 'b'; }
    W = (A >> 6) + 1; NT = (W + 3) / 4; WW = NT * 4;
    char name[4096];
    int nblk = A / BLK + 1;
    size_t N1 = (size_t)(A + 1);
    if (A >= 65535) { fprintf(stderr, "A too large for 16-bit records\n"); return 1; }
    u64 ***base = xcalloc(NT, sizeof(u64 **));
    for (int t = 0; t < NT; t++) base[t] = xcalloc(nblk, sizeof(u64 *));
    size_t *blkpairs = xcalloc(nblk, sizeof(size_t));
    for (int g = 0; g < nblk; g++) {
        size_t lo = (size_t)g * BLK, hi = lo + BLK; if (hi > N1) hi = N1;
        blkpairs[g] = off(hi) - off(lo);
    }
    size_t *rowoff = xcalloc(N1, sizeof(size_t));
    for (size_t c = 0; c < N1; c++) rowoff[c] = off(c) - off((c / BLK) * BLK);
    unsigned char *kill2 = big(off(N1));
    u64 *E = big((size_t)NT * N1 * 32);        /* E[(t*N1 + d)*4 + i] */
    unsigned char *killE = xcalloc(N1, 1);
    u64 *T = xcalloc(WW, 8); int killT = 0;
    u64 *R3 = big((size_t)NT * N1 * 32);       /* R3[(t*N1 + d)*4 + i] */
    u64 *P3 = xcalloc(WW, 8);
    u64 *R4 = xcalloc(WW + 4, 8);
    u64 **rp = xcalloc(NT, sizeof(u64 *));
    u64 **r3t = xcalloc(NT, sizeof(u64 *));
    for (int t = 0; t < NT; t++) r3t[t] = R3 + (size_t)t * N1 * 4;
    long wordsu = 0;
    long *count = xcalloc(N1, sizeof(long));
    int *maxd = xcalloc(N1, sizeof(int));
    int *qcut = xcalloc(N1, sizeof(int));
    for (int a = 0; a <= A; a++) { maxd[a] = -1; qcut[a] = (int)((4379L * a) / 10000L); }
    /* hd[a*N1 + d]; the others turned round, h[c*N1 + a] and h[b*N1 + a] (see chomp2.c) */
    u16 *hd = big(N1 * N1 * 2), *hclo = big(N1 * N1 * 2), *hblo = big(N1 * N1 * 2), *hchi = big(N1 * N1 * 2), *hbhi = big(N1 * N1 * 2);
    int nbuck = (A >> 6) + 1;
    uint32_t *hbuf = big((size_t)nbuck * HCAP * 4);
    int *hfill = xcalloc(nbuck, sizeof(int));
    u16 *col = xcalloc(N1, 2), *col2 = xcalloc(N1, 2);
    FILE *dump = NULL;
    if (dhi >= dlo && dhi > 0) { snprintf(name, sizeof name, "%s.dump", prefix); dump = fopen(name, dbin ? "wb" : "w"); }
    snprintf(name, sizeof name, "%s.bceq.u16", prefix);
    FILE *bceq = fopen(name, "wb");
    long nkilled = 0, nbeyond = 0, ntails = 0;
    const __m256i ones = _mm256_set1_epi64x(-1);

    for (int b = 0; b <= A; b++) {
        int t0 = b >> 8;
        int bstart = b == 0 ? 1 : b;            /* a >= b, and a >= 1: the poisoned square is always there */
        if ((b & 255) == 0 && b > 0) {          /* thick plane t0-1 can no longer be asked */
            for (int g = 0; g < nblk; g++) if (base[t0 - 1][g]) { unbig(base[t0 - 1][g], blkpairs[g] * 32); base[t0 - 1][g] = NULL; }
        }
        if (b % BLK == 0) for (int t = t0; t < NT; t++) base[t][b / BLK] = big(blkpairs[b / BLK] * 32);
        if (b % 250 == 0) stamp("step", b);
        /* the mask that hides the values below bstart inside thick plane t0 */
        u64 lm[4];
        { int wi = (bstart >> 6) & 3;
          for (int i = 0; i < 4; i++) lm[i] = i < wi ? ~0ULL : (i == wi ? (1ULL << (bstart & 63)) - 1 : 0ULL); }
        const __m256i lowmask = _mm256_loadu_si256((const __m256i *)lm);
        /* E[.][b] starts as T = { f(k,k,k) : k < b } */
        for (int t = t0; t < NT; t++) memcpy(E + ((size_t)t * N1 + b) * 4, T + 4 * t, 32);
        killE[b] = killT;
        /* row c = b of R2 starts as E[.][d] = {f(k,k,k):k<d} + {f(k,k,d): d<=k<b} */
        for (int t = t0; t < NT; t++) memcpy(base[t][b / BLK] + rowoff[b] * 4, E + (size_t)t * N1 * 4, (size_t)(b + 1) * 32);
        memcpy(kill2 + off(b), killE, (size_t)b + 1);
        for (int w = 4 * t0; w < WW; w++) P3[w] = 0;
        for (int c = 0; c <= b; c++) {
            /* R3[.][c] for the new d = c starts as P3 = { f(b,k,k) : k < c } */
            for (int t = t0; t < NT; t++) { memcpy(R3 + ((size_t)t * N1 + c) * 4, P3 + 4 * t, 32); rp[t] = base[t][c / BLK] + rowoff[c] * 4; }
            for (int w = 4 * t0; w < WW; w++) R4[w] = 0;
            unsigned char *k2 = kill2 + off(c);
            int tlast = NT - 1;
            for (int d = 0; d <= c; d++) {
                ntails++;
                int v = -1;
                /* ask early for the lines the next searches will read (changes no answer) */
                if ((d & 1) == 0) {
                    int tm = tlast + 1; if (tm >= NT) tm = NT - 1;
                    for (int t = t0; t <= tm; t++) { __builtin_prefetch(rp[t] + 4 * (size_t)(d + PFD)); __builtin_prefetch(r3t[t] + 4 * (size_t)(d + PFD)); }
                    tlast = t0;
                }
                if (k2[d]) nkilled++;
                else {
                    int t = t0;
                    __m256i x = _mm256_or_si256(_mm256_or_si256(_mm256_loadu_si256((const __m256i *)(rp[t] + 4 * (size_t)d)),
                                                               _mm256_loadu_si256((const __m256i *)(r3t[t] + 4 * (size_t)d))),
                                                _mm256_or_si256(_mm256_loadu_si256((const __m256i *)(R4 + 4 * t)), lowmask));
                    int m = _mm256_movemask_pd(_mm256_castsi256_pd(_mm256_cmpeq_epi64(x, ones)));
                    wordsu += 4;
                    while (m == 15) {
                        if (++t >= NT) break;
                        x = _mm256_or_si256(_mm256_or_si256(_mm256_loadu_si256((const __m256i *)(rp[t] + 4 * (size_t)d)),
                                                            _mm256_loadu_si256((const __m256i *)(r3t[t] + 4 * (size_t)d))),
                                            _mm256_loadu_si256((const __m256i *)(R4 + 4 * t)));
                        m = _mm256_movemask_pd(_mm256_castsi256_pd(_mm256_cmpeq_epi64(x, ones)));
                        wordsu += 4;
                    }
                    if (t < NT) {
                        u64 xs[4];
                        _mm256_storeu_si256((__m256i *)xs, x);
                        int i = __builtin_ctz(~m & 15);
                        v = ((4 * t + i) << 6) + __builtin_ctzll(~xs[i]);
                        if (v > A) v = -1;
                        if (t > tlast) tlast = t;
                    } else tlast = NT - 1;
                    if (v < 0) nbeyond++;
                }
                if (v >= 0) {
                    /* (v; b,c,d) is lost */
                    int wv = v >> 6, tv = wv >> 2, iw = wv & 3; u64 bit = 1ULL << (v & 63);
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
                    R3[((size_t)tv * N1 + d) * 4 + iw] |= bit;
                    if (d == c) P3[wv] |= bit;
                    rp[tv][4 * (size_t)d + iw] |= bit;
                    if (v == b) k2[d] = 1;
                    if (c == b) {
                        E[((size_t)tv * N1 + d) * 4 + iw] |= bit;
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
