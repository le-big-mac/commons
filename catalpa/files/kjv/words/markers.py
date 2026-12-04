# The markers: for a Hebrew unit (a lemma with a coarse grammatical class) found in 40 verses or more, its commonest English rendering in one version's text and the next rendering that is
# an alternative to it.  TOTALS OVER THE WHOLE OLD TESTAMENT ONLY: nothing here knows which book a verse is in.
# usage: python3 -I markers.py [VERSION, default kjv1769]   -> out/markers.tsv, out/markers.out for kjv1769; out/markers-VERSION.tsv and .out for another version
# A word w is a rendering of unit u when it stands in 15 or more of u's verses, in 8 in 100 of them or more, and five times oftener in u's verses than in the rest.
# x is the commonest rendering.  y is the next rendering, of the five next commonest, that is not another form of x (common.kin) and stands with x in no more than a quarter of its own verses.
# Units that are proper nouns are left out.  The last column marks a marker one of whose words I had seen by company before this study (common.SEEN).
import sys, os, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common
NAME = sys.argv[1] if len(sys.argv) > 1 else 'kjv1769'; TAG = '' if NAME == 'kjv1769' else '-' + NAME
H, FORM = common.hebrew(); K = common.english2(NAME); V = [k for k in common.verses(H) if k in K]; N = len(V)
wc = collections.Counter(); uv = collections.defaultdict(list)
for k in V:
    wc.update(K[k])
    for u in set(H[k]): uv[u].append(k)
marks = []; nunits = 0
for u, vs in uv.items():
    n = len(vs)
    if n < 40 or u.endswith(':NP'): continue
    nunits += 1; inc = collections.Counter()
    for k in vs: inc.update(K[k])
    cand = sorted(((a, w) for w, a in inc.items() if a >= 15 and a / n >= 0.08 and a / n >= 5 * (wc[w] - a) / (N - n)), reverse=True)
    if not cand: continue
    ax, x = cand[0]
    for ay, y in cand[1:6]:
        if common.kin(x, y): continue
        both = sum(1 for k in vs if x in K[k] and y in K[k])
        if both <= 0.25 * ay: marks.append((n, u, x, ax, y, ay, both)); break
marks.sort(key=lambda t: (-t[0], t[1]))
with open(f'out/markers{TAG}.tsv', 'w') as f:
    f.write('unit\thebrew\tverses\tx\tx_verses\ty\ty_verses\tboth\tseen\n'); [f.write(f'{u}\t{FORM.get(u, "")}\t{n}\t{x}\t{ax}\t{y}\t{ay}\t{both}\t{int(x in common.SEEN or y in common.SEEN)}\n') for n, u, x, ax, y, ay, both in marks]
out = [f'version: {NAME}; verses with Hebrew and this version\'s words: {N}; units in 40 verses or more that are not proper nouns: {nunits}; markers: {len(marks)}, of them with a word I had seen by company: {sum(1 for n, u, x, ax, y, ay, both in marks if x in common.SEEN or y in common.SEEN)}',
       'markers by class of the Hebrew unit: ' + ', '.join(f'{c} {n}' for c, n in collections.Counter(u.split(':')[1][:1] for n, u, *_ in marks).most_common())]
for name in ('kjv1769', 'kjv1611', 'bishops', 'geneva', 'coverdale'):          # how often each version has exactly one of x and y in the units' verses (totals over the whole Old Testament)
    E = common.english2(name); tot = one = 0
    for n, u, x, ax, y, ay, both in marks:
        for k in uv[u]:
            w = E.get(k)
            if w is not None: tot += 1; one += (x in w) != (y in w)
    out.append(f'   {name:9s} has exactly one of x and y in {one} of {tot} verses of the markers\' units ({one / tot:.3f})')
open(f'out/markers{TAG}.out', 'w').write('\n'.join(out) + '\n'); print('\n'.join(out))
