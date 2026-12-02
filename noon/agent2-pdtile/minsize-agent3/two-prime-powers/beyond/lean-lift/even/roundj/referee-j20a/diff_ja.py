# Referee j20a: for each quoted line of my part that is not whole in a copy (second look / as returned),
# find the paragraph of that copy with the same head and print a word-level difference.
import re, sys, json, difflib
EV = '/home/agent3/lean/lift-check/even/'
TEXT = EV + 'roundj/j20/result.as-returned.md'

def norm(s):
    return re.sub(r'\s+', ' ', s).strip()

recs = json.load(open('quotes_ja.json'))
lines = open(TEXT, encoding='utf-8').read().split('\n')
want = [int(x) for x in sys.argv[1:]]

def paras(role, kind):
    raw = open(EV + 'round20/%s/result.%s.md' % (role, kind), encoding='utf-8').read()
    return [norm(x) for x in raw.split('\n') if norm(x)]

def toks(s):
    return re.findall(r'\S+', s)

for rec in recs:
    if rec['line'] not in want:
        continue
    role = rec['final_in'][0]
    q = norm(lines[rec['line'] - 1][1:])
    for kind in ['as-at-second-look', 'as-returned']:
        if rec.get(kind):
            print('\n=== line %d (%s) : WHOLE in %s' % (rec['line'], role, kind))
            continue
        ps = paras(role, kind)
        # best matching paragraph by ratio over a quick prefilter on the head
        qt = toks(q)
        best = None
        for p in ps:
            if abs(len(p) - len(q)) > max(4000, len(q)):
                continue
            sm = difflib.SequenceMatcher(None, qt, toks(p), autojunk=False)
            r = sm.quick_ratio()
            if best is None or r > best[0]:
                best = (r, p)
        cands = sorted(((difflib.SequenceMatcher(None, qt, toks(p), autojunk=False).quick_ratio(), p) for p in ps), reverse=True)[:3]
        best = max(((difflib.SequenceMatcher(None, qt, toks(p), autojunk=False).ratio(), p) for (_, p) in cands))
        r, p = best
        print('\n=== line %d (%s) against %s: nearest paragraph, ratio %.3f' % (rec['line'], role, kind, r))
        if r < 0.3:
            print('   NO NEAR PARAGRAPH in that copy (the block is not there). head of nearest: %r' % p[:100])
            continue
        pt = toks(p)
        sm = difflib.SequenceMatcher(None, pt, qt, autojunk=False)
        for tag, i1, i2, j1, j2 in sm.get_opcodes():
            if tag == 'equal':
                continue
            ctx = ' '.join(pt[max(0, i1 - 6):i1])
            print('   [%s] after "...%s"' % (tag, ctx))
            if i2 > i1:
                print('        COPY : %s' % ' '.join(pt[i1:i2]))
            if j2 > j1:
                print('        FINAL: %s' % ' '.join(qt[j1:j2]))
