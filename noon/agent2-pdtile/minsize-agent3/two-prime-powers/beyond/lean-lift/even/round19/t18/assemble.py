"""T18: puts result.md together from the parts and the outputs (no counting; numbers are read from the outputs)."""
import re, os, glob, time, datetime
from fractions import Fraction
import tables18
def rd(f): return open(f).read()
order = sorted(tables18.ROW.items(), key=lambda kv: -kv[1])
maxrow = order[0][1]; maxtotal = maxrow + 48620
opens = [(k, v) for k, v in order if v > 8984]; closed = len(order) - len(opens)
fr = Fraction(maxtotal, 262144)
def sp(s): return str(s).replace(' ', '').replace(',)', ')')
tab = [l for l in rd('tables18.out').splitlines() if l.startswith('|')]
subs = {'@@TABLE@@': '\n'.join(tab), '@@MAXROW@@': str(maxrow), '@@MAXTOTAL@@': str(maxtotal), '@@FRACTION@@': '%d/%d' % (fr.numerator, fr.denominator),
        '@@CLOSED@@': str(closed), '@@NOPEN@@': str(len(opens)), '@@OPENLIST@@': ', '.join('%s: %d' % (sp(k), v) for k, v in opens)}
# the search summary
lines = []; bysplit = {}
for f in sorted(glob.glob('r1-*.out') + glob.glob('r2-*.out') + glob.glob('r3-*.out')):
    lines.append(f + ':')
    for l in rd(f).splitlines():
        if l.startswith('M 18'): lines.append('  ' + l)
        m = re.match(r'\s+Z_(\d+): (\d+) \(exact recount (\d+)\).*classes mod 3 (\(.*\))', l)
        if m:
            lines.append('  Z_%s: %s (exact recount %s), classes modulo 3 %s' % m.groups())
            assert m.group(2) == m.group(3)
            s = m.group(4); bysplit[s] = max(bysplit.get(s, 0), int(m.group(3)))
        if l.startswith('RECORD') or 'INCONSISTENT' in l or 'DIFFERENT' in l: lines.append('  ' + l)
open('search-summary.txt', 'w').write('\n'.join(lines) + '\n')
oth = sorted(((v, k) for k, v in bysplit.items() if k != '(6, 6, 6)'), reverse=True)
subs['@@SPLITMAX@@'] = str(oth[0][0]); subs['@@SPLITMAXWHO@@'] = 'first split ' + sp(oth[0][1])
subs['@@SPLITBEST@@'] = '; '.join('%s: %d' % (sp(k), v) for k, v in sorted(bysplit.items(), key=lambda kv: -kv[1]) if k != '(6, 6, 6)')
fam = rd('fam1422-target.out'); m = re.search(r'(\d+) multisets counted; counts met \(largest first\): \[\((\d+), (\d+)\)\]', fam)
assert m and m.group(1) == m.group(3) and m.group(2) == '57594'
subs['@@FAMCOUNT@@'] = m.group(1)
first = min(os.path.getmtime(f) for f in glob.glob('*') + glob.glob('broken-first-round/*'))
subs['@@RSTART@@'] = datetime.datetime.fromtimestamp(os.path.getmtime('as-returned-parts/assemble.py'), datetime.timezone.utc).strftime('%H:%M')
subs['@@REND@@'] = datetime.datetime.now(datetime.timezone.utc).strftime('%H:%M')
LIM = {'tables18-key.txt': 1400, 'named2.out': 900, 'tables18-after.txt': 1600, 'test_rows-4.key': 700, 'test_c18-4.key': 700, 'test_pairs-1.out': 700}
def keep(name, text):
    out = []
    for l in text.rstrip('\n').splitlines():
        if name == 'tables18.out' and l.startswith('|'): continue
        out.append(l if len(l) <= LIM.get(name, 520) else l[:LIM.get(name, 520)] + ' …')
    return '```\n' + '\n'.join(out) + '\n```'
subs['@@LIFT@@'] = rd('part3-lift.md')
text = '\n\n'.join(rd(p).rstrip('\n') for p in ('part0.md', 'part1.md', 'part2.md', 'part3.md', 'part4.md', 'part5.md', 'part6.md', 'part7.md', 'part8.md')) + '\n'
for _ in range(2):
    for k, v in subs.items(): text = text.replace(k, v)
    text = re.sub(r'@@FILE:([^@]+)@@', lambda mm: keep(mm.group(1), rd(mm.group(1))), text)
assert '@@' not in text, re.findall(r'@@[^@]*@@', text)[:5]
open('result.md', 'w').write(text)
print('result.md written: %d characters, %d words' % (len(text), len(text.split())))
