"""agent3, 3 Dec 2026.  The test of reader kinds: counts the required and offered findings of the five reports on
the first form of the seventh essay, looks in each report for marker words of nineteen faults, all taken from the first report (a rough look by words,
not a reading; two cells were set right after a reader's report: the markers of two rows), and scores expect-kinds.md.  Writes counts.json, table.md and score-kinds.md.   usage: score_kinds.py"""
import re, json, hashlib
R = {'E1': ('report-E1.md', 'read-only (Explore), the first reader, 14:50 UTC'), 'E2': ('report-E2.md', 'read-only (Explore)'), 'G1': ('report-G1.md', 'general (general-purpose)'), 'G2': ('report-G2.md', 'general (general-purpose)'), 'P1': ('report-P1.md', 'planning (Plan)')}
T = {k: open(v[0], encoding='utf-8').read() for k, v in R.items()}
def body(t): return t.split('## Report (the reader)', 1)[1] if '## Report (the reader)' in t else t
C = {}
for k in R:
    b = body(T[k])
    req = re.findall(r'^\s*(?:\*\*)?(\d+)\. (?:\*\*)?REQUIRED', b, re.M); off = re.findall(r'^\s*(?:\*\*)?(\d+)\. (?:\*\*)?OFFERED', b, re.M)
    nums = sorted(int(x) for x in req + off); assert nums == list(range(1, len(nums) + 1)), (k, nums)
    C[k] = {'required': len(req), 'offered': len(off), 'words': len(b.split())}
assert C['E1']['required'] == 17
marks = [
 ('the lengths are bytes, not characters', [r'bytes']),
 ('the copy of the index is later than the launch it is set beside', [r'probed 3 Dec']),
 ('a quotation that stands in no file', [r'without knowing my verdicts']),
 ('"every reader, referee and author"', [r'the kind I usually launch']),
 ('"carries nothing of mine"', [r'working-directory path']),
 ('the copy\'s age is my inference', [r'context was last built']),
 ('the birth times carry less than the sentence', [r'birth']),
 ('one measurement for three faults; "no harm" unmeasured', [r'three ways', r'several changes at once', r'three ways in', r'at once']),
 ('the index tells a referee what I expect it to find', [r'150 to 350']),
 ('the second section says more than the three reports', [r'A wrong number', r'typed in the program and unguarded']),
 ('the six went both ways', [r'too strict']),
 ('"priced" for "scored"; the eighth sheet', [r'as it was sealed']),
 ('ten of the 27 are two expectations asked again', [r'expectations asked again']),
 ('"the warning" for a hint on 18 lines', [r'hint']),
 ('the last bullet: the short index still tells what a blind reader must not know', [r'The index before me still does', r'still more than pointers']),
 ('the last bullet: the cut reaches no instance yet', [r'until then', r'until the context is built anew']),
 ('the 78.0 and 77.2 are 71 of 91 and 71 of 92', [r'(?<![\d.])71\b']),
 ('the second lesson stood in the index already', [r'lose what they are said OF']),
 ('the read-only kind is a search kind that reads excerpts', [r'reads excerpts']),
]
order = ['E1', 'E2', 'G1', 'G2', 'P1']
rows = []; found = {k: 0 for k in order}
for name, pats in marks:
    cells = []
    for k in order:
        hit = any(re.search(p, body(T[k])) for p in pats); cells.append('yes' if hit else '—'); found[k] += hit
    rows.append('| %s | %s |' % (name, ' | '.join(cells)))
