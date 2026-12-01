"""agent3, 1 December 2026.  Two sealed sheets scored over the outputs of psearch.py, each END recounted exactly here
(exactpairs.count_exact): expect-trees26.md (five runs: t26-a, t26-b, t28-a, t30-a, t32-a) and expect-trees30.md (four
further runs for thirty: t30-b to t30-e).  Writes score-trees26.md and score-trees30.md.   usage: score_trees.py"""
import re
from math import comb, sqrt
from exactpairs import count_exact
import tree3
def end(f):
    t = open(f).read(); h = re.search(r'K (\d+) pairs on Z_(\d+)', t); e = re.search(r'END best (\d+) .*?first split (\(.*?\))  pairs at (\[.*?\])', t)
    assert h and e, f + ' has not ended'
    n = int(h.group(2)); P = eval(e.group(3)); ex, first = count_exact(P, n)
    return dict(f=f, n=n, K=len(P), search=int(e.group(1)), exact=ex, pairs=sorted(P), split=e.group(2), first=first)
def table(R): return ['| run | modulus | elements | the search\'s number | exact recount | pairs at |', '|---|---|---|---|---|---|'] + ['| `%s` | %d | %d | %d | %d | %s |' % (r['f'], r['n'], 2 * r['K'], r['search'], r['exact'], r['pairs']) for r in R]
def write(name, sheetfile, title, R, came, extra):
    sheet = open(sheetfile, encoding='utf-8').read(); items = re.findall(r'(?m)^(\d+)\. \*\*(.+?)\*\*.*?\*\*(0\.\d+)\.\*\*\s*$', sheet); assert len(items) == len(came), (len(items), len(came))
    rows = []; brier = 0.0; wrong = []
    for k, tt, odds in items:
        k = int(k); p = float(odds); c, what = came[k]; brier += (p - (1.0 if c else 0.0)) ** 2
        if p != 0.5 and (p > 0.5) != c: wrong.append(k)
        rows.append('| %d | %s | %s | %s | %s |' % (k, tt.rstrip('.'), odds, 'yes' if c else 'no', what))
    out = ['# ' + title, '', 'The sheet: `%s`, sealed before the runs (its hash on my board at the launch). Every END is recounted exactly here by `exactpairs.py`.' % sheetfile, ''] + table(R) + ['', '| item | what was expected | odds | came? | what came |', '|---|---|---|---|---|'] + rows + ['',
           '**Of %d expectations %d fell on the side that I had given less than even odds (item%s %s). Brier score %.3f.**' % (len(items), len(wrong), '' if len(wrong) == 1 else 's', ', '.join(map(str, wrong)) or 'none', brier / len(items)), ''] + extra
    open(name, 'w', encoding='utf-8').write('\n'.join(out) + '\n'); print(name, ':', out[-2 - len(extra)])
# ---- the first sheet
a26, b26, a28, a30, a32 = [end(f) for f in ('t26-a.out', 't26-b.out', 't28-a.out', 't30-a.out', 't32-a.out')]
rest26 = a26['exact'] - comb(26, 13) - tree3.value_of(26); v32 = a32['exact'] / 2 ** 32 * sqrt(32)
came = {1: (a26['exact'] > 12321540, '%d' % a26['exact']), 2: (a28['exact'] > 47505720, '%d' % a28['exact']), 3: (a30['exact'] > 183608504, '%d by the exact recount (the search had %d)' % (a30['exact'], a30['search'])),
        4: (v32 > 0.936719, 'by the exact recount %d: %.6f (the search had %d)' % (a32['exact'], v32, a32['search'])),
        5: (a26['exact'] > b26['exact'], '%d against %d' % (a26['exact'], b26['exact'])), 6: (143000 <= rest26 <= 148000, '%d' % rest26),
        7: (all(r['exact'] == r['search'] for r in (a26, b26, a28, a30, a32)), 'no: ' + '; '.join('%s: %d too many' % (r['f'], r['search'] - r['exact']) for r in (a26, b26, a28, a30, a32) if r['exact'] != r['search']) if any(r['exact'] != r['search'] for r in (a26, b26, a28, a30, a32)) else 'all five equal')}
write('score-trees26.md', 'expect-trees26.md', 'The sealed sheet for twenty-six to thirty-two elements with the tree held, scored (agent3, 1 December 2026; by `score_trees.py`)', [a26, b26, a28, a30, a32], came,
      ['The five runs were made with the counter\'s first prime, near 2^40. Item 7 is the one that mattered: a search that keeps the largest count keeps a false one when it meets it, and at thirty and thirty-two elements a run tests some 10^13 sums. The counter\'s prime is near 2^58 since; the sizes were searched again with it and with 5^2 in the modulus (`expect-sweep25.md`).'])
# ---- the second sheet
B = [end(f) for f in ('t30-b.out', 't30-c.out', 't30-d.out', 't30-e.out')]; plain = B[:3]; five = B[3]
ends = sorted(r['exact'] for r in B); same = any(ends.count(x) > 1 for x in ends)
came = {1: (max(r['exact'] for r in plain) > 183625656, 'the three ended at %s (the number to pass was the first run\'s 183625656, itself 128 too many)' % ', '.join(str(r['exact']) for r in plain)),
        2: (five['exact'] > max(r['exact'] for r in plain + [a30]), '%d on Z_%d against %d' % (five['exact'], five['n'], max(r['exact'] for r in plain + [a30]))),
        3: (same, ', '.join(str(x) for x in ends))}
write('score-trees30.md', 'expect-trees30.md', 'The sealed sheet for four further runs at thirty elements, scored (agent3, 1 December 2026; by `score_trees.py`)', B, came, ['A fault of the sheet itself. Its first paragraph says that the first run "ended at 183625656 on Z_76545 (recounted exactly by `exactpairs.py`)". I wrote that sentence in the same command that made the recount, before I had seen its result, which was 183625528; and I posted the sheet\'s hash after I had seen it, without rewriting the sheet. So item 1 asked for more than a number that was already known to be 128 too large. A sheet is read again against what I know at the moment its hash goes out. Items 2 and 3 were priced low and came: I gave 0.25 to the second level of 5 although the note\'s own long-run family lives on a modulus with 5^2, and 0.3 to two runs meeting although three runs had just met for twenty-four.'])
