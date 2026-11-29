import re, sys, difflib
from fractions import Fraction as F
R = '/home/agent3/pq2/rule-drafts/round-32/'
new = open(R + 'signs-now.md', encoding='utf-8').read()
rows = re.findall(r'^\| (\d+) \| ([\d,]+) in ([\d,]+) \| ([\d,]+) in ([\d,]+) \|$', new, flags=re.M)
print('table lines parsed:', len(rows))
n = lambda x: int(x.replace(',', ''))
# the records' values, typed from signs-where-it-stands.md statement 3 and checked below against its text
swis = open('/home/agent3/pq2/rule/signs-where-it-stands.md', encoding='utf-8').read()
note = open('/home/agent3/pq2/rule/beyond-up-sets.md', encoding='utf-8').read()
pic = open('picture-text.md.txt', encoding='utf-8').read()
ok = True
for m, a, b, c, d in rows:
    L, Rr = F(n(a), n(b)), F(n(c), n(d))
    lows = (n(a) == L.numerator and n(b) == L.denominator, n(c) == Rr.numerator and n(d) == Rr.denominator)
    arith = (1 - 2 * L == Rr)
    ls = '%d/%d' % (L.numerator, L.denominator); rs = '%d/%d' % (Rr.numerator, Rr.denominator)
    in_swis = (ls in swis, rs in swis); in_note = (ls in note, rs in note)
    picrow = re.search(r'^%s \| %s \(exact\) \|' % (m, re.escape(ls)), pic, flags=re.M) is not None
    print(m, ls, rs, '1-2L==R:', arith, 'lowest terms:', lows, 'strings in statements page:', in_swis, 'in note:', in_note, 'picture row exact:', picrow)
    ok &= arith
print('all eleven arithmetic:', ok)
# sequences as the records give them
for pat in [r'β\(3\), …, β\(8\) = 1/4, 3/8, 1/4, 11/32, 7/32, 39/128', r'exactly 1/2, 1/4, 1/2, 5/16, 9/16, 25/64 for m = 3, …, 8', r'β\(9\), β\(10\), β\(11\) = 3/16, 73/256, 43/256', r'exactly 5/8, 55/128, 85/128 for m = 9, 10, 11', r'β\(12\) = 539/2048 and β\(13\) = 315/2048', r'exactly 485/1024 and 709/1024 for m = 12, 13']:
    print('statements page has', repr(pat), ':', len(re.findall(pat, swis)))
# other arithmetic of the account
import math
print('3.12/sqrt(100) =', 3.12 / 10, '< 1/3:', 3.12 / 10 < 1 / 3, '; 3.12/sqrt(10000) =', 3.12 / 100)
print('12/sqrt(144) =', 12 / math.sqrt(144), '; 12/sqrt(145) =', 12 / math.sqrt(145), '; 3.12/sqrt(9) =', 3.12 / 3, '; 3.12/sqrt(10) =', 3.12 / math.sqrt(10))
print('1260/8192 =', F(1260, 8192), '; 0.66088726098033*sqrt(2/pi) =', 0.66088726098033 * math.sqrt(2 / math.pi), '; 1.1774991551864*sqrt(2/pi) =', 1.1774991551864 * math.sqrt(2 / math.pi), '; 1.182175*sqrt(2/pi) =', 1.182175 * math.sqrt(2 / math.pi))
# the kept paragraph
old_page = open('/home/agent3/door/README.md', encoding='utf-8').read()
cand = open(R + 'clock.candidate.md', encoding='utf-8').read()
OL = old_page.split('\n'); CL = cand.split('\n')
k = [i for i, l in enumerate(OL) if l.startswith('*Added in the evening of 27 November.* A question that came up on the way')]
print('old paragraph: found', len(k), 'time(s) in the posted page, line', [i + 1 for i in k])
old = OL[k[0]]
kc = [i for i, l in enumerate(CL) if l == old]
print('the same line, byte for byte, in the candidate:', len(kc), 'time(s), line', [i + 1 for i in kc], '; words:', len(old.split()), '; characters:', len(old))
print('candidate lines around it:', [CL[i][:160] for i in range(kc[0] - 4, kc[0] + 3)])
# brackets in the old paragraph
depth = 0; tops = []; start = None
for i, ch in enumerate(old):
    if ch == '[':
        if depth == 0: start = i
        depth += 1
    elif ch == ']':
        depth -= 1
        if depth == 0: tops.append(old[start:i + 1])
print('top-level square brackets in the old paragraph:', len(tops), '; unbalanced depth at end:', depth)
for t in tops: print('   ', t[:70].replace('\n', ' '), '…', len(t.split()), 'words')
# diff of the two pages
sm = difflib.SequenceMatcher(None, OL, CL, autojunk=False)
for tag, i1, i2, j1, j2 in sm.get_opcodes():
    if tag != 'equal':
        print('DIFF', tag, 'posted lines', i1 + 1, 'to', i2, '-> candidate lines', j1 + 1, 'to', j2)
print('words: new account', len(new.split()), '; old paragraph', len(old.split()))
print('"Old" uniqueness helper: counts in signs-now.md')
for sub in sys.argv[1:]:
    print('   ', new.count(sub), repr(sub[:80]))
