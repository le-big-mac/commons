/* ringsq.c : the sieve of rings2.py in exact arithmetic modulo a prime Q, fast.     gcc -O2 -DQ=<prime> -o ringsq ringsq.c
   The graphs: C rings of P points; for every ring a a set L_a of jumps inside it and for every two rings a < b a set M_ab of jumps from a to
   b.  The table B (C by C) has B[a][a] = sum over L_a of w^l, B[a][b] = sum over M_ab of w^m, B[b][a] = sum over M_ab of w^(-m), with w a
   number of order P modulo Q (the driver, ringsq.py, works these sums out and gives them to this program; the sets themselves are not
   needed here).  A graph PASSES if det(B - v) = 0 modulo Q for every one of the numbers v given.  A graph that does not pass here does not
   pass in whole numbers either (the true determinant is a whole-number expression in a P-th root of unity and a square root, and Q is
   chosen so that these exist modulo Q: what is 0 there is 0 here).  A graph that passes here is handed back to the driver.
   THE ORDER OF WORK.  The last ring, C-1, is treated apart.  The sets that do not touch it ("outer") are run through first; for each choice
   the table B' of the other rings is fixed, and for every v the determinant D and the adjugate Adj of B' - v are worked out once.  Then
        det(B - v) = (L - v) D - sum over a, b of y_a Adj[a][b] x_b,
   with x_a = B[a][C-1], y_a = B[C-1][a] and L the sum for the last ring's own set.  So for the sets between the last ring and the others
   ("inner") the innermost loop costs four multiplications a graph, and the last ring's own set is not run through at all: where D is not
   0 the equation says what L must be (the same for every v), and that number is looked up among the sums of the allowed sets.
   INPUT (numbers in decimal):  C NV NOUT NIN HASL IPART NPART / the NV numbers v / NOUT outer slots, then NIN inner slots (the innermost
   last), each: a b n, then n lines "sum sum-of-the-inverse-powers" / if HASL: nL and the nL sums for the last ring's own set.
   With NPART > 1 only the choices of the outer sets with running number IPART modulo NPART are done.
   OUTPUT: a line "P i_1 ... i_NS e" for each graph that passes (the numbers of its sets in their slots; e the number of the last ring's
   own set, -1 if it has none), and at the end "DONE leaves graphs passes singular first".                                          */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef unsigned long long u64;
#ifndef Q
#error "compile with -DQ=prime (below 2^31)"
#endif
#define MAXC 8
#define MAXV 6
#define MAXS 40
static int C, NV, NOUT, NIN, HASL, IPART, NPART, n;
static u64 V[MAXV];
static int sa[MAXS], sb[MAXS], sn[MAXS];
static u64 *sval[MAXS], *scval[MAXS], *sxy[MAXS];
static int nL; static u64 *Lval;
static u64 Bp[MAXC][MAXC];
static u64 R[MAXV][MAXC][MAXC];
static int sing[MAXV], ord[MAXV], nns;
static int idx[MAXS];
static u64 xs[MAXC], ys[MAXC]; static int fr[MAXC];
static u64 leafno = 0, leaves = 0, graphs = 0, npass = 0, singleaves = 0, first0 = 0;
static u64 maxprint = 200000;

static inline u64 mm(u64 a, u64 b) { return a * b % Q; }
static u64 pw(u64 a, u64 e) { u64 r = 1; a %= Q; while (e) { if (e & 1) r = mm(r, a); a = mm(a, a); e >>= 1; } return r; }
static u64 inv(u64 a) { return pw(a, Q - 2); }