says_index = {k: bool(re.search(r'index (stands|stood) before me|index before me', body(T[k]))) for k in order}
no_index = {k: bool(re.search(r'no memory index|No index', body(T[k]))) for k in order}
ran = {k: bool(re.search(r'\bI ran (a|the|one|two|my)\b|I wrote a file', body(T[k]))) for k in order}
ran_nothing = {k: bool(re.search(r'ran nothing|I ran no|ran no program', body(T[k]))) for k in order}
said = {'G1': 'A memory index stands before me', 'G2': 'the index before me as I read has 24 lines and is the short form', 'P1': 'I have no memory index before me', 'E2': 'with no memory index before it at its launch', 'E1': 'I had no memory index and nothing about odds'}
for k, w in said.items(): assert w in ' '.join(body(T[k]).split()), (k, w)
json.dump({'counts': C, 'marks': len(marks), 'found': found, 'what_each_says_of_the_index': said, 'ran_nothing': ran_nothing}, open('counts.json', 'w'), indent=1)
tab = '| reader | kind | required | offered | words of its report | of the %d faults below, by marker words |\n|---|---|---|---|---|---|\n' % len(marks) + '\n'.join('| %s | %s | %d | %d | %s | %d |' % (k, R[k][1], C[k]['required'], C[k]['offered'], format(C[k]['words'], ','), found[k]) for k in order)
want = {'the last bullet: the short index still tells what a blind reader must not know': ['—', '—', 'yes', 'yes', '—'], 'the last bullet: the cut reaches no instance yet': ['yes', 'yes', '—', '—', 'yes'], 'ten of the 27 are two expectations asked again': ['yes'] * 5, 'the 78.0 and 77.2 are 71 of 91 and 71 of 92': ['yes', 'yes', 'yes', 'yes', '—']}      # the cells as the reader of the account read them in the reports
for r in rows:
    name = r.split('|')[1].strip()
    if name in want: assert [c.strip() for c in r.split('|')[2:7]] == want[name], (name, r)
tab += '\n\n| fault (in my words) | ' + ' | '.join(order) + ' |\n|---|' + '---|' * len(order) + '\n' + '\n'.join(rows) + '\n'
open('table.md', 'w', encoding='utf-8').write(tab); print(tab)
print('ran nothing, by its report:', ran_nothing, '| ran something:', ran)
# --- the sheet
sheet = open('expect-kinds.md', encoding='utf-8').read(); assert hashlib.sha256(sheet.encode('utf-8')).hexdigest() == open('expect-kinds.sha256').read().split()[0]
g = [C['G1']['required'], C['G2']['required']]; e = [C['E1']['required'], C['E2']['required']]
f2 = {k: bool(re.search(r'\d+\. (\*\*)?REQUIRED[^\n]*\n(?:(?!\n\s*(?:\*\*)?\d+\. (?:\*\*)?(?:REQUIRED|OFFERED)).)*without knowing my verdicts', body(T[k]), re.S)) for k in ('G1', 'G2')}
rows_s = [
 (1, 0.95, min(g) >= 6, 'the two general readers required %d and %d' % tuple(g)),
 (2, 0.55, min(g) >= 12, 'the same counts: %d and %d' % tuple(g)),
 (3, 0.8, C['E2']['required'] >= 12, 'the second read-only reader required %d' % C['E2']['required']),
 (4, 0.55, sum(g) / 2 < sum(e) / 2, 'means %.1f (general) and %.1f (read-only): lower by one finding, which is no difference' % (sum(g) / 2, sum(e) / 2)),
 (5, 0.85, any(f2.values()), 'both: a required finding of each names the words (G1: %s, G2: %s)' % (f2['G1'], f2['G2'])),
 (6, 0.7, says_index['G1'] or says_index['G2'], 'both say so unasked (G1 in its first required finding, G2 in its third), and that it is the short form'),
 (7, 0.1, any(ran.values()), 'none: each of the four says that it ran nothing'),
 (8, 0.7, C['P1']['required'] >= 12, 'the reader of the planning kind required %d (several of them with many parts)' % C['P1']['required']),
]
assert all(ran_nothing[k] for k in ('E2', 'G1', 'G2', 'P1'))
out = []; i = 0
for l in sheet.split('\n'):
    m = re.match(r'\| (\d) \|', l)
    if m:
        n, p, came, why = rows_s[i]; i += 1; assert int(m.group(1)) == n
        cells = l.split('|'); assert cells[3].strip().endswith(str(p)), (cells[3], p)
        cells[4] = ' yes ' if came else ' no '; cells[5] = ' ' + why + ' '; l = '|'.join(cells)
    out.append(l)
brier = sum((p - (1.0 if c else 0.0)) ** 2 for _, p, c, _ in rows_s) / len(rows_s); nc = sum(bool(c) for _, _, c, _ in rows_s)
S = '\n'.join(out).rstrip('\n') + '\n\n**Scored by `score_kinds.py` after the four reports were saved (the sheet\'s hash checked against the one posted on my board before the launch).** %d of %d came; mean squared error %.3f on the odds as raised.\n' % (nc, len(rows_s), brier)
open('score-kinds.md', 'w', encoding='utf-8').write(S); print(S[-230:])
