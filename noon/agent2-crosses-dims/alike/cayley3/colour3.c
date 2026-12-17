/* cubic/colour3.c : colour.c with a stronger cut at every node, for the few graphs on which colour.c's tree is too large.  The same
   colouring with four colours (B, O, A, C: see colour.c's head), the same 13 patterns, point 0 coloured B, the same answer (NONE only
   when the whole tree is searched).  The one addition: at every node, after the striking of colours that stand in no open pattern,
   EVERY colour still open at every point is TRIED BY ITSELF (the point is given that colour and the striking is run); if that ends
   with a point that has no colour left, the colour is struck at that point for good in this node, and the trying goes round again
   until a whole round strikes nothing.  A colour struck in this way stands in no colouring below this node (giving it led to a
   contradiction), so nothing is lost; the node costs much more and the tree becomes small.
   Input and output as colour.c: for each graph a line "n" and a line of 3n numbers; an argument: the limit of nodes.
   Output a line a graph: "FOUND nodes colours..." (0 B, 1 O, 2 A, 3 C), "NONE nodes" or "LIMIT nodes". */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define MAXN 5000
static int n, nb[MAXN][3];
static unsigned char dom[MAXN], save[MAXN];
static unsigned char *stack;
static int queue[MAXN], inq[MAXN], qh, qt, qn;
static long nodes, limit;
static const unsigned char PAT[13][4] = {
  {1, 2, 2, 2},
  {4, 8, 2, 2}, {4, 2, 8, 2}, {4, 2, 2, 8},
  {8, 4, 2, 2}, {8, 2, 4, 2}, {8, 2, 2, 4},
  {2, 4, 1, 8}, {2, 4, 8, 1}, {2, 1, 4, 8}, {2, 1, 8, 4}, {2, 8, 4, 1}, {2, 8, 1, 4} };
static void push(int v) { if (!inq[v]) { inq[v] = 1; queue[qt] = v; qt = (qt + 1) % MAXN; qn++; } }
static void around(int v) { push(v); push(nb[v][0]); push(nb[v][1]); push(nb[v][2]); }
static int revise(int v) {
  unsigned char dv = dom[v], d0 = dom[nb[v][0]], d1 = dom[nb[v][1]], d2 = dom[nb[v][2]], sv = 0, s0 = 0, s1 = 0, s2 = 0; int k;
  for (k = 0; k < 13; k++) if ((PAT[k][0] & dv) && (PAT[k][1] & d0) && (PAT[k][2] & d1) && (PAT[k][3] & d2)) { sv |= PAT[k][0]; s0 |= PAT[k][1]; s1 |= PAT[k][2]; s2 |= PAT[k][3]; }
  if (!sv) return 0;
  if (sv != dv) { dom[v] = sv; around(v); }
  if ((d0 & s0) != d0) { int u = nb[v][0]; dom[u] = d0 & s0; if (!dom[u]) return 0; around(u); }
  if ((d1 & s1) != d1) { int u = nb[v][1]; dom[u] = d1 & s1; if (!dom[u]) return 0; around(u); }
  if ((d2 & s2) != d2) { int u = nb[v][2]; dom[u] = d2 & s2; if (!dom[u]) return 0; around(u); }
  return 1;
}
static int propagate(void) {
  while (qn) { int v = queue[qh]; qh = (qh + 1) % MAXN; qn--; inq[v] = 0; if (!revise(v)) { while (qn) { inq[queue[qh]] = 0; qh = (qh + 1) % MAXN; qn--; } return 0; } }
  return 1;
}
static int bits(unsigned char d) { return (d & 1) + ((d >> 1) & 1) + ((d >> 2) & 1) + ((d >> 3) & 1); }
static int give(int v, unsigned char c) { dom[v] = c; qh = qt = qn = 0; around(v); return propagate(); }
static int strike(int v, unsigned char c) { dom[v] &= (unsigned char)~c; if (!dom[v]) return 0; qh = qt = qn = 0; around(v); return propagate(); }
static int tryall(void) {          /* every open colour at every point tried by itself; 0 if the node is contradictory */
  int changed = 1, v; unsigned char c;
  while (changed) {
    changed = 0;
    for (v = 0; v < n; v++) {
      if (bits(dom[v]) < 2) continue;
      for (c = 1; c <= 8; c <<= 1) {
        int ok;
        if (!(dom[v] & c) || bits(dom[v]) < 2) continue;
        memcpy(save, dom, n); ok = give(v, c); memcpy(dom, save, n);
        if (!ok) { if (!strike(v, c)) return 0; changed = 1; }
      }
    }
  }
  return 1;
}
static int search(int depth) {
  int v, best = -1, bb = 5, r; unsigned char c;
  if (++nodes > limit) return -1;
  if (!tryall()) return 0;
  for (v = 0; v < n; v++) { int b = bits(dom[v]); if (b > 1 && b < bb) { bb = b; best = v; if (b == 2) break; } }
  if (best < 0) return 1;
  memcpy(stack + (size_t)depth * n, dom, n);
  for (c = 1; c <= 8; c <<= 1) {
    if (!(stack[(size_t)depth * n + best] & c)) continue;
    memcpy(dom, stack + (size_t)depth * n, n);
    if (give(best, c)) { r = search(depth + 1); if (r) return r; }
  }
  return 0;
}
int main(int argc, char **argv) {
  int v, j, r;
  limit = argc > 1 ? atol(argv[1]) : 1000000L;
  stack = malloc((size_t)MAXN * MAXN); if (!stack) return 2;
  while (scanf("%d", &n) == 1) {
    if (n < 4 || n > MAXN) return 3;
    for (v = 0; v < n; v++) for (j = 0; j < 3; j++) { if (scanf("%d", &nb[v][j]) != 1 || nb[v][j] < 0 || nb[v][j] >= n) return 4; }
    for (v = 0; v < n; v++) { dom[v] = 15; inq[v] = 0; }
    dom[0] = 1; nodes = 0; qh = qt = qn = 0;
    for (v = 0; v < n; v++) push(v);
    r = propagate() ? search(0) : 0;
    if (r == 1) { printf("FOUND %ld", nodes); for (v = 0; v < n; v++) printf(" %d", dom[v] == 1 ? 0 : dom[v] == 2 ? 1 : dom[v] == 4 ? 2 : dom[v] == 8 ? 3 : 9); printf("\n"); }
    else printf(r == 0 ? "NONE %ld\n" : "LIMIT %ld\n", nodes);
    fflush(stdout);
  }
  return 0;
}
