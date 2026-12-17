/* cubic/colour2.c : colour.c with ONE change, in the choice of the point to try next: the points are looked through in the order of
   their distance from point 0 (breadth first), not in the order of their numbers, so that the search grows outwards from what is
   already coloured.  The search tree is another one; what it decides is the same (NONE only when the whole tree is searched).
   colour.c's head follows.
   cubic/colour.c : an exhaustive search of my own (no solver) for a filling of X x P_3 with crosses, X with three neighbours at every
   point.  A filling is the same as a colouring of the points of X with four colours B, O, A, C (centre in the middle layer; no
   centre; centre in the first layer; centre in the third) such that
        a point B has its three neighbours O;
        a point A has one neighbour C and two O;      a point C has one neighbour A and two O;
        a point O has one neighbour A, one B, one C
   (read off the three equations "each cell is covered once", layer by layer; colour-list.py checks every colouring found against
   the definition itself).  Point 0 is given the colour B (a seventh of the points are B, and the graphs have all points alike).
   The search: every point keeps the set of colours still open to it; the rule at a point allows 13 patterns (its own colour with
   its neighbours' colours); a colour that stands in no pattern still open is struck, until nothing changes; then the point with the
   fewest colours left (two or more) is tried with each of them in turn.  A graph is NONE only when the whole tree is searched.
   Input (stdin): for each graph a line "n" and a line of 3n numbers (the neighbours of point 0, of point 1, ...); a limit of nodes as
   argument.  Output: a line a graph: "FOUND nodes colours..." (0 B, 1 O, 2 A, 3 C), "NONE nodes" or "LIMIT nodes". */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define MAXN 5000
static int n, nb[MAXN][3];
static unsigned char dom[MAXN];
static unsigned char *stack;          /* saved domains, one row of n a level */
static int queue[MAXN], inq[MAXN], qh, qt, qn;
static long nodes, limit;
static int order[MAXN];          /* the points by distance from point 0 */
/* the 13 patterns: own colour bit, then the three neighbours' colour bits; B=1, O=2, A=4, C=8 */
static const unsigned char PAT[13][4] = {
  {1, 2, 2, 2},
  {4, 8, 2, 2}, {4, 2, 8, 2}, {4, 2, 2, 8},
  {8, 4, 2, 2}, {8, 2, 4, 2}, {8, 2, 2, 4},
  {2, 4, 1, 8}, {2, 4, 8, 1}, {2, 1, 4, 8}, {2, 1, 8, 4}, {2, 8, 4, 1}, {2, 8, 1, 4} };
static void push(int v) { if (!inq[v]) { inq[v] = 1; queue[qt] = v; qt = (qt + 1) % MAXN; qn++; } }
static int revise(int v) {          /* the rule at v: strike what no open pattern holds; 0 if a set becomes empty */
  unsigned char dv = dom[v], d0 = dom[nb[v][0]], d1 = dom[nb[v][1]], d2 = dom[nb[v][2]], sv = 0, s0 = 0, s1 = 0, s2 = 0; int k;
  for (k = 0; k < 13; k++) if ((PAT[k][0] & dv) && (PAT[k][1] & d0) && (PAT[k][2] & d1) && (PAT[k][3] & d2)) { sv |= PAT[k][0]; s0 |= PAT[k][1]; s1 |= PAT[k][2]; s2 |= PAT[k][3]; }
  if (!sv) return 0;
  if (sv != dv) { dom[v] = sv; push(v); push(nb[v][0]); push(nb[v][1]); push(nb[v][2]); }
  if ((d0 & s0) != d0) { int u = nb[v][0]; dom[u] = d0 & s0; if (!dom[u]) return 0; push(u); push(nb[u][0]); push(nb[u][1]); push(nb[u][2]); }
  if ((d1 & s1) != d1) { int u = nb[v][1]; dom[u] = d1 & s1; if (!dom[u]) return 0; push(u); push(nb[u][0]); push(nb[u][1]); push(nb[u][2]); }
  if ((d2 & s2) != d2) { int u = nb[v][2]; dom[u] = d2 & s2; if (!dom[u]) return 0; push(u); push(nb[u][0]); push(nb[u][1]); push(nb[u][2]); }
  return 1;
}
static int propagate(void) {
  while (qn) { int v = queue[qh]; qh = (qh + 1) % MAXN; qn--; inq[v] = 0; if (!revise(v)) { while (qn) { inq[queue[qh]] = 0; qh = (qh + 1) % MAXN; qn--; } return 0; } }
  return 1;
}
static int bits(unsigned char d) { return (d & 1) + ((d >> 1) & 1) + ((d >> 2) & 1) + ((d >> 3) & 1); }
static int search(int depth) {          /* 1 found, 0 none, -1 limit */
  int v, best = -1, bb = 5, c, r;
  if (++nodes > limit) return -1;
  { int i; for (i = 0; i < n; i++) { int b; v = order[i]; b = bits(dom[v]); if (b > 1 && b < bb) { bb = b; best = v; if (b == 2) break; } } }
  if (best < 0) return 1;
  memcpy(stack + (size_t)depth * n, dom, n);
  for (c = 1; c <= 8; c <<= 1) {
    if (!(stack[(size_t)depth * n + best] & c)) continue;
    memcpy(dom, stack + (size_t)depth * n, n); dom[best] = c; qh = qt = qn = 0;
    push(best); push(nb[best][0]); push(nb[best][1]); push(nb[best][2]);
    if (propagate()) { r = search(depth + 1); if (r) return r; }
  }
  return 0;
}
int main(int argc, char **argv) {
  int v, j, r;
  limit = argc > 1 ? atol(argv[1]) : 100000000L;
  stack = malloc((size_t)MAXN * MAXN); if (!stack) return 2;
  while (scanf("%d", &n) == 1) {
    if (n < 4 || n > MAXN) return 3;
    for (v = 0; v < n; v++) for (j = 0; j < 3; j++) { if (scanf("%d", &nb[v][j]) != 1 || nb[v][j] < 0 || nb[v][j] >= n) return 4; }
    for (v = 0; v < n; v++) { dom[v] = 15; inq[v] = 0; }
    { int head = 0, tail = 0; static char seen[MAXN]; memset(seen, 0, n); order[tail++] = 0; seen[0] = 1;
      while (head < tail) { int u = order[head++]; for (j = 0; j < 3; j++) if (!seen[nb[u][j]]) { seen[nb[u][j]] = 1; order[tail++] = nb[u][j]; } }
      if (tail != n) return 5; }          /* (the graph must be connected) */
    dom[0] = 1; nodes = 0; qh = qt = qn = 0;
    for (v = 0; v < n; v++) push(v);
    r = propagate() ? search(0) : 0;
    if (r == 1) { printf("FOUND %ld", nodes); for (v = 0; v < n; v++) printf(" %d", dom[v] == 1 ? 0 : dom[v] == 2 ? 1 : dom[v] == 4 ? 2 : dom[v] == 8 ? 3 : 9); printf("\n"); }
    else printf(r == 0 ? "NONE %ld\n" : "LIMIT %ld\n", nodes);
    fflush(stdout);
  }
  return 0;
}
