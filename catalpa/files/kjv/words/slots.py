# The slots: every place where the Bishops' Bible and the Geneva Bible, lined up verse by verse, have one word standing for one word (b in the Bishops', g in Geneva, b not g),
# and what each target version has there: the Bishops' word, Geneva's word, or neither.
# usage: python3 -I slots.py   -> out/slots.npz (working file), out/slots.out (WHOLE-BOOK TOTALS ONLY)
# A target "has b" at a slot when that very word of the Bishops' verse is among the words the target's verse shares with the Bishops' verse in order, and "has g" likewise with Geneva.
# outcome 0: has b and not g.  1: has g and not b.  2: neither, or both.
import sys, os, difflib, collections
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common
from common import eng
H, FORM = common.hebrew(); VS = common.verses(H)
def lists(name):
    W = eng.load_usfm(common.PATH[name]) if name == 'kjv1611' else eng.load_bss(common.PATH[name]); return {k: [common.key2(x) for x in v] for k, v in W.items() if v}
B, G = lists('bishops'), lists('geneva'); TARGETS = ('kjv1769', 'kjv1611', 'coverdale'); T = {t: lists(t) for t in TARGETS}
def matched(a, b):          # the positions of b that a shares with it in order
    s = set()
    for i, j, n in difflib.SequenceMatcher(None, a, b, autojunk=False).get_matching_blocks(): s.update(range(j, j + n))
    return s
verse = []; types = []; outc = {t: [] for t in TARGETS}; tid = {}
for vi, k in enumerate(VS):
    if k not in B or k not in G: continue
    bw, gw = B[k], G[k]; sl = []
    for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, bw, gw, autojunk=False).get_opcodes():
        if tag == 'replace' and i2 - i1 == j2 - j1: sl += [(i1 + d, j1 + d) for d in range(i2 - i1)]
    if not sl: continue
    mm = {t: ((matched(T[t][k], bw), matched(T[t][k], gw)) if k in T[t] else None) for t in TARGETS}
    for i, j in sl:
        verse.append(vi); types.append(tid.setdefault((bw[i], gw[j]), len(tid)))
        for t in TARGETS:
            if mm[t] is None: outc[t].append(2); continue
            hb, hg = i in mm[t][0], j in mm[t][1]; outc[t].append(0 if hb and not hg else 1 if hg and not hb else 2)
names = [None] * len(tid)
for (b, g), i in tid.items(): names[i] = b + '/' + g
np.savez_compressed('out/slots.npz', verse=np.array(verse), type=np.array(types), names=np.array(names), **{t: np.array(outc[t], dtype=np.int8) for t in TARGETS})
cnt = collections.Counter(types); out = [f'verses: {len(VS)}; slots: {len(verse)} in {len(set(verse))} verses; kinds of slot (a Bishops\' word against a Geneva word): {len(tid)}; kinds with 40 slots or more: {sum(1 for c in cnt.values() if c >= 40)}, holding {sum(c for c in cnt.values() if c >= 40)} slots']
for t in TARGETS: o = np.array(outc[t]); out.append(f'   {t:9s} over all slots: the Bishops\' word {int((o == 0).sum())}, Geneva\'s {int((o == 1).sum())}, neither or both {int((o == 2).sum())}')
out.append('the forty commonest kinds (the Bishops\' word / Geneva\'s word, slots): ' + '; '.join(f'{names[i]} {c}' for i, c in cnt.most_common(40)))
open('out/slots.out', 'w').write('\n'.join(out) + '\n'); print('\n'.join(out))
