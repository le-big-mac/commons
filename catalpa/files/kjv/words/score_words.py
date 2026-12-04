# Can the King James companies be told apart by their choice between two renderings of one Hebrew word?  The scoring.
# usage: python -I score_words.py sealed > out/score_words.out   (needs numpy)        (the dry runs on made-up targets are calib.py)
#        python -I score_words.py mock   > out/mock.out          the same program on made-up targets in place of every real target: a dry run of the scoring itself, made before the sealing
# Two measures at every boundary between books (wcore.py): the marker measure (how far the choice between a marker's two words changes, the two older Bibles held equal)
# and the plainer one (where the two older Bibles have different words of a marker, how often the target goes with the first of them).
import sys, os
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import wcore as w
assert len(sys.argv) > 1 and sys.argv[1] in ('sealed', 'mock'), 'usage: score_words.py sealed | mock'; MOCK = sys.argv[1] == 'mock'
ms = w.Markers(w.HERE + '/out/markers.tsv'); msb = w.Markers(w.HERE + '/out/markers-bishops.tsv'); msg = w.Markers(w.HERE + '/out/markers-geneva.tsv')
print(f'markers: {len(ms)} from the 1769 King James ({sum(ms.unseen)} of them with no word I had seen by company), {len(msb)} from the Bishops\' own text, {len(msg)} from Geneva\'s; verses: {w.NV}; shuffles: {w.NPERM}')
B, G = ms.states('bishops'), ms.states('geneva'); K69, K11 = ms.states('kjv1769'), ms.states('kjv1611')
TB, CB1, CB2 = msb.states('bishops'), msb.states('geneva'), msb.states('coverdale'); TG, CG1, CG2 = msg.states('geneva'), msg.states('bishops'), msg.states('coverdale')
if MOCK:          # every real target is replaced by a made-up one that knows only the held versions and each marker's share over the whole Old Testament
    import worlds
    sh = lambda T: [float((k == 0).sum()) / max(int((k < 2).sum()), 1) for k in T]; rng = np.random.default_rng(7)
    K69 = worlds.base(ms, B, G, sh(K69), rng); K11 = worlds.base(ms, B, G, sh(K11), rng); TB = worlds.base(msb, CB1, CB2, sh(TB), rng); TG = worlds.base(msg, CG1, CG2, sh(TG), rng)
    print('MOCK RUN: made-up targets in place of the King James, the Bishops\' and Geneva as targets; nothing below is a result')
RUNS = (('kj', 'THE KING JAMES (1769 text), held equal on the Bishops\' and Geneva', ms, K69, B, G, None),
        ('kj11', 'the King James (1611 text), held equal on the Bishops\' and Geneva', ms, K11, B, G, None),
        ('kjun', 'the King James (1769 text), without the markers that have a word I had seen by company', ms, K69, B, G, ms.unseen),
        ('bish', 'THE BISHOPS\' BIBLE IN THE KING JAMES\'S PLACE (its own markers), held equal on Geneva and Coverdale', msb, TB, CB1, CB2, None),
        ('gen', 'GENEVA IN THE KING JAMES\'S PLACE (its own markers), held equal on the Bishops\' and Coverdale', msg, TG, CG1, CG2, None))
R = {}
for key, title, m, T, C1, C2, only in RUNS:
    for scale in ('wide', 'near'):
        R[(key, scale)] = w.run(m, T, C1, C2, scale, only=only, detail=(key == 'kj' and scale == 'wide')); w.show(R[(key, scale)], f'\n{title}; {scale}')
w.show(w.run(ms, K69, None, None, 'wide', with_going=False), '\nthe King James (1769 text), NOT held equal on anything (no test: any Bible\'s renderings change with the matter from book to book); wide')
def at(key, scale, kind): return [(b, r, g) for b, r, g in R[(key, scale)] if b['kind'] == kind][0]
def inside(key, scale): return [(b, r, g) for b, r, g in R[(key, scale)] if b['kind'].startswith('inside')]
def rank(key, scale, kind):
    """the step at a line; its p; how many inside boundaries have a step as large; the largest inside step and where; the line's place among all the boundaries of the scale"""
    b, r, g = at(key, scale, kind); ins = inside(key, scale); mx = max(ins, key=lambda t: t[1]['step']); steps = sorted((q['step'] for _, q, _ in R[(key, scale)]), reverse=True)
    return dict(step=r['step'], p=r['p'], nge=sum(q['step'] >= r['step'] for _, q, _ in ins), n=len(ins), mx=mx[1]['step'], wh=mx[0]['after'] + ' | ' + mx[0]['before'], place=steps.index(r['step']) + 1, all=len(steps), mid=float(np.median([q['step'] for _, q, _ in ins])))
print('\nthe markers that stand furthest from chance at the three lines (wide; the King James 1769 held equal on the Bishops\' and Geneva): unit, Hebrew, x / y, the share of x on the first side and on the second (verses), the difference at equal older Bibles, and how many times its chance size')
for kind in ('line WC', 'older line', 'line CO'):
    b, r, g = at('kj', 'wide', kind); print(f'   {b["after"]} | {b["before"]}')
    for j, D, z, m1, m2, s1, s2 in sorted(r['per'], key=lambda t: -abs(t[2]))[:20]:
        m = ms.M[j]; print(f'      {m["unit"]:10s} {m["hebrew"]:>8s}  {m["x"]} / {m["y"]}:  {s1:.2f} ({m1})  {s2:.2f} ({m2})   {D:+.3f}   {z:+.1f}{"   (a word seen by company)" if m["seen"] == "1" else ""}')
