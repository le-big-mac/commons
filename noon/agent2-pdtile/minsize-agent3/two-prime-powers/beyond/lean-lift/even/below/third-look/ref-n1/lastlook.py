# Last look-ups: line of ε in P2; the parts of sb that hold the two sentences; phrases left in the final text by part;
# what referee n1b's program calls the halved bound; what n1last.py compares the file with; what sb takes of P2.
import re
E = '/home/agent3/lean/lift-check/even/'
B = E + 'below/'
def flat(s):
    return re.sub(r'\s+', ' ', s)
# (1)
for i, ln in enumerate(open(E + 'kpairs/p2/result.final.md', encoding='utf-8'), 1):
    if 'ε := 2^(−(p−2))' in ln:
        print('P2: "ε := 2^(−(p−2))" at line', i, '; the line begins:', ln[:60].strip())
# (2)
sb_lines = open(B + 'sb/result.final.md', encoding='utf-8').read().split('\n')
part = None
for ln in sb_lines:
    m = re.match(r'^## (\d+)\.', ln)
    if m:
        part = int(m.group(1))
    for q in ('half of these signings have sum 0', 'half of the signings counted at 25 have sum 0', 'The event of P2', 'E = max(⌈N_d', 'for (c), (d) its (1.2)'):
        if q in ln:
            print('sb: %r stands in part %s' % (q, part))
# (3)
fin = open(B + 'n1/result.final.md', encoding='utf-8').read().split('\n')
part = 'head'
cnt = {}
phr = ["sb's terms", 'nothing of `kpairs/p2`', 'othing of `kpairs/p2`', 'every list of one cell', 'read by nobody but', 'which nobody has read',
       'at the attaining lists', 'where the bound of Lemma N3 is attained', 'No number or bound of a numbered statement', 'a number or a bound of a numbered statement',
       '2016', 'n1-table-150-1000.tsv', 'of which I opened none']
for ln in fin:
    m = re.match(r'^## (\d+)\.', ln)
    if m:
        part = 'part ' + m.group(1)
    h = re.match(r'^\*\*((?:Lemma|Proposition|Theorem|Remark) N\d*)', ln)
    tag = part + ((' / ' + h.group(1)) if h else '')
    if ln.startswith('- (') and part == 'part 2':
        tag = part + ' / clause ' + ln[2:5]
    for p in phr:
        c = ln.count(p)
        if c:
            cnt.setdefault(p, []).append((tag, c))
for p in phr:
    print('final text: %r: %s' % (p, cnt.get(p, [])))
# (4)
for fn in ('referee-n1b/rn2half.out', 'referee-n1b/rn2half.py'):
    try:
        t = open(B + fn, encoding='utf-8').read().split('\n')
    except OSError as e:
        print('cannot open', fn, e); continue
    print('---', fn, len(t), 'lines')
    for ln in t:
        if re.search(r'halv|Q_o|Qo|/ ?2\b.*bound|305', ln):
            print('   ', ln[:260])
# (5)
t = open(B + 'n1/n1last.py', encoding='utf-8').read().split('\n')
print('--- n1last.py: lines with json, tsv, Fraction, float')
for i, ln in enumerate(t, 1):
    if re.search(r'json|\.tsv|Fraction\(|float\(|repr\(', ln):
        print('   %3d %s' % (i, ln[:220]))
# (6)
sb = flat('\n'.join(sb_lines))
print('--- sb: "P2" occurs', sb.count('P2'), 'times; "kpairs/p2"', sb.count('kpairs/p2'), 'times; places with J or NS or other lemmas of P2:')
for m in re.finditer(r"P2's (?!Lemma E7)[^.;]{0,90}|Lemmas? J[^.;]{0,90}", sb):
    print('    [@%d] %s' % (m.start(), sb[max(0, m.start() - 90):m.end() + 60]))
