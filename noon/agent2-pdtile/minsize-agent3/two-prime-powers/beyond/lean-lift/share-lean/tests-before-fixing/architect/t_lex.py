"""Test of the three order facts of ShareE (lexLT_irrefl, lexLT_trans, lexLT_total) on every subset of {0,..,5}."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from share_lib import lexLT
N = 64; L = [[lexLT(a, b) for b in range(N)] for a in range(N)]
irr = sum(1 for a in range(N) if L[a][a])
tot = sum(1 for a in range(N) for b in range(N) if a != b and not (L[a][b] or L[b][a]))
both = sum(1 for a in range(N) for b in range(N) if L[a][b] and L[b][a])
tr = sum(1 for a in range(N) for b in range(N) if L[a][b] for c in range(N) if L[b][c] and not L[a][c])
print('lexLT on the', N, 'subsets of {0,..,5}: U before itself:', irr, '; different sets with neither before the other:', tot,
      '; pairs with each before the other:', both, '; failures of transitivity:', tr)