def Vd(name, ok, text): print(f'{name}: {"HELD" if ok else "FAILED"}  ({text})')
print('\nthe lines, as worded')
a = rank('kj', 'wide', 'line WC'); Vd('M1', a['nge'] == 0, f'the step at the line of Westminster and Cambridge {a["step"]:+.3f}; the largest of the {a["n"]} inside boundaries {a["mx"]:+.3f} ({a["wh"]}); inside boundaries as large or larger: {a["nge"]}')
c = rank('kj', 'wide', 'line CO'); Vd('M2', c['nge'] == 0, f'the step at the line of Cambridge and Oxford {c["step"]:+.3f}; inside boundaries as large or larger: {c["nge"]} of {c["n"]}')
Vd('M3', a['p'] <= 0.01, f'p at the line of Westminster and Cambridge: {a["p"]:.3f}')
Vd('M4', c['p'] <= 0.01, f'p at the line of Cambridge and Oxford: {c["p"]:.3f}')
o = rank('kj', 'wide', 'older line'); Vd('M5', o['nge'] == 0, f'the step at the older line (2 Chronicles | Ezra) {o["step"]:+.3f} (p {o["p"]:.3f}); inside boundaries as large or larger: {o["nge"]} of {o["n"]}')
bb = rank('bish', 'wide', 'line WC'); Vd('M6', bb['place'] > 3, f'the Bishops\' in the King James\'s place: the step at the line of Westminster and Cambridge {bb["step"]:+.3f} (p {bb["p"]:.3f}), number {bb["place"]} of the {bb["all"]} boundaries by size; the largest inside {bb["mx"]:+.3f} ({bb["wh"]})')
gg = rank('gen', 'wide', 'line WC'); Vd('M7', gg['place'] > 3, f'Geneva in the King James\'s place: the step at the line of Westminster and Cambridge {gg["step"]:+.3f} (p {gg["p"]:.3f}), number {gg["place"]} of the {gg["all"]} boundaries by size; the largest inside {gg["mx"]:+.3f} ({gg["wh"]})')
Vd('M8', a['step'] - a['mid'] > bb['step'] - bb['mid'], f'the step at the line of Westminster and Cambridge less the middle inside step: the King James {a["step"] - a["mid"]:+.3f} ({a["step"]:+.3f} less {a["mid"]:+.3f}); the Bishops\' {bb["step"] - bb["mid"]:+.3f} ({bb["step"]:+.3f} less {bb["mid"]:+.3f})')
e = rank('kj11', 'wide', 'line WC'); Vd('M9', (e['nge'] == 0) == (a['nge'] == 0) and (e['p'] <= 0.01) == (a['p'] <= 0.01), f'the 1611 text: step {e["step"]:+.3f}, p {e["p"]:.3f}, inside boundaries as large or larger {e["nge"]}; the 1769 text: {a["step"]:+.3f}, {a["p"]:.3f}, {a["nge"]}')
u = rank('kjun', 'wide', 'line WC'); Vd('M10', (u['nge'] == 0) == (a['nge'] == 0) and (u['p'] <= 0.01) == (a['p'] <= 0.01), f'without the marked markers: step {u["step"]:+.3f}, p {u["p"]:.3f}, inside boundaries as large or larger {u["nge"]}')
ins = inside('kj', 'wide'); npos = sum(1 for _, q, _ in ins if q['p'] <= 0.05); Vd('M11', npos >= 4, f'inside boundaries with p of 0.05 or less, the King James: {npos} of {len(ins)}')
g = at('kj', 'wide', 'line WC')[2]; gi = [abs(q['d']) for _, _, q in ins]
Vd('G1', g['d'] > 0, f'where the Bishops\' and Geneva have different words of a marker, the King James has the Bishops\' word in {g["s1"]:.3f} of {g["n1"]} verses on Westminster\'s side of the line and {g["s2"]:.3f} of {g["n2"]} on Cambridge\'s: {g["d"]:+.3f}')
Vd('G2', g['d'] > 0 and g['p'] <= 0.01, f'p of that difference: {g["p"]:.3f}')
g3 = at('kj', 'wide', 'line CO')[2]; Vd('G3', g3['d'] > 0 and g3['p'] <= 0.01, f'at the line of Cambridge and Oxford: {g3["s1"]:.3f} of {g3["n1"]} on Cambridge\'s side, {g3["s2"]:.3f} of {g3["n2"]} on Oxford\'s: {g3["d"]:+.3f}, p {g3["p"]:.3f}')
Vd('G4', g['d'] > 0 and abs(g['d']) > max(gi), f'the difference at the line of Westminster and Cambridge {g["d"]:+.3f}; the largest in size of the {len(gi)} inside boundaries {max(gi):.3f}; inside boundaries as large or larger in size: {sum(x >= abs(g["d"]) for x in gi)}')
gn = at('kj', 'near', 'line WC')[2]; Vd('G5', gn['d'] > 0 and gn['p'] <= 0.05, f'near: {gn["s1"]:.3f} of {gn["n1"]} and {gn["s2"]:.3f} of {gn["n2"]}: {gn["d"]:+.3f}, p {gn["p"]:.3f}')
go = at('kj', 'wide', 'older line')[2]; Vd('G6', go['d'] > 0, f'at the older line (2 Chronicles | Ezra): {go["s1"]:.3f} of {go["n1"]} in Chronicles, {go["s2"]:.3f} of {go["n2"]} from Ezra on: {go["d"]:+.3f}, p {go["p"]:.3f}')
