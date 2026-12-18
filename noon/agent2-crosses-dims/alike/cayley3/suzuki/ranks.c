/* ranks.c -- for graphs given by lists of neighbours (loops and doubled lines allowed), the ranks modulo a prime p of
     A + I            (rank below n: -1 may be an eigenvalue; rank n: it is not, for certain)
     A^2 + 2A - I     (rank below n: -1 + root 2 and -1 - root 2 may be eigenvalues; rank n: they are not, for certain)
   where A is the matrix of the graph (A[i][j] = the number of lines from i to j).  A rank modulo p is at most the rank over the
   rationals, so "rank n" is a proof and "rank below n" is not (it is tried again with a second prime).
   ranks FILE FIRST LAST P : FILE has one graph a line: n, d, then n*d numbers (the d neighbours of point 0, of point 1, ...).
   It prints for each line from FIRST to LAST-1: the line's number, n, the two ranks.  p must be a prime below 2^31.
   Arithmetic: numbers below p in 32 bits; a multiple of a row is taken off with Shoup's multiplication (one precomputed quotient
   for the fixed factor), all in whole numbers. */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>

static uint32_t P;
static uint32_t powmod(uint32_t a, uint32_t e) { uint64_t r = 1, b = a; while (e) { if (e & 1) r = r * b % P; b = b * b % P; e >>= 1; } return (uint32_t)r; }

static int rank_mod(uint32_t *m, int n) {
    int rank = 0;
    for (int c = 0; c < n && rank < n; c++) {
        int piv = -1;
        for (int r = rank; r < n; r++) if (m[(size_t)r * n + c]) { piv = r; break; }
        if (piv < 0) continue;
        if (piv != rank) { for (int k = c; k < n; k++) { uint32_t t = m[(size_t)piv * n + k]; m[(size_t)piv * n + k] = m[(size_t)rank * n + k]; m[(size_t)rank * n + k] = t; } }
        uint32_t *pr = m + (size_t)rank * n; uint32_t inv = powmod(pr[c], P - 2);
        for (int r = rank + 1; r < n; r++) {
            uint32_t *row = m + (size_t)r * n; if (!row[c]) continue;
            uint32_t f = (uint32_t)((uint64_t)row[c] * inv % P); uint32_t fq = (uint32_t)(((uint64_t)f << 32) / P);
            for (int k = c; k < n; k++) {
                uint32_t x = pr[k]; uint32_t q = (uint32_t)(((uint64_t)fq * x) >> 32); uint32_t t = f * x - q * P; if (t >= P) t -= P;      /* t = f*x mod p */
                uint32_t y = row[k] + P - t; if (y >= P) y -= P; row[k] = y;
            }
        }
        rank++;
    }
    return rank;
}

int main(int argc, char **argv) {
    if (argc != 5) { fprintf(stderr, "ranks FILE FIRST LAST P\n"); return 2; }
    FILE *f = fopen(argv[1], "r"); if (!f) { perror(argv[1]); return 2; }
    long first = atol(argv[2]), last = atol(argv[3]); P = (uint32_t)strtoul(argv[4], NULL, 10);
    if (P < 3 || P >= 2147483648u) { fprintf(stderr, "p must be below 2^31\n"); return 2; }
    for (uint32_t q = 2; (uint64_t)q * q <= P; q++) if (P % q == 0) { fprintf(stderr, "%u is not a prime\n", P); return 2; }
    for (long line = 0; line < last; line++) {
        int n, d; if (fscanf(f, "%d %d", &n, &d) != 2) { fprintf(stderr, "line %ld: no graph\n", line); return 1; }
        int *nb = malloc(sizeof(int) * (size_t)n * d);
        for (long k = 0; k < (long)n * d; k++) if (fscanf(f, "%d", &nb[k]) != 1 || nb[k] < 0 || nb[k] >= n) { fprintf(stderr, "line %ld: a bad neighbour\n", line); return 1; }
        if (line >= first) {
            size_t nn = (size_t)n * n; uint32_t *a = calloc(nn, sizeof(uint32_t)), *b = calloc(nn, sizeof(uint32_t));
            /* the graph must be a graph: i is as often a neighbour of j as j of i */
            for (int i = 0; i < n; i++) for (int k = 0; k < d; k++) a[(size_t)i * n + nb[i * d + k]]++;
            for (int i = 0; i < n; i++) for (int j = 0; j < i; j++) if (a[(size_t)i * n + j] != a[(size_t)j * n + i]) { fprintf(stderr, "line %ld: not symmetric at %d %d\n", line, i, j); return 1; }
            /* b = A^2 + 2A - I, a = A + I */
            for (int i = 0; i < n; i++) for (int k = 0; k < d; k++) { int j = nb[i * d + k]; for (int l = 0; l < d; l++) b[(size_t)i * n + nb[j * d + l]]++; }
            for (size_t k = 0; k < nn; k++) b[k] += 2 * a[k];
            for (int i = 0; i < n; i++) { b[(size_t)i * n + i] = (b[(size_t)i * n + i] + P - 1) % P; a[(size_t)i * n + i] += 1; }
            int r1 = rank_mod(a, n), r2 = rank_mod(b, n);
            printf("%ld %d %d %d\n", line, n, r1, r2); fflush(stdout);
            free(a); free(b);
        }
        free(nb);
    }
    fclose(f); return 0;
}
