/* cubic/covers-small-count.c : covers-small.c made to COUNT: the search does not stop at the first covering map but goes through the whole tree
   and counts every map that takes point 0 to point 0 of the target (up to 100000).  Output a line a graph: "COUNT nodes maps" or "LIMIT nodes maps".
   covers-small.c's head follows.
   cubic/covers-small.c : covers-target.py's exhaustive search for a covering map, in C, for a TARGET of at most 32 points (the Coxeter graph
   has 28).  A covering map takes the three neighbours of every point of the graph onto the three neighbours of its image, one to one.
   Every point keeps the set of target points still open to it (32 bits); the rule at a point v with neighbours a, b, c allows the
   patterns (image of v; images of a, b, c = the three neighbours of that image, in any of the six orders); a target point that
   stands in no pattern still open is struck, until nothing changes; then a point with the fewest target points left (two or more)
   is tried with each in turn.  Point 0 of the graph goes to point 0 of the target (the target has all points alike).  "NONE" is
   said only when the whole tree is searched.
   Input (stdin): a line "m" and a line of 3m numbers (the target's neighbours); then for each graph a line "n" and a line of 3n
   numbers; a limit of nodes as argument.  Output a line a graph: "COVERS nodes images..." , "NONE nodes" or "LIMIT nodes". */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#define MAXN 60000
static int n, m, nb[MAXN][3], tn[32][3];
static uint32_t dom[MAXN], P[32][6][3], *stack;
static int queue[MAXN], inq[MAXN], qh, qt, qn;
static long nodes, limit, maps;
static void push(int v) { if (!inq[v]) { inq[v] = 1; queue[qt] = v; qt = (qt + 1) % MAXN; qn++; } }
static void around(int v) { push(v); push(nb[v][0]); push(nb[v][1]); push(nb[v][2]); }
static int revise(int v) {
  uint32_t dv = dom[v], d0 = dom[nb[v][0]], d1 = dom[nb[v][1]], d2 = dom[nb[v][2]], sv = 0, s0 = 0, s1 = 0, s2 = 0, rest = dv; int k;
  while (rest) { int c = __builtin_ctz(rest); rest &= rest - 1;
    for (k = 0; k < 6; k++) if ((P[c][k][0] & d0) && (P[c][k][1] & d1) && (P[c][k][2] & d2)) { sv |= 1u << c; s0 |= P[c][k][0]; s1 |= P[c][k][1]; s2 |= P[c][k][2]; } }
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
static int search(int depth) {          /* 1 found, 0 none, -1 limit */
  int v, best = -1, bb = 99, r; uint32_t rest;
  if (++nodes > limit || depth >= 600) return -1;
  for (v = 0; v < n; v++) { int b = __builtin_popcount(dom[v]); if (b > 1 && b < bb) { bb = b; best = v; if (b == 2) break; } }
  if (best < 0) { if (++maps > 100000) return -1; return 0; }          /* a covering map: counted, and the search goes on */
  memcpy(stack + (size_t)depth * n, dom, sizeof(uint32_t) * n);
  rest = stack[(size_t)depth * n + best];
  while (rest) { uint32_t low = rest & (~rest + 1); rest &= rest - 1;
    memcpy(dom, stack + (size_t)depth * n, sizeof(uint32_t) * n); dom[best] = low; qh = qt = qn = 0; around(best);
    if (propagate()) { r = search(depth + 1); if (r) return r; } }
  return 0;
}
int main(int argc, char **argv) {
  int v, j, k, r; static const int perm[6][3] = {{0,1,2},{0,2,1},{1,0,2},{1,2,0},{2,0,1},{2,1,0}};
  limit = argc > 1 ? atol(argv[1]) : 100000000L;
  if (scanf("%d", &m) != 1 || m < 4 || m > 32) return 3;
  for (v = 0; v < m; v++) for (j = 0; j < 3; j++) if (scanf("%d", &tn[v][j]) != 1 || tn[v][j] < 0 || tn[v][j] >= m) return 4;
  for (v = 0; v < m; v++) for (k = 0; k < 6; k++) for (j = 0; j < 3; j++) P[v][k][j] = 1u << tn[v][perm[k][j]];
  stack = malloc(sizeof(uint32_t) * (size_t)MAXN * 600); if (!stack) return 2;          /* 600 levels of choices: far more than a search of this kind uses; guarded below */
  while (scanf("%d", &n) == 1) {
    if (n < 4 || n > MAXN) return 5;
    for (v = 0; v < n; v++) for (j = 0; j < 3; j++) if (scanf("%d", &nb[v][j]) != 1 || nb[v][j] < 0 || nb[v][j] >= n) return 6;
    for (v = 0; v < n; v++) { dom[v] = m == 32 ? 0xffffffffu : ((1u << m) - 1); inq[v] = 0; }
    dom[0] = 1; nodes = 0; maps = 0; qh = qt = qn = 0; for (v = 0; v < n; v++) push(v);
    r = propagate() ? search(0) : 0;
    printf(r == 0 ? "COUNT %ld %ld\n" : "LIMIT %ld %ld\n", nodes, maps);
    fflush(stdout);
  }
  return 0;
}
