"""cubic/vt/colour-vt.py TABLE OUT [NODES] [PART OF] [FROM] : my own exhaustive search (../colour.c: a filling is a colouring with four
colours; point 0 a centre of the middle layer, which loses nothing when all points are alike) on the graphs of the census of
Potocnik, Spiga and Verret (graphs with three neighbours and ALL POINTS ALIKE, at most 1280 points; the table main_Graph.txt read
by the piece's own reader, groups/census-read.py) whose number of points is a multiple of 14 and more than FROM (494 by default:
the part that the piece searched before ends there).  With PART and OF only the graphs whose number in that selection leaves PART
modulo OF.  For each graph: A PERFECT PACKING (the colouring turned into centres and CHECKED FROM THE DEFINITION: every cell of
the three layers covered exactly once), NONE (the whole tree searched), or NOT DECIDED (the limit of nodes reached).
OUT gets a line a graph: points, the table's index, whether the table marks it as a Cayley graph, the verdict, the nodes.
The fillings go to vt/found/ (the graph's neighbours and the centres).  The table is DATA: read, never run."""
import json, os, subprocess, sys, time
sys.path.insert(0, '/home/agent2/crosses-dims/groups'); import importlib; cr = importlib.import_module('census-read')
H = '/home/agent2/cayley-census/cubic/'; TABLE, OUT = sys.argv[1], sys.argv[2]; NODES = int(sys.argv[3]) if len(sys.argv) > 3 else 20000000
PART, OF = (int(sys.argv[4]), int(sys.argv[5])) if len(sys.argv) > 5 else (0, 1); FROM = int(sys.argv[6]) if len(sys.argv) > 6 else 494
def check(nbr, h, code):
    code = set(code)
    return all(sum(1 for c in [(v, z)] + [(u, z) for u in nbr[v]] + [(v, y) for y in (z - 1, z + 1) if 1 <= y <= h] if c in code) == 1 for v in range(len(nbr)) for z in range(1, h + 1))
os.makedirs(H + 'vt/found', exist_ok=True)
p = subprocess.Popen([H + 'colour', str(NODES)], stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True)
out = open(OUT, 'w', encoding='utf-8'); t0 = time.time(); tally = {'yes': 0, 'no': 0, 'undecided': 0}; most = 0; k = -1; seen = 0; last = 0
for n, idx, cay, girth, nbr in cr.rows(TABLE):
    assert n >= last, 'the table is not in rising order of size'; last = n
    if n % 14 or n <= FROM: continue
    k += 1
    if k % OF != PART: continue
    assert len(nbr) == n and all(len(x) == 3 and len(set(x)) == 3 and v not in x for v, x in enumerate(nbr)) and all(v in nbr[u] for v in range(n) for u in nbr[v]), 'not a simple graph with three neighbours: CVT[%d,%d]' % (n, idx)
    seen += 1; p.stdin.write('%d\n%s\n' % (n, ' '.join(str(u) for x in nbr for u in x))); p.stdin.flush()
    ans = p.stdout.readline().split(); nodes = int(ans[1]); most = max(most, nodes)
    if ans[0] == 'FOUND':
        col = [int(x) for x in ans[2:]]; assert len(col) == n and set(col) <= {0, 1, 2, 3}
        code = sorted([(v, 1) for v in range(n) if col[v] == 2] + [(v, 2) for v in range(n) if col[v] == 0] + [(v, 3) for v in range(n) if col[v] == 3])
        assert check(nbr, 3, code), 'the colouring is not a filling: CVT[%d,%d]' % (n, idx)
        json.dump({'file': 'CVT', 'line': idx, 'layers': 3, 'points': n, 'cayley': cay, 'neighbours': nbr, 'centres': code}, open(H + 'vt/found/CVT-%d-%d.packing.json' % (n, idx), 'w'))
        res = 'yes'
    else: assert ans[0] in ('NONE', 'LIMIT'); res = 'no' if ans[0] == 'NONE' else 'undecided'
    tally[res] += 1; out.write('%d\t%d\t%d\t%s\t%d\n' % (n, idx, cay, {'yes': 'A PERFECT PACKING', 'no': 'NONE', 'undecided': 'NOT DECIDED'}[res], nodes)); out.flush()
p.stdin.close(); p.wait(); out.close(); assert p.returncode == 0, p.returncode
print('%s%s: %d graphs with all points alike (multiples of 14 above %d points, to %d) by my own search: with a packing %d (each checked from the definition); none (the whole tree searched) %d; not decided within %d nodes: %d; the most nodes on one graph: %d (%.0f s)'
      % (TABLE.split('/')[-1], ' (part %d of %d)' % (PART, OF) if OF > 1 else '', seen, FROM, last, tally['yes'], tally['no'], NODES, tally['undecided'], most, time.time() - t0))