/* the determinant of an m by m table (the table is used up) */
static u64 det(int m, u64 A[MAXC][MAXC]) {
  u64 d = 1;
  for (int c = 0; c < m; c++) {
    int p = -1;
    for (int r = c; r < m; r++) if (A[r][c]) { p = r; break; }
    if (p < 0) return 0;
    if (p != c) { for (int k = 0; k < m; k++) { u64 t = A[c][k]; A[c][k] = A[p][k]; A[p][k] = t; } d = (Q - d) % Q; }
    d = mm(d, A[c][c]); u64 iv = inv(A[c][c]);
    for (int r = c + 1; r < m; r++) if (A[r][c]) { u64 f = mm(A[r][c], iv); for (int k = c; k < m; k++) A[r][k] = (A[r][k] + Q - mm(f, A[c][k])) % Q; }
  }
  return d;
}
/* determinant and adjugate of the m by m table A (A is kept): Adj[a][b] = (-1)^(a+b) det(A without row b and column a) */
static u64 adjdet(int m, u64 A[MAXC][MAXC], u64 Adj[MAXC][MAXC]) {
  u64 W[MAXC][2 * MAXC]; u64 d = 1; int ok = 1;
  for (int r = 0; r < m; r++) for (int k = 0; k < m; k++) { W[r][k] = A[r][k]; W[r][m + k] = (r == k); }
  for (int c = 0; c < m; c++) {
    int p = -1;
    for (int r = c; r < m; r++) if (W[r][c]) { p = r; break; }
    if (p < 0) { ok = 0; break; }
    if (p != c) { for (int k = 0; k < 2 * m; k++) { u64 t = W[c][k]; W[c][k] = W[p][k]; W[p][k] = t; } d = (Q - d) % Q; }
    d = mm(d, W[c][c]); u64 iv = inv(W[c][c]);
    for (int k = 0; k < 2 * m; k++) W[c][k] = mm(W[c][k], iv);
    for (int r = 0; r < m; r++) if (r != c && W[r][c]) { u64 f = W[r][c]; for (int k = 0; k < 2 * m; k++) W[r][k] = (W[r][k] + Q - mm(f, W[c][k])) % Q; }
  }
  if (ok) { for (int a = 0; a < m; a++) for (int b = 0; b < m; b++) Adj[a][b] = mm(d, W[a][m + b]); return d; }
  for (int a = 0; a < m; a++) for (int b = 0; b < m; b++) {
    u64 Mn[MAXC][MAXC]; int rr = 0;
    for (int r = 0; r < m; r++) { if (r == b) continue; int kk = 0; for (int k = 0; k < m; k++) { if (k == a) continue; Mn[rr][kk++] = A[r][k]; } rr++; }
    u64 c = det(m - 1, Mn); Adj[a][b] = ((a + b) & 1) ? (Q - c) % Q : c;
  }
  return 0;
}
static void pass(int e) {
  npass++;
  if (npass <= maxprint) { printf("P"); for (int k = 0; k < NOUT + NIN; k++) printf(" %d", idx[k]); printf(" %d\n", e); }
}
static void innermost(void) {
  int f = NIN - 1, s = NOUT + NIN - 1, r = sa[s], N = sn[s];
  u64 c0[MAXV], al[MAXV], be[MAXV], rho[MAXV], need[MAXV];
  for (int t = 0; t < NV; t++) {
    int i = ord[t]; u64 c = 0, a_ = 0, b_ = 0;
    for (int p = 0; p < f; p++) {
      u64 acc = 0;
      for (int q2 = 0; q2 < f; q2++) acc = (acc + mm(R[i][fr[p]][fr[q2]], xs[q2])) % Q;
      c = (c + mm(ys[p], acc)) % Q; a_ = (a_ + mm(R[i][r][fr[p]], xs[p])) % Q; b_ = (b_ + mm(ys[p], R[i][fr[p]][r])) % Q;
    }
    c0[t] = c; al[t] = a_; be[t] = b_; rho[t] = R[i][r][r]; need[t] = sing[i] ? 0 : (Q - V[i]) % Q;
  }
  const u64 *xv = sval[s], *yv = scval[s], *zv = sxy[s];
  if (!HASL) {                      /* no set inside the last ring: L = 0, so y Adj x / D must be -v (or, where D = 0, y Adj x must be 0) */
    graphs += (u64)N;
    for (int j = 0; j < N; j++) {
      u64 q = (c0[0] + yv[j] * al[0] + be[0] * xv[j] + rho[0] * zv[j]) % Q;
      if (q != need[0]) continue;
      first0++;
      int ok = 1;
      for (int t = 1; t < NV; t++) { u64 q2 = (c0[t] + yv[j] * al[t] + be[t] * xv[j] + rho[t] * zv[j]) % Q; if (q2 != need[t]) { ok = 0; break; } }
      if (ok) { idx[s] = j; pass(-1); }
    }
  } else {                          /* where D is not 0: L = v + y Adj x / D, the same for every such v; where D = 0: y Adj x = 0 */
    graphs += (u64)N * (u64)nL;
    for (int j = 0; j < N; j++) {
      u64 tv = 0; int have = 0, ok = 1;
      for (int t = 0; t < NV; t++) {
        u64 q = (c0[t] + yv[j] * al[t] + be[t] * xv[j] + rho[t] * zv[j]) % Q;
        if (t < nns) { u64 w = (q + V[ord[t]]) % Q; if (!have) { tv = w; have = 1; } else if (w != tv) { ok = 0; break; } }
        else if (q) { ok = 0; break; }
      }
      if (!ok) continue;
      first0++; idx[s] = j;
      for (int e = 0; e < nL; e++) if (!have || Lval[e] == tv) pass(e);
    }
  }
}
static void inner(int k) {
  if (k == NIN - 1) { innermost(); return; }
  int s = NOUT + k;
  for (int j = 0; j < sn[s]; j++) { idx[s] = j; xs[k] = sval[s][j]; ys[k] = scval[s][j]; inner(k + 1); }
}
static void leaf(void) {
  leafno++;
  if ((leafno - 1) % (u64)NPART != (u64)IPART) return;
  leaves++;
  int any = 0;
  for (int i = 0; i < NV; i++) {
    u64 M[MAXC][MAXC];
    for (int a = 0; a < n; a++) for (int b = 0; b < n; b++) M[a][b] = Bp[a][b];
    for (int a = 0; a < n; a++) M[a][a] = (M[a][a] + Q - V[i]) % Q;
    u64 d = adjdet(n, M, R[i]);
    if (d) { u64 iv = inv(d); for (int a = 0; a < n; a++) for (int b = 0; b < n; b++) R[i][a][b] = mm(R[i][a][b], iv); sing[i] = 0; }
    else { sing[i] = 1; any = 1; }
  }
  if (any) singleaves++;
  int no = 0;
  for (int i = 0; i < NV; i++) if (!sing[i]) ord[no++] = i;
  nns = no;
  for (int i = 0; i < NV; i++) if (sing[i]) ord[no++] = i;
  inner(0);
}
static void outer(int k) {
  if (k == NOUT) { leaf(); return; }
  int a = sa[k], b = sb[k];
  for (int j = 0; j < sn[k]; j++) { idx[k] = j; Bp[a][b] = sval[k][j]; if (a != b) Bp[b][a] = scval[k][j]; outer(k + 1); }
}
int main(void) {
  if ((u64)Q >= (1ULL << 31)) { fprintf(stderr, "Q too large\n"); return 2; }
  if (scanf("%d %d %d %d %d %d %d", &C, &NV, &NOUT, &NIN, &HASL, &IPART, &NPART) != 7) return 2;
  if (C < 2 || C > MAXC || NV < 1 || NV > MAXV || NOUT < 0 || NIN < 1 || NOUT + NIN > MAXS || NPART < 1 || IPART < 0 || IPART >= NPART) { fprintf(stderr, "bad head\n"); return 2; }
  n = C - 1;
  for (int i = 0; i < NV; i++) { if (scanf("%llu", &V[i]) != 1) return 2; V[i] %= Q; }
  for (int k = 0; k < NOUT + NIN; k++) {
    if (scanf("%d %d %d", &sa[k], &sb[k], &sn[k]) != 3) return 2;
    if (k < NOUT) { if (sa[k] < 0 || sb[k] < sa[k] || sb[k] >= n) { fprintf(stderr, "bad outer slot\n"); return 2; } }
    else { if (sa[k] < 0 || sa[k] >= n || sb[k] != n) { fprintf(stderr, "bad inner slot\n"); return 2; } if (k < NOUT + NIN - 1) fr[k - NOUT] = sa[k]; }
    if (sn[k] < 1) { fprintf(stderr, "empty slot\n"); return 2; }
    sval[k] = malloc(sizeof(u64) * sn[k]); scval[k] = malloc(sizeof(u64) * sn[k]); sxy[k] = malloc(sizeof(u64) * sn[k]);
    for (int j = 0; j < sn[k]; j++) { if (scanf("%llu %llu", &sval[k][j], &scval[k][j]) != 2) return 2; sval[k][j] %= Q; scval[k][j] %= Q; sxy[k][j] = mm(sval[k][j], scval[k][j]); }
  }
  for (int k = 0; k < NOUT + NIN; k++) for (int j = 0; j < k; j++) if (sa[j] == sa[k] && sb[j] == sb[k]) { fprintf(stderr, "a slot twice\n"); return 2; }
  if (HASL) { if (scanf("%d", &nL) != 1 || nL < 1) return 2; Lval = malloc(sizeof(u64) * nL); for (int e = 0; e < nL; e++) { if (scanf("%llu", &Lval[e]) != 1) return 2; Lval[e] %= Q; } }
  memset(Bp, 0, sizeof(Bp));
  outer(0);
  printf("DONE %llu %llu %llu %llu %llu\n", leaves, graphs, npass, singleaves, first0);
  return 0;
}
