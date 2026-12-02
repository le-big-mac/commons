import os, re
from collections import defaultdict
U = '/home/agent3/lean/lift-check/even/round24b/u22'
text = open(os.path.join(U, 'result.as-returned.md'), encoding='utf-8').read().split('\n')
fences = [i for i, l in enumerate(text) if l.strip() == '```']
blocks = [text[fences[k] + 1:fences[k + 1]] for k in range(0, len(fences), 2)]
rl = open(os.path.join(U, 'recount.out')).read().split('\n')
rl = [l for l in rl if l]
print('RECOUNT: the text block equals the last', len(blocks[2]), 'lines of recount.out, character by character:', blocks[2] == rl[-len(blocks[2]):], '; lines before them in the file:', len(rl) - len(blocks[2]))
label = {}
for l in blocks[0]:
    for m in re.finditer(r'([a-z0-9]+(?:-[a-z]+)?(?:-\d+)?) \(v(\d)\)', l): label[m.group(1)] = int(m.group(2))
FOUR = ['(10, 4, 4, 2, 2)', '(10, 6, 2, 2, 2)', '(12, 4, 2, 2, 2)', '(14, 2, 2, 2, 2)']
agg = defaultdict(lambda: defaultdict(int)); mx = defaultdict(lambda: defaultdict(int))
def val(s, key):
    for l in s.split('\n'):
        if l.startswith('  ' + key + ': '):
            return int(l[len(key) + 4:].split()[0])
    return None
per = []
for name in sorted(label):
    s = open(os.path.join(U, name + '.out')).read(); v = label[name]
    for L in FOUR:
        for key, tag in (('heavy %s: multisets' % L, 'n'), ('heavy %s: multisets with Exc not empty' % L, 'nexc')):
            x = val(s, key)
            if x: agg[(v, L)][tag] += x; agg[('all', L)][tag] += x
        for key, tag in (('four lists: largest |Exc| met under %s' % L, 'maxExc'), ("four lists: largest |N'| + |Exc| met under %s" % L, 'maxSum'),
                         ("Fact T'': largest number of signings bad at 5^i e'' and not at 5^i, under %s" % L, 'maxT2')):
            x = val(s, key)
            if x is not None: mx[(v, L)][tag] = max(mx[(v, L)][tag], x); mx[('all', L)][tag] = max(mx[('all', L)][tag], x)
    for key, tag in (('lists with a class of ten: signings of Exc outside P5', 'exc_outside_P5_ten'),
                     ('lists with a class of ten or twelve: signings of Exc outside P5', 'exc_outside_P5_ten_or_twelve'),
                     ('lists with a class of ten or twelve: signings bad above level i and at no power of 5 (|sum| asserted)', 'above_level_i'),
                     ('multisets with signings of kind 17 (structures of 17 and 7 asserted)', 'kind17_structures'),
                     ('not heavy: multisets', 'not_heavy'), ('not heavy: multisets with Exc not empty', 'not_heavy_exc')):
        x = val(s, key)
        if x: agg[(v, 'misc')][tag] += x; agg[('all', 'misc')][tag] += x
    # kinds outside P5 in this run
    out5 = 0; kk = {}
    for m in re.finditer(r"^    (\(\((.*)\), (\d+)\)): (\d+)   e\.g\.", s, re.M):
        kk[m.group(1)] = int(m.group(4))
        if not m.group(2).startswith('(5,),'): out5 += int(m.group(4))
    e14 = val(s, 'heavy (14, 2, 2, 2, 2): multisets with Exc not empty') or 0
    per.append((name, v, e14, out5, (val(s, 'lists with a class of ten: signings of Exc outside P5') or 0) + (val(s, 'lists with a class of ten or twelve: signings of Exc outside P5') or 0),
                val(s, 'not heavy: multisets with Exc not empty') or 0, kk))
for L in FOUR:
    for v in (1, 2, 3, 4, 'all'):
        print('list %s, version %s: multisets %d, with Exc not empty %d; largest |Exc| %s, largest |N\'|+|Exc| %s, largest T\'\' count %s' % (
            L, v, agg[(v, L)]['n'], agg[(v, L)]['nexc'], mx[(v, L)].get('maxExc'), mx[(v, L)].get('maxSum'), mx[(v, L)].get('maxT2')))
for v in (1, 2, 3, 4, 'all'): print('version', v, dict(agg[(v, 'misc')]))
print("runs with a multiset under (14,2,2,2,2) whose Exc is not empty: name, version, such multisets, signings of kinds without a pure power of 5, of them counted under a class of ten/twelve, not-heavy multisets with Exc, kinds")
for p in per:
    if p[2]: print('  ', p[0], 'v%d' % p[1], p[2], p[3], p[4], p[5], {k: x for k, x in p[6].items() if not k.startswith('(((5,),')})
