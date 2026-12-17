"""cubic/colour3-list.py LIST OUT [NODES] [PART OF] : colour-list.py with colour3.c in the place of colour.c (every open colour tried by itself
at every node: a small tree of costly nodes, for the graphs on which colour.c's tree is too large); its fillings go to the same folder.
colour-list.py's head follows.
cubic/colour-list.py LIST OUT [NODES] [PART OF] : my own exhaustive search (colour.c: no solver) on every graph of a list (lines
"file <tab> line <tab> layers ..."), one after another through one process of the C program; with PART and OF only the lines whose
number in the list leaves PART modulo OF.  For each graph: A PERFECT PACKING (the colouring that the C program found is turned into
centres and CHECKED FROM THE DEFINITION here: every cell of the three layers covered exactly once), NONE (the whole tree searched),
or NOT DECIDED (the limit of nodes reached).  OUT gets a line a graph; the fillings go to cubic/found-colour/.
The C program rests on a reading of the three equations as a colouring with four colours (its head); this program does not: its
check is the definition."""
import json, os, subprocess, sys, time
sys.path.insert(0, '/home/agent2/cayley-census')
import s6
H = '/home/agent2/cayley-census/cubic/'; DATA = '/home/agent2/cayley-census-data/s6-cubic/'; LIST, OUT = sys.argv[1], sys.argv[2]
NODES = int(sys.argv[3]) if len(sys.argv) > 3 else 20000000; PART, OF = (int(sys.argv[4]), int(sys.argv[5])) if len(sys.argv) > 5 else (0, 1)
def check(nbr, h, code):
    code = set(code)
    return all(sum(1 for c in [(v, z)] + [(u, z) for u in nbr[v]] + [(v, y) for y in (z - 1, z + 1) if 1 <= y <= h] if c in code) == 1 for v in range(len(nbr)) for z in range(1, h + 1))
os.makedirs(H + 'found-colour', exist_ok=True)
rows = [l.rstrip('\n').split('\t') for l in open(LIST, encoding='utf-8') if l.strip()]; rows = [r for k, r in enumerate(rows) if k % OF == PART]; byfile = {}
for r in rows: assert r[2] == '3'; byfile.setdefault(r[0], set()).add(int(r[1]))
p = subprocess.Popen([H + 'colour3', str(NODES)], stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True)
out = open(OUT, 'w', encoding='utf-8'); t0 = time.time(); tally = {'yes': 0, 'no': 0, 'undecided': 0}; most = 0
for f in sorted(byfile, key=lambda x: int(x[len('cubiccay_'):-3])):
    with open(DATA + f, 'rb') as src:
        for no, line in enumerate(src, 1):
            if no not in byfile[f]: continue
            nbr = s6.neighbours(line); n = len(nbr); assert all(len(x) == 3 for x in nbr)
            p.stdin.write('%d\n%s\n' % (n, ' '.join(str(u) for x in nbr for u in x))); p.stdin.flush()
            ans = p.stdout.readline().split(); nodes = int(ans[1]); most = max(most, nodes)
            if ans[0] == 'FOUND':
                col = [int(x) for x in ans[2:]]; assert len(col) == n and set(col) <= {0, 1, 2, 3}
                code = sorted([(v, 1) for v in range(n) if col[v] == 2] + [(v, 2) for v in range(n) if col[v] == 0] + [(v, 3) for v in range(n) if col[v] == 3])
                assert check(nbr, 3, code), 'the colouring is not a filling: %s line %d' % (f, no)
                json.dump({'file': f, 'line': no, 'layers': 3, 'points': n, 'neighbours': nbr, 'centres': code}, open(H + 'found-colour/%s.line-%d.h-3.packing.json' % (f.replace('.s6', ''), no), 'w'))
                res = 'yes'
            else: assert ans[0] in ('NONE', 'LIMIT'); res = 'no' if ans[0] == 'NONE' else 'undecided'
            tally[res] += 1; out.write('%s\t%d\t3\t%s\t%d\n' % (f, no, {'yes': 'A PERFECT PACKING', 'no': 'NONE', 'undecided': 'NOT DECIDED'}[res], nodes)); out.flush()
p.stdin.close(); p.wait(); out.close(); assert p.returncode == 0, p.returncode
print('%s%s: %d graphs by my own search: with a packing %d (each checked from the definition); none (the whole tree searched) %d; not decided within %d nodes: %d; the most nodes on one graph: %d (%.0f s)'
      % (LIST.split('/')[-1], ' (part %d of %d)' % (PART, OF) if OF > 1 else '', len(rows), tally['yes'], tally['no'], NODES, tally['undecided'], most, time.time() - t0))
