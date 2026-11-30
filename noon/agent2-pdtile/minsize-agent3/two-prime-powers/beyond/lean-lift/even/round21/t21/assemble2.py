"""Role T21.  After the referees: puts result.md together from the revised text files (r-text-*.md); assemble.py as it was, with the second line of the block for the level of 7 changed (the third referee, change 3) and the times of the second sitting; the blocks of numbers are computed here from zq21 and
tab21 (not typed), and the lines of the test outputs are copied from the output files.
usage: assemble.py"""
import re, sys
import zq21, tab21
def st(k, Ts, Us): return '((%s1^%d); %d)' % (''.join('%d,' % t for t in Ts), k, sum(Us))
def zq_block():
    out = []
    for q in (11, 13, 17, 19):
        tb = zq21.table(q); vals = sorted({t[0] for t in tb}, reverse=True)
        out.append('q = %d: structures with placements: %d; the values from the top: %s' % (q, len(tb), vals[:4]))
        for v in vals[:2]:
            seen = set()
            for t in sorted(tb, key=lambda t: (-t[0], repr(t))):
                if t[0] != v: continue
                (k, Ts, Us) = t[3]; sizes = list(Ts) + list(Us)
                key = (t[3], tuple(sorted((p, sizes[j], j < len(Ts)) for p, j in zip((3, 5, 7), t[4]) if j is not None)), t[2])
                if key in seen: continue
                seen.add(key)
                where = ', '.join('S_%d in a %s-piece of %d' % (p, 'T' if j < len(Ts) else 'U', sizes[j]) for p, j in zip((3, 5, 7), t[4]) if j is not None) or 'no set in a piece'
                out.append('   %d = %d (P empty)%s : %s, %s' % (v, t[1], ''.join(' + %d (P = %s)' % (x, P) for P, x in t[2]), st(k, Ts, Us), where))
        lo = zq21.loose(q); (k, Ts, Us), (val, terms) = max(lo.items(), key=lambda kv: kv[1][0])
        out.append('   without "pairwise disjoint" (each pair placed alone), the largest: %s: %d = %d + %s' % (st(k, Ts, Us), val, val - sum(terms), terms))
    return '\n'.join(out)
def fmt(kv):
    (key, v) = kv
    if isinstance(key[0][0], tuple): return '(%s; %d): %d' % (' and '.join('(' + ','.join(map(str, g)) + ')' for g in key[0]), key[1], v)
    return '((%s); %d): %d' % (','.join(map(str, key[0])), key[1], v)
def tab5(): return 'twenty-one, pure powers of 5, from the top: ' + '; '.join(fmt(kv) for kv in tab21.top(tab21.T5, 4))
def tab7():
    a = 'twenty-one, level of 7, from the top: ' + '; '.join(fmt(kv) for kv in tab21.top(tab21.T7, 5))
    b = 'the largest without a single element, first level alone: ' + '; '.join(fmt(kv) for kv in tab21.top({k: v for k, v in tab21.T7_first.items() if 1 not in k[0]}, 4))
    c = 'the four structures with a further level (first level + 384): ' + '; '.join('%s + 384' % fmt((k, tab21.T7_first[k])) for k in tab21.FURTHER)
    return '\n'.join([a, b, c])
def tabq():
    out = []
    for q, T in ((11, tab21.T11), (13, tab21.T13), (17, tab21.T17), (19, tab21.T19)):
        out.append('twenty-one, level of %d, from the top: ' % q + '; '.join('((%s,1^%d); %d): %d' % (','.join(str(x) for x in k[0] if x > 1), sum(1 for x in k[0] if x == 1), k[1], v) if any(x > 1 for x in k[0]) else '((1^%d); %d): %d' % (len(k[0]), k[1], v) for k, v in tab21.top(T, 3)))
    out.append('N21 = %d + %d + %d + %d + %d + %d = %d' % (tab21.MAX5, tab21.MAX7, tab21.MAX11, tab21.MAX13, tab21.MAX17, tab21.MAX19, tab21.N21))
    return '\n'.join(out)
def rows():
    cells = []
    for s in tab21.SPLITS:
        name = str(s).replace(' ', '').replace(',)', ')')
        if s == (19, 1, 1): cells.append('**(19,1,1): the main case, 248462**'); continue
        N, II, III = tab21.row(s); cells.append('%s: %d + %d, %d' % (name, II, III, N + II + III))
    return '; '.join(cells) + '. (%d first splits, (19,1,1) among them.)' % len(tab21.SPLITS)
def lines(spec):
    name, sel = spec.split(':'); ls = open(name).read().split('\n')
    return '\n'.join(ls[int(i)] for i in sel.split(','))
text = ''.join(open(f).read().rstrip('\n') + '\n\n' for f in ('r-text-0.md', 'r-text-1.md', 'r-text-2.md', 'r-text-3.md', 'r-text-456.md'))
for key, fn in (('{{ZQ}}', zq_block), ('{{TAB5}}', tab5), ('{{TAB7}}', tab7), ('{{TABQ}}', tabq), ('{{ROWS}}', rows)):
    if key in text: text = text.replace(key, fn())
text = re.sub(r'\{\{LINES ([^}]+)\}\}', lambda m: lines(m.group(1)), text)
import os, time, glob
first = min(os.path.getmtime(f) for f in glob.glob("*"))
text = text.replace("{{TIMES2}}", "Times by command for the second sitting (UTC, 30 November 2026): its first file (`over21.py`) was written at %s; this text was put together at %s." % (time.strftime("%H:%M", time.gmtime(os.path.getmtime("over21.py"))), time.strftime("%H:%M", time.gmtime())))
assert "{{" not in text, re.findall(r"\{\{[^}]*\}\}", text)
open('result.md', 'w').write(text.rstrip('\n') + '\n')
print('result.md written: %d characters, %d lines' % (len(text), text.count('\n')))
