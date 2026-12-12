// sieve2p.c : sieve2.c with one more table (PAIRS.txt), in a pass of its own: for the levels of two windows (LO1..HI1, LO2..HI2) the
// pairs (c,d) of third and fourth row that occur among the level's lost positions are kept, and each level is held against the
// next: how many pairs with a third row under 0.30, 0.35, 0.40, 0.45 of the width each has, and how many are held by one and
// not by the other.  (A look after the checker's second report, which found neighbouring widths to hold exactly the same pairs
// where the third row is short.)  The table of levels is not touched.
// usage: sieve2p N LEVELS.tsv PAIRS.txt LO1 HI1 LO2 HI2
// sieve2.c : the same count as sieve.c (sealed on 12 December 2026), faster: the two tests that sieve.c makes one d at a time
// (T3[d] < c, H[d] < c) are kept as bits (M1) and laid into the level's row GQ[c] when b first reaches c.  Its table of levels
// must be the sealed program's, byte for byte.
// sieve.c : four-row Chomp, every lost position (P-position) whose first row has at most N squares, level by level.
//
// A position is (a,b,c,d), a >= b >= c >= d >= 0, the lengths of the four rows; the poisoned square is the first of row 1.
// A bite in row i at column j cuts rows i..4 to at most j-1.  (1,0,0,0) is lost for the player to move.
// For given (a,b,c) at most one d is lost (from a larger d one could move to the smaller), and for given (b,c,d) exactly
// one a.  The sweep goes up in a ("levels"); within a level up in b, then c; the lost d of (a,b,c), if there is one, is the
// smallest d from which no bite reaches a lost position:
//   row 1 to a' >= b : (a',b,c,d) lost at a lower level          -> bit K[b][c][d] (kept through all levels)
//   row 1 to a' <  b : (a',a',c,d) lost, c <= a' < b             -> bit GQ[c][d] of this level, put in when b passes a'
//                      (a',a',a',d) lost, d <= a' < c            -> T3[d] < c
//   row 2 to b' <  b : (a,b',c,d) lost, b' >= c                  -> bit GQ[c][d] (set when found at this level)
//                      (a,b',b',d) lost, d <= b' < c             -> H[d] < c
//                      (a,b',b',b') lost, b' < d                 -> I < d
//   row 3 to c' <  c : (a,b,c',d) lost, c' >= d                  -> bit E[d] (of this a and b)
//                      (a,b,c',c') lost, c' < d                  -> F < d
//   row 4 to d' <  d : the smallest free d is taken, so none.
// usage: sieve N LEVELS.tsv [DUMP.txt]
//   LEVELS.tsv: one line a level: a, the number of lost positions, t of the lost (a,t,t,t), (a,a,t,t), (a,a,a,t) (or -1),
//   the largest d, the middle d, c, b (the lower median), the sums of d, c, b, and the number with d = 0.
//   DUMP.txt (small N only): every lost position "a b c d", in the order found.
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <time.h>
typedef uint64_t u64;
#define INF 65535
static int N;
static u64 *K, *offb, *GQ, *E;
static uint32_t *offc;
static uint16_t *Z; static int *t4, *hl; static u64 *M1;
static uint32_t *L2c; static u64 *L2start; static u64 L2n = 0, L2cap = 0;   // pairs (c,d) of lost (v,v,c,d), by v
static u64 *hd, *hc, *hb;
static inline u64 tri(u64 b) { return b * (b + 1) / 2; }
static int median(const u64 *h, int n, u64 cnt) { u64 r = (cnt + 1) / 2, s = 0; for (int i = 0; i <= n; i++) { s += h[i]; if (s >= r) return i; } return -1; }
int main(int argc, char **argv) {
    if (argc < 3) { fprintf(stderr, "usage: sieve N LEVELS.tsv [DUMP.txt]\n"); return 2; }
    N = atoi(argv[1]); if (N < 1 || N > 60000) { fprintf(stderr, "N out of range\n"); return 2; }
    if (argc < 8) { fprintf(stderr, "usage: sieve2p N LEVELS.tsv PAIRS.txt LO1 HI1 LO2 HI2\n"); return 2; }
    FILE *out = fopen(argv[2], "w"); FILE *dump = NULL; FILE *pf = fopen(argv[3], "w"); if (!out || !pf) return 2;
    int W[4] = { atoi(argv[4]), atoi(argv[5]), atoi(argv[6]), atoi(argv[7]) }; u64 PW = ((u64)(N + 1) * (N + 1) + 63) / 64; int nkeep = (W[1] - W[0] + 1) + (W[3] - W[2] + 1);
    u64 *PB = calloc((u64)nkeep * PW, 8); int *plev = malloc(nkeep * sizeof(int)); int *prow = malloc(nkeep * sizeof(int)); int nk = 0; if (!PB) return 1;
    offc = malloc((N + 3) * sizeof *offc); offc[0] = 0; for (int c = 0; c <= N + 1; c++) offc[c + 1] = offc[c] + (c + 64) / 64;
    offb = malloc((N + 3) * sizeof *offb); offb[0] = 0; for (int b = 0; b <= N; b++) offb[b + 1] = offb[b] + offc[b + 1];
    K = calloc(offb[N + 1], 8); Z = calloc(tri(N + 1) + 1, 2); GQ = malloc((u64)offc[N + 1] * 8); E = malloc((N / 64 + 2) * 8);
    t4 = malloc((N + 2) * sizeof *t4); hl = malloc((N + 2) * sizeof *hl); M1 = malloc((N / 64 + 2) * 8); L2start = calloc(N + 3, 8);
    hd = malloc((N + 2) * 8); hc = malloc((N + 2) * 8); hb = malloc((N + 2) * 8);
    if (!K || !Z || !GQ || !E || !t4 || !hl || !M1 || !hd) { fprintf(stderr, "no memory (%.2f GB asked for the kept bits)\n", offb[N + 1] * 8 / 1e9); return 1; }
    for (int v = 0; v <= N + 1; v++) t4[v] = -1;
    fprintf(stderr, "N %d: %.3f GB of kept bits\n", N, offb[N + 1] * 8 / 1e9);
    fprintf(out, "a\tlost\trow2_t\trow3_t\trow4_t\tmax_d\tmed_d\tmed_c\tmed_b\tsum_d\tsum_c\tsum_b\twith_d0\n");
    u64 total = 0; time_t t0 = time(NULL);
    for (int a = 1; a <= N; a++) {
        memset(GQ, 0, (u64)offc[a + 1] * 8); for (int v = 0; v <= a; v++) hl[v] = -1; memset(M1, 0, ((a >> 6) + 1) * 8);
        memset(hd, 0, (a + 1) * 8); memset(hc, 0, (a + 1) * 8); memset(hb, 0, (a + 1) * 8);
        int I = INF, r2 = -1, r3 = -1, r4 = -1, maxd = -1; u64 cnt = 0, sd = 0, sc = 0, sb = 0, d0 = 0;
        L2start[a] = L2n;
        for (int b = 0; b <= a; b++) {
            if (b >= 1) for (u64 k = L2start[b - 1]; k < L2start[b]; k++) { uint32_t cd = L2c[k]; int c = cd >> 16, d = cd & 65535; GQ[offc[c] + (d >> 6)] |= 1ULL << (d & 63); }
            if (b >= 1) {          // d with (v,v,v,d) lost at the level v = b-1, and d with (a,b-1,b-1,d) lost at this level: closed for every c >= b
                int d1 = t4[b - 1], d2 = hl[b - 1]; if (d1 >= 0) M1[d1 >> 6] |= 1ULL << (d1 & 63); if (d2 >= 0) M1[d2 >> 6] |= 1ULL << (d2 & 63);
                u64 *Gb = GQ + offc[b]; for (int w = 0; w <= (b >> 6); w++) Gb[w] |= M1[w];
            }
            memset(E, 0, ((b >> 6) + 1) * 8); int F = INF;
            u64 *Kb = K + offb[b]; uint16_t *Zb = Z + tri(b);
            for (int c = 0; c <= b; c++) {
                int z = Zb[c]; int dmax = c; if (I < dmax) dmax = I; if (F < dmax) dmax = F;
                if (z > dmax) continue;
                u64 *Kr = Kb + offc[c], *Gr = GQ + offc[c]; int found = -1;
                for (int w = z >> 6; w <= (dmax >> 6) && found < 0; w++) {
                    u64 zeros = ~(Kr[w] | Gr[w] | E[w]);
                    if (w == (dmax >> 6) && (dmax & 63) != 63) zeros &= (2ULL << (dmax & 63)) - 1;
                    if (zeros) found = (w << 6) + __builtin_ctzll(zeros);
                }
                if (found < 0) continue;
                int d = found; u64 bit = 1ULL << (d & 63);
                Kr[d >> 6] |= bit; Gr[d >> 6] |= bit; E[d >> 6] |= bit;
                if (d == z) { int nz = c + 1; for (int w = d >> 6; w <= (c >> 6); w++) { u64 zz = ~Kr[w]; if (w == (c >> 6) && (c & 63) != 63) zz &= (2ULL << (c & 63)) - 1; if (zz) { nz = (w << 6) + __builtin_ctzll(zz); break; } } Zb[c] = nz; }
                if (b == c) hl[b] = d;
                if (c == d) F = c;
                if (b == c && c == d) { I = b; r2 = b; }
                if (b == a) {
                    if (L2n == L2cap) { L2cap = L2cap ? 2 * L2cap : 1 << 20; L2c = realloc(L2c, L2cap * 4); if (!L2c) return 1; }
                    L2c[L2n++] = ((uint32_t)c << 16) | (uint32_t)d;
                    if (c == d && c < a) r3 = c;
                    if (c == a) { t4[a] = d; r4 = d; }
                }
                cnt++; sd += d; sc += c; sb += b; hd[d]++; hc[c]++; hb[b]++; if (d > maxd) maxd = d; if (d == 0) d0++;
                if ((a >= W[0] && a <= W[1]) || (a >= W[2] && a <= W[3])) { u64 ix = (u64)c * (N + 1) + d; PB[(u64)nk * PW + (ix >> 6)] |= 1ULL << (ix & 63); }
                if (dump) fprintf(dump, "%d %d %d %d\n", a, b, c, d);
            }
        }
        L2start[a + 1] = L2n; total += cnt;
        fprintf(out, "%d\t%llu\t%d\t%d\t%d\t%d\t%d\t%d\t%d\t%llu\t%llu\t%llu\t%llu\n", a, (unsigned long long)cnt, r2, r3, r4, maxd, median(hd, a, cnt), median(hc, a, cnt), median(hb, a, cnt), (unsigned long long)sd, (unsigned long long)sc, (unsigned long long)sb, (unsigned long long)d0);
        if ((a >= W[0] && a <= W[1]) || (a >= W[2] && a <= W[3])) { plev[nk] = a; prow[nk] = r2 >= 0 ? 2 : (r3 >= 0 ? 3 : 4); nk++; }
        if (a % 100 == 0) { fflush(out); fprintf(stderr, "level %d: %llu lost positions so far, %ld s\n", a, (unsigned long long)total, (long)(time(NULL) - t0)); }
    }
    fprintf(stderr, "DONE N %d: %llu lost positions in all, %ld s\n", N, (unsigned long long)total, (long)(time(NULL) - t0));
    for (int k = 0; k + 1 < nk; k++) {
        if (plev[k + 1] != plev[k] + 1) continue;
        int a = plev[k]; fprintf(pf, "levels %d (bite in row %d) and %d (row %d):", a, prow[k], a + 1, prow[k + 1]);
        for (int th = 30; th <= 45; th += 5) { u64 na = 0, nb = 0, diff = 0; int cmax = (int)((long long)th * a / 100);
            for (int c = 0; c < cmax; c++) for (int d = 0; d <= c; d++) { u64 ix = (u64)c * (N + 1) + d; int x = (PB[(u64)k * PW + (ix >> 6)] >> (ix & 63)) & 1, y = (PB[(u64)(k + 1) * PW + (ix >> 6)] >> (ix & 63)) & 1; na += x; nb += y; diff += x != y; }
            fprintf(pf, " third row under 0.%d of the width: %llu and %llu pairs, %llu held by one and not the other;", th, (unsigned long long)na, (unsigned long long)nb, (unsigned long long)diff); }
        fprintf(pf, "\n"); }
    fclose(pf); fclose(out); if (dump) fclose(dump); return 0;
}
