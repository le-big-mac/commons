// sieve3d.c : sieve3.c, with the lost positions written out only for the levels LO..HI (usage: sieve3d N LEVELS.tsv DUMP.txt LO HI).
// sieve3.c : THREE-row Chomp, every lost position (a,b,c), a >= b >= c >= 0, whose first row has at most N squares, level by level
// (the same sweep as sieve.c, one row fewer).  The lost c of (a,b), if there is one, is the smallest c from which no bite reaches
// a lost position:
//   row 1 to a' >= b : (a',b,c) lost at a lower level       -> bit K[b][c]
//   row 1 to a' <  b : (a',a',c) lost, c <= a' < b          -> bit G[c] of this level, put in when b passes a'
//   row 2 to b' <  b : (a,b',c) lost, b' >= c               -> bit G[c] (set when found at this level)
//                      (a,b',b') lost, b' < c               -> I < c
//   row 3 to c' <  c : the smallest free c is taken.
// usage: sieve3 N LEVELS.tsv [DUMP.txt]
//   LEVELS.tsv: a, the number of lost positions, t of the lost (a,t,t) and (a,a,t) (or -1), the largest c, the middle c and b
//   (lower median), the sums of c and b, the number with c = 0.
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <time.h>
typedef uint64_t u64;
static inline u64 tri(u64 b) { return b * (b + 1) / 2; }
static int median(const u64 *h, int n, u64 cnt) { u64 r = (cnt + 1) / 2, s = 0; for (int i = 0; i <= n; i++) { s += h[i]; if (s >= r) return i; } return -1; }
int main(int argc, char **argv) {
    if (argc < 3) { fprintf(stderr, "usage: sieve3 N LEVELS.tsv [DUMP.txt]\n"); return 2; }
    int N = atoi(argv[1]); if (N < 1 || N > 60000) return 2;
    FILE *out = fopen(argv[2], "w"); FILE *dump = argc > 5 ? fopen(argv[3], "w") : NULL; if (!out || !dump) return 2; int LO = atoi(argv[4]), HI = atoi(argv[5]);
    u64 *off = malloc((N + 3) * 8); off[0] = 0; for (int b = 0; b <= N + 1; b++) off[b + 1] = off[b] + (b + 64) / 64;
    u64 *K = calloc(off[N + 1], 8), *G = malloc((N / 64 + 2) * 8); int *Z = calloc(N + 2, sizeof(int)), *t3 = malloc((N + 2) * sizeof(int));
    u64 *hc = malloc((N + 2) * 8), *hb = malloc((N + 2) * 8);
    if (!K || !G || !Z || !t3 || !hc || !hb) return 1;
    for (int v = 0; v <= N + 1; v++) t3[v] = -1;
    fprintf(out, "a\tlost\trow2_t\trow3_t\tmax_c\tmed_c\tmed_b\tsum_c\tsum_b\twith_c0\n");
    u64 total = 0; time_t t0 = time(NULL);
    for (int a = 1; a <= N; a++) {
        memset(G, 0, ((a >> 6) + 1) * 8); memset(hc, 0, (a + 1) * 8); memset(hb, 0, (a + 1) * 8);
        int I = 1 << 30, r2 = -1, r3 = -1, maxc = -1; u64 cnt = 0, sc = 0, sb = 0, c0 = 0;
        for (int b = 0; b <= a; b++) {
            if (b >= 1 && t3[b - 1] >= 0) { int c1 = t3[b - 1]; G[c1 >> 6] |= 1ULL << (c1 & 63); }
            int z = Z[b], cmax = b < I ? b : I; if (z > cmax) continue;
            u64 *Kr = K + off[b]; int found = -1;
            for (int w = z >> 6; w <= (cmax >> 6) && found < 0; w++) {
                u64 zeros = ~(Kr[w] | G[w]);
                if (w == (cmax >> 6) && (cmax & 63) != 63) zeros &= (2ULL << (cmax & 63)) - 1;
                if (zeros) found = (w << 6) + __builtin_ctzll(zeros);
            }
            if (found < 0) continue;
            int c = found; u64 bit = 1ULL << (c & 63); Kr[c >> 6] |= bit; G[c >> 6] |= bit;
            if (c == z) { int nz = b + 1; for (int w = c >> 6; w <= (b >> 6); w++) { u64 zz = ~Kr[w]; if (w == (b >> 6) && (b & 63) != 63) zz &= (2ULL << (b & 63)) - 1; if (zz) { nz = (w << 6) + __builtin_ctzll(zz); break; } } Z[b] = nz; }
            if (b == c) { I = b; r2 = b; }
            if (b == a) { t3[a] = c; r3 = c; }
            cnt++; sc += c; sb += b; hc[c]++; hb[b]++; if (c > maxc) maxc = c; if (c == 0) c0++;
            if (a >= LO && a <= HI) fprintf(dump, "%d %d %d\n", a, b, c);
        }
        total += cnt;
        fprintf(out, "%d\t%llu\t%d\t%d\t%d\t%d\t%d\t%llu\t%llu\t%llu\n", a, (unsigned long long)cnt, r2, r3, maxc, median(hc, a, cnt), median(hb, a, cnt), (unsigned long long)sc, (unsigned long long)sb, (unsigned long long)c0);
    }
    fprintf(stderr, "DONE N %d: %llu lost positions of three rows in all, %ld s\n", N, (unsigned long long)total, (long)(time(NULL) - t0));
    fclose(out); if (dump) fclose(dump); return 0;
}
