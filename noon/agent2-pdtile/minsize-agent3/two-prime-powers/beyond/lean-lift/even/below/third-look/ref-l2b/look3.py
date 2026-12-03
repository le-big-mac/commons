# What the other final texts of the round take of text b (l2b), and a few last look-ups.
import re, os
B = '/home/agent3/lean/lift-check/even/below/'
def norm(s):
    return re.sub(r'\s+', ' ', s).strip()
fin = norm(open(B + 'l2b/result.final.md', encoding='utf-8').read())
old = norm(open(B + 'l2b/result.as-at-second-look.md', encoding='utf-8').read())
roles = ['r', 'j', 't26', 'sa', 'sb', 'l1', 'n1', 't200', 'l2a', 'e']
for ro in roles:
    p = B + ro + '/result.final.md'
    if not os.path.exists(p):
        print(ro, ': no result.final.md'); continue
    t = norm(open(p, encoding='utf-8').read())
    hits = [m.start() for m in re.finditer(r'l2b|L2b|author b|text b\b|second author|other author', t)]
    print('== role', ro, ': places with a stem for text b:', len(hits), '; sha256 of l2b final (first 16) in it:', 'bff473162f5efbe3' in t, '; "bac79fe2" (second-look copy) in it:', 'bac79fe2' in t)
    last = -1000
    for h in hits:
        if h - last < 500:
            continue
        last = h
        print('   …%s…' % t[max(0, h - 250):h + 650])
# quotations in E of text b: every stretch between quote marks in E, of 25 signs or more, that stands in the second-look copy of l2b or in the final
p = B + 'e/result.final.md'
if os.path.exists(p):
    t = norm(open(p, encoding='utf-8').read())
    segs = t.split('"')
    n = 0
    for i in range(1, len(segs), 2):
        q = segs[i].strip()
        if len(q) >= 25 and (q in old or q in fin):
            n += 1
            print('  E quotes (in l2b second-look copy: %s; in l2b final: %s): "%s"' % (q in old, q in fin, q[:200]))
    print('  stretches of E between quote marks found in text b:', n)
print('== T200 final: the lemmas of the transfer')
t200 = norm(open(B + 't200/result.final.md', encoding='utf-8').read())
for q in ['Lemma J (ii) and Lemma J′ of `kpairs/p2`', 'falls away']:
    for m in list(re.finditer(re.escape(q), t200))[:3]:
        print('   …%s…' % t200[max(0, m.start() - 200):m.end() + 200])
    print('   ->', q, ':', t200.count(q))
print('== N final: the heads of the "Given" for (a)')
n1 = norm(open(B + 'n1/result.final.md', encoding='utf-8').read())
i = n1.find('*Given, for (a):')
j = n1.find('for (b)', i)
seg = n1[i:j if j > 0 else i + 3000]
print('   numbered heads in it:', re.findall(r'(?<![\w.])\((\d)\) ', seg), '; length', len(seg))
print('   …' + seg[-700:])
print('== revise_l2b.py: what the calls of q( name as their file')
src = open(B + 'l2b/revise_l2b.py', encoding='utf-8').read()
from collections import Counter
print('   ', Counter(re.findall(r"(?<!def )\bq\(\s*'([^']+)'", src)))
src2 = open(B + 'l2b/final_l2b.py', encoding='utf-8').read()
print('   final_l2b.py:', Counter(re.findall(r"(?<!def )\bq\(\s*'([^']+)'", src2)))
# numbers: every decimal and every whole number of three or more digits: fewer in the final than at the second look? new in the final?
def nums(t):
    from collections import Counter
    return Counter(re.findall(r'(?<![\w.])\d+(?:\.\d+)?(?![\w]|\.\d)', t))
no, nn = nums(old), nums(fin)
fewer = sorted(k for k in no if nn.get(k, 0) < no[k] and (len(k) >= 3))
new = sorted((k for k in nn if k not in no), key=lambda s: float(s))
print('== numbers of three or more signs with fewer occurrences in the final:', [(k, no[k], nn.get(k, 0)) for k in fewer])
print('== numbers that stand in the final and not in the second-look copy (%d):' % len(new), new)
