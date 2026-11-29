"""agent3, 29 November 2026.  Builds kpairs/combination-pairs.md from the template: the "Given" lines of the statements
used are copied from the three texts given on the command line (as given_lines.py finds them), the table from
mine/make_table.out, the sentences on the referee from mine/status.txt and mine/checked.txt where they exist.
A line "Given" that stands in a part (i), (ii) of a statement gets that part in its label.
usage: python build_combination.py P1.md P2.md P3.md   (run in kpairs/)"""
import os, re, sys
USED = {0: ['Lemma X', 'Theorem 1', 'Corollary 2', 'Corollary 3'],
        1: ['Lemma J', 'Lemma J′', 'Lemma E7', 'Theorem 1', 'Theorem 2'],
        2: ['Lemma 1', 'Theorem 2', 'Proposition 5', 'Theorem 6']}
NAMES = ['Role P1 (`p1/result.final.md`)', 'Role P2 (`p2/result.final.md`)', 'Role P3 (`p3/result.final.md`)']
def used(k, label):
    for u in USED[k]:
        m = re.search(r'(^|\. )' + re.escape(u) + r'(?![\w′])', label)
        if m: return True
    return False
out = []; counts = []
for k, path in enumerate(sys.argv[1:4]):
    txt = open(path).read()
    head = re.split(r'\n## 2\. ', txt)[0] if '\n## 2. ' in txt else txt     # the statements' section only
    out.append('**' + NAMES[k] + '.**\n'); last = '?'; n = 0
    for line in head.split('\n'):
        m = re.match(r'\s*(?:> )?\*\*([^*]{3,90})', line)
        if m: last = m.group(1).strip()
        j = line.find('*Given')
        if j >= 0 and used(k, last):
            part = re.match(r'\s*(?:> )?\((i{1,3}|[a-d])\) ', line)
            label = last.rstrip('.') + (', part (' + part.group(1) + ')' if part else '')
            out.append('- *' + label + '.* ' + line[j:].strip() + '\n'); n += 1
    counts.append(n)
t = open('combination-pairs.template.md').read()
t = t.replace('@@GIVEN@@', '\n'.join(out).rstrip())
table = open('mine/make_table.out').read().split('\n\n')[0]
t = t.replace('@@TABLE@@', table)
for mark, f in (('@@STATUS@@', 'mine/status.txt'), ('@@CHECKED@@', 'mine/checked.txt')):
    if os.path.exists(f): t = t.replace(mark, open(f).read().strip())
open('combination-pairs.md', 'w').write(t)
print('given lines copied, by text:', counts, ' marks left:', sorted(set(re.findall(r'@@[A-Z0-9]+@@', t))))
