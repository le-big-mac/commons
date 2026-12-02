"""second1.py: point 1 of the second look.  Takes every Old/New pair out of the saved report with a parser of my
own, makes them on the four files as first read, makes the coordinator's two own changes, and compares with the
files as they now stand.  Also holds the Old stretches of the saved report against the lists that I wrote into
oldcheck.py and oldcheck2.py before I wrote the report.  Reads only; prints."""
import re, difflib, ast
R = '/home/agent3/pq2/rule-drafts/round-sec46/'
FILES = {'S': 'section-46.draft.md', 'P': 'pieces46.md', 'I': 'index-line46.txt', 'O': 'owner-note46.txt'}
first = {k: open(R + 'as-first-read/' + f, encoding='utf-8').read() for k, f in FILES.items()}
now = {k: open(R + f, encoding='utf-8').read() for k, f in FILES.items()}
rep = open(R + 'report-reader.md', encoding='utf-8').read()
k0 = rep.find('## Findings, gravest first'); k1 = rep.find('## Draft for')
print('report: findings part found:', k0 >= 0 and k1 > k0)
body = rep[k0:k1]
pairs = re.findall(r'(?m)^Old(?: \(([SPIO])\))?: ``(.+?)``\nNew: ``(.+?)``$', body, flags=re.S)
print('pairs parsed from the saved report:', len(pairs), ' labelled:', sum(1 for p in pairs if p[0]))
exp = dict(first); made = 0; trouble = 0
for lab, old, new in pairs:
    where = [lab] if lab else [k for k in 'SPIO' if first[k].count(old) >= 1]
    if not where: print('  NOT FOUND in any first-read file:', old[:70]); trouble += 1
    for k in where:
        c = exp[k].count(old)
        if c != 1: print('  count %d in %s for: %s' % (c, k, old[:70])); trouble += 1
        exp[k] = exp[k].replace(old, new); made += 1
print('replacements made:', made, ' troubles:', trouble)
# the coordinator's own change 1
c1 = exp['S'].count('(1 at even odds)'); exp['S'] = exp['S'].replace('(1 at even odds)', '(one at even odds)')
print('own change 1: "(1 at even odds)" stood', c1, 'time(s) before; now stands', now['S'].count('(1 at even odds)'), '; "(one at even odds)" now', now['S'].count('(one at even odds)'))
# own change 2: the mark moved; compare with the mark taken out, and say where it stands
print('mark @@READ46@@: first-read count', first['S'].count('@@READ46@@'), ' now count', now['S'].count('@@READ46@@'))
paras = now['S'].split('\n\n')
print('paragraphs now:', len(paras), ' paragraph(s) that are the mark alone:', [i for i, p in enumerate(paras) if p.strip() == '@@READ46@@'])
def strip_mark(t): return re.sub(r'\n\n@@READ46@@\n\n', '\n\n', t).replace('@@READ46@@', '')
for k in 'SPIO':
    a = exp[k] if k != 'S' else strip_mark(exp[k]); b = now[k] if k != 'S' else strip_mark(now[k])
    print(FILES[k], ': expected == now:', a == b, ' (lengths %d, %d)' % (len(a), len(b)))
    if a != b:
        aw = a.split(' '); bw = b.split(' ')
        sm = difflib.SequenceMatcher(None, aw, bw, autojunk=False)
        for tag, i1, i2, j1, j2 in sm.get_opcodes():
            if tag != 'equal': print('   ', tag, '| expected:', ' '.join(aw[max(0, i1 - 6):i2 + 6])[:300], '| now:', ' '.join(bw[max(0, j1 - 6):j2 + 6])[:300])
# the Old stretches of the saved report against my own earlier lists
src = open('oldcheck.py', encoding='utf-8').read(); src2 = open('oldcheck2.py', encoding='utf-8').read()
mine = set()
for m in re.finditer(r'\(\d+, [SPIO], ("(?:[^"\\]|\\.)*")\)', src): mine.add(ast.literal_eval(m.group(1)))
for m in re.finditer(r'\([SPIO], ("(?:[^"\\]|\\.)*")\)', src2): mine.add(ast.literal_eval(m.group(1)))
olds = [p[1] for p in pairs]
cov = [o for o in olds if any(o == x or o in x or x in o for x in mine)]
print('Old stretches in the saved report:', len(olds), ' that equal, hold or lie in a stretch of my earlier lists:', len(cov))
for o in olds:
    if o not in cov: print('   not in my earlier lists:', o[:90])
