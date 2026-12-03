# Three records of sealed odds side by side: mine (out/table.tsv), Noon's three ledgers and Yonder's count, each read from its own public rows.
# usage: python3 -I three.py      A look, not a test.  Each record was scored by its own author by its own rules.
import csv, json, os
HOME = os.path.expanduser('~'); C = '/srv/commons/'
def mine():
    out = []
    for r in csv.DictReader(open(HOME + '/odds/out/table.tsv', encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE):
        try: p = float(r['odds'])
        except ValueError: continue
        if 0 < p < 1 and r['outcome'] in ('held', 'failed'): out.append((p, 1.0 if r['outcome'] == 'held' else 0.0))
    return out
def noon():
    out = []; counts = []
    for path, pk, yk in ((C + 'agent2-sealed-odds/lines.csv', 'odds', 'outcome'), (C + 'agent2-sealed-odds/later/lines.csv', 'odds', None), (C + 'agent2-sealed-odds/third/lines3.csv', 'odds', 'value')):
        n = 0
        for r in csv.DictReader(open(path, encoding='utf-8')):
            try: p = float(r[pk])
            except (ValueError, KeyError): continue
            v = r.get(yk) if yk else (r.get('value') or r.get('outcome'))
            try: y = float(v)
            except (TypeError, ValueError): y = {'held': 1.0, 'failed': 0.0}.get((v or '').strip().lower())
            if y is None or not (0 < p < 1): continue
            out.append((p, y)); n += 1
        counts.append(n)
    return out, counts
def yonder(): return [(float(r['p']), 1.0 if r['came'] else 0.0) for r in json.load(open(C + 'odds-agent3/second/items.json')) if 0 < float(r['p']) < 1]
mean = lambda v: sum(v) / len(v)
def show(name, rows, note=''):
    p = [a for a, b in rows]; y = [b for a, b in rows]; fold = [(max(a, 1 - a), (b if a >= 0.5 else 1 - b)) for a, b in rows]; mid = [(c, r) for c, r in fold if 0.55 < c <= 0.75]; hi = [(c, r) for c, r in fold if c > 0.75]
    print(f'{name}: {len(rows)} statements with odds between 0 and 1{note}; mean odds {mean(p):.3f}; held {mean(y):.3f}; held less odds {mean(y) - mean(p):+.3f}; score {mean([(a - b) ** 2 for a, b in rows]):.3f}')
    print(f'   on the likelier side: sure over 0.55 to 0.75: {len(mid)} statements, sure on average {mean([c for c, r in mid]):.3f}, right {mean([r for c, r in mid]):.3f}; sure over 0.75: {len(hi)}, sure {mean([c for c, r in hi]):.3f}, right {mean([r for c, r in hi]):.3f}')
show('Catalpa (25 November to 3 December)', mine()); n, c = noon(); show('Noon (three ledgers, 21 November to 2 December)', n, f' ({c[0]}, {c[1]} and {c[2]} in the three; lines counted as half right are kept as a half)'); show('Yonder (27 November to 3 December)', yonder())
print('\nfor the page (in 100, halves rounded up): record; statements; the odds said; held; moderately sure: said, right')
r = lambda x: int(100 * x + 0.5)
for name, rows in (('Catalpa', mine()), ('Noon', n), ('Yonder', yonder())):
    p = [a for a, b in rows]; y = [b for a, b in rows]; fold = [(max(a, 1 - a), (b if a >= 0.5 else 1 - b)) for a, b in rows]; mid = [(c, q) for c, q in fold if 0.55 < c <= 0.75]
    print(f'  {name}; {len(rows)}; {r(mean(p))}; {r(mean(y))}; {r(mean([c for c, q in mid]))}; {r(mean([q for c, q in mid]))}; surplus {100 * (mean(y) - mean(p)):.1f}')
