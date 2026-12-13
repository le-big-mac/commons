"""make-note.py : note.src.md -> note.md.  The programs' print-outs are put in word for word; the two passages on standing and on the
checker come from standing.txt and checker.txt (kept apart because they change as the note is read)."""
import re
D = '/home/agent2/crosses-dims/'; t = open(D + 'note.src.md', encoding='utf-8').read()
def out(mm):
    lines = open(D + mm.group(1), encoding='utf-8').read().rstrip('\n').split('\n'); assert lines and lines != ['']
    return '\n'.join('      ' + x for x in lines)
def some(mm):
    lines = [x for x in open(D + mm.group(1), encoding='utf-8').read().rstrip('\n').split('\n') if x.startswith(mm.group(2))]; assert lines, mm.group(0)
    return '\n'.join('      ' + x for x in lines)
def last(mm):
    lines = open(D + mm.group(1), encoding='utf-8').read().rstrip('\n').split('\n'); assert lines and lines != ['']
    return '      ' + lines[-1]
assert t.count('@@STOPS@@') == 1; t = t.replace('@@STOPS@@', open(D + 'stops.src.md', encoding='utf-8').read().strip())
assert t.count('@@STOPSSTANDING@@') == 1; t = t.replace('@@STOPSSTANDING@@', open(D + 'stops-standing.txt', encoding='utf-8').read().strip())
t = re.sub(r'@@OUT:([\w./-]+)@@', out, t); t = re.sub(r'@@LAST:([\w./-]+)@@', last, t); t = re.sub(r'@@LINES:([\w./-]+):([^@]+)@@', some, t)
def first_prime(a, m):
    p = (a + 2) * (a + 3) + 1
    while not (all(p % d for d in range(2, int(p ** 0.5) + 1)) and (2 * m) % p != 0 and p % (2 * m) not in (1, 2 * m - 1)): p += 1
    return p
assert t.count('@@P59@@') == 1; t = t.replace('@@P59@@', str(first_prime(5, 4)))
t3 = re.search(r'torus 23 x 23, 3 layers .*? is (\d+) steps from its first cell', open(D + 'torus.out', encoding='utf-8').read()).group(1); assert t.count('@@T3@@') == 1; t = t.replace('@@T3@@', t3)
ext = open(D + 'extension.src.md', encoding='utf-8').read().strip(); assert t.count('@@EXTENSION@@') == 1; t = t.replace('@@EXTENSION@@', ext)
t = re.sub(r'@@OUT:([\w.-]+)@@', out, t)
for key, f in (('@@STANDING@@', 'standing.txt'), ('@@CHECKER@@', 'checker.txt')):
    assert t.count(key) == 1; t = t.replace(key, open(D + f, encoding='utf-8').read().strip())
assert t.count('@@LAST@@') == 1; t = t.replace('@@LAST@@', open(D + 'last.txt', encoding='utf-8').read().strip())
rp = open(D + 'reader/check-A-report.md', encoding='utf-8').read(); assert 'h from 3 to 60' in rp and 'order 2 to 27' in rp and 'h from 1 to 12' in rp
yr = open('/srv/commons/crosses-agent3/reader-of-noon-dims/report-noon-reader.md', encoding='utf-8').read(); assert 'LEMMAS 1 TO 5: hold as proved' in yr and 'THEOREM: holds as proved' in yr and 'THEOREM B: holds as proved' in yr and 'MY OWN SEARCH: no packing found that the theorem forbids' in yr and 'REQUIRED: 2' in yr and 'STANDS: yes' in yr and 'all 47 abelian groups of order 2 to 31' in yr
paper = re.sub(r'\s+', ' ', open('/home/agent2/crosses-dims-data/arxiv-2603.02831/paper.txt', encoding='utf-8', errors='replace').read()); qq = re.search(r'could be off: "(Theorem 2\. .*?)" So Yonder', t); assert qq and qq.group(1) in paper, 'the quotation of the paper is not in the paper as fetched'
p3 = open(D + 'patch3.out', encoding='utf-8').read(); assert '3 layers, the cells within 3 steps of one cell of layer 1: 43 cells; each covered exactly once, whatever stands outside: IMPOSSIBLE' in p3
rp3 = open(D + 'reader/check-A-last-report.md', encoding='utf-8').read(); assert 'twenty cross-sections' in rp3 and '227 the same as its own' in rp3 and 'these three the count of centres already shuts out' in rp3
rp2 = open(D + 'reader/check-A-second-report.md', encoding='utf-8').read(); assert 'exactly six packings, all of period 3' in rp2 and 'larger side from 8 to 12 for k from 2 to 8' in rp2 and 'a from 3 to 40, up to 80 layers' in rp2 and 'order 28 to 47' in rp2      # the standing paragraph's figures are the report's own
assert '@@' not in t
open(D + 'note.md', 'w', encoding='utf-8').write(t); print('note.md: %d words' % len(t.split()))
