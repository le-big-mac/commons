# Looks up, in the sources that the text names, (1) every quoted string of the added or changed sentences,
# (2) the passages on which the new brackets of the "Given" of Theorem N rest.
import re, sys
E = '/home/agent3/lean/lift-check/even/'
B = E + 'below/'
SRC = {
    'n1a-1': B + 'report-referee-n1a.md', 'n1b-1': B + 'report-referee-n1b.md',
    'n1a-2': B + 'report-referee-n1a-2.md', 'n1b-2': B + 'report-referee-n1b-2.md',
    'sb': B + 'sb/result.final.md', 'sa': B + 'sa/result.final.md', 'p2': E + 'kpairs/p2/result.final.md',
    'plan': B + 'plan-tail/plan-tail.md', 'refcheck_b': B + 'referee-n1a/refcheck_b.out',
    'old-n1': B + 'n1/result.as-at-second-look.md', 'returned-n1': B + 'n1/result.as-returned.md',
}
def flat(s):
    return re.sub(r'\s+', ' ', s)
TXT = {}
for k, p in SRC.items():
    try:
        TXT[k] = flat(open(p, encoding='utf-8').read())
    except OSError as e:
        print('cannot open', k, p, e)
        TXT[k] = ''
def norm(s):
    # the text writes d\* and ν\* where the sources may write d* ; quotation marks of both kinds
    return s.replace('\\*', '*').replace('“', '"').replace('”', '"').replace('‘', "'").replace('’', "'")
for k in TXT:
    TXT[k] = norm(TXT[k])

plus = []
for ln in open(B + 'third-look/changes-n1.sentences.diff', encoding='utf-8'):
    if ln.startswith('+') and not ln.startswith('+++'):
        plus.append(ln[1:].rstrip('\n'))
print('lines with +:', len(plus))
whole = norm(flat(' '.join(plus)))
# quoted strings: between straight double quotes; candidates of at least 8 characters
cands = []
for ln in plus:
    s = norm(ln)
    parts = s.split('"')
    # odd-numbered parts are inside quotes if the quotes pair up within the line; take every part as a candidate
    for i, part in enumerate(parts):
        t = part.strip()
        if len(t) >= 8:
            cands.append((i % 2, t))
print('candidates (every stretch between two quotation marks, inside or outside):', len(cands))
found = 0
for inside, t in cands:
    hits = {k: TXT[k].count(t) for k in TXT if t in TXT[k]}
    if inside:
        if hits:
            found += 1
            print('  QUOTE found  %-60s %s' % (t[:60] + ('…' if len(t) > 60 else ''), hits))
        else:
            print('  QUOTE NOT FOUND AS IT STANDS: [%s]' % t[:300])
print('inside-quote candidates found in some source:', found)

def show(key, pat, width=700, maxn=6, before=0):
    t = TXT[key]
    n = 0
    for m in re.finditer(pat, t):
        n += 1
        if n > maxn:
            break
        a = max(0, m.start() - before)
        print('  [%s @%d] %s' % (key, m.start(), t[a:m.start() + width]))
    print('  (%s: %d matches of %r)' % (key, len(re.findall(pat, t)), pat))

print('\n--- sb: Lemma 2 (statement, Given)'); show('sb', r'\*\*Lemma 2 ', 2600, 1)
print('\n--- sb: Lemma 3 (statement, Given)'); show('sb', r'\*\*Lemma 3 ', 3200, 1)
print('\n--- sb: the event of P2'); show('sb', r'[Tt]he event of P2', 260, 3, 200)
print('\n--- sb: E7'); show('sb', r'E7', 220, 12, 160)
print('\n--- sb: T5'); show('sb', r'\(T5\)', 200, 8, 160)
print('\n--- sb: half of'); show('sb', r'half of', 160, 6, 260)
print('\n--- sb: rad\\('); show('sb', r'rad\(', 120, 6, 80)
print('\n--- sb: E = max'); show('sb', r'E = max', 140, 6, 80)
print('\n--- sb: \\(1\\.2\\)'); show('sb', r'\(1\.2\)', 200, 8, 200)
print('\n--- p2: ε :='); show('p2', r'ε := 2\^\(−\(p−2\)\)', 80, 3, 400)
print('\n--- sa: Proposition A7 (statement with (0))'); show('sa', r'\*\*Proposition A7', 1500, 1)
print('\n--- refcheck_b: e-03'); show('refcheck_b', r'3\.\d\d\de-03', 40, 20, 120)
print('\n--- n1a-1: floating point'); show('n1a-1', r'All by programs of my own', 120, 3, 60)
print('\n--- n1b-1: opposite cell values'); show('n1b-1', r'opposite cell values', 60, 3, 400)
print('\n--- n1b-1: in every case counted'); show('n1b-1', r'in every case', 100, 4, 300)
