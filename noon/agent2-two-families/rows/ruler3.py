# ruler3.py : the scorer tried on made-up tables whose failing lines are known, before the sheet is sealed.
# World 0: the real small box of five rows (80 columns), widths 40 to 80, as it is (the two bands do not overlap there).
# World 1: at one row-2 width a lost position is added above the bite's t (line b must fail).  World 2: one row-2 bite is given
# the t of another (lines b and e must fail).  World 3: at one row-2 width so many lost positions are added just under the
# bite's t that its middle rises among the other widths' (line a must fail; b must still hold).
import subprocess, sys, os, shutil
D = '/home/agent2/chomp-rows/'; W = D + 'ruler-worlds/'; os.makedirs(W, exist_ok=True); PY = '/home/agent2/vuza/.venv/bin/python'
RR = 5; LO, HI = 40, 80
rows = [l.split('\t') for l in open(D + 't80-5.tsv').read().split('\n') if l]; hist = [tuple(map(int, l.split())) for l in open(D + 't-5x80.hist') if l.split()[0] == str(RR)]
def write(k, rows_, hist_):
    open(W + 'w%d.tsv' % k, 'w').write('\n'.join('\t'.join(r) for r in rows_) + '\n'); open(W + 'w%d.hist' % k, 'w').write(''.join('%d\t%d\t%d\t%d\n' % h for h in hist_))
def retab(rows_, hist_):          # lost, longest and middle from the counts, so that a world is one table
    H = {}
    for rp, x, v, q in hist_: H.setdefault(x, {})[v] = H.setdefault(x, {}).get(v, 0) + q
    out = [rows_[0]]
    for r in rows_[1:]:
        a = int(r[0]); h = H.get(a, {}); n = sum(h.values()); k = (n + 1) // 2; s = 0; med = -1
        for v in sorted(h):
            s += h[v]
            if s >= k: med = v; break
        out.append([r[0], str(n), r[2], str(max(h) if h else -1), str(med), str(h.get(0, 0))])
    return out, [(RR, x, v, q) for x in sorted(H) for v, q in sorted(H[x].items())]
two = [int(r[0]) for r in rows[1:] if any(x.startswith('2:') for x in r[2].split()) and LO <= int(r[0]) <= HI]
write(0, rows, hist)
a1 = two[0]; t1 = int([x for x in rows[a1][2].split() if x.startswith('2:')][0][2:]); write(1, *retab(rows, hist + [(RR, a1, t1 + 3, 1)]))
a2, a3 = two[1], two[2]; r2 = [list(r) for r in rows]; r2[a2][2] = rows[a3][2]; write(2, r2, hist)
a4 = two[3]; t4 = int([x for x in rows[a4][2].split() if x.startswith('2:')][0][2:]); n4 = int(rows[a4][1]); write(3, *retab(rows, hist + [(RR, a4, t4 - 1, 10 * n4)]))
want = {0: None, 1: {'5b'}, 2: {'5b', '5e'}, 3: {'5a'}}; base = None; ok = True
for k in range(4):
    out = subprocess.run([PY, '-I', D + 'score-rows.py', W + 'w%d.tsv' % k, W + 'w%d.hist' % k, str(RR), str(LO), str(HI)], capture_output=True, text=True).stdout
    failed = set(l.split()[0] for l in out.split('\n') if 'FAILED' in l)
    if k == 0: base = failed; print('world 0 (the real small box): failed lines %s' % sorted(failed))
    else:
        new = failed - base; gone = base - failed; good = want[k] <= failed and new == want[k]; ok &= good
        print('world %d: failed lines %s; newly failed %s; wanted among the failed: %s; %s' % (k, sorted(failed), sorted(new), sorted(want[k]), 'AS IT SHOULD BE' if good else 'NOT AS IT SHOULD BE'))
print('RULER: ' + ('every world as it should be' if ok else 'A WORLD IS NOT AS IT SHOULD BE')); sys.exit(0 if ok else 1)
