# Referee j20a, second look: Remark J3 at the sources (R16a's Remark W20''' and T18's Lemma K6).
import re
EV = '/home/agent3/lean/lift-check/even/'
def norm(s): return re.sub(r'\s+', ' ', s).strip()
def load(p): return norm(open(EV + p, encoding='utf-8').read())
r16a = load('round20/r16a/result.final.md'); r16b = load('round20/r16b/result.final.md')
t18 = load('round19/t18/result.final.md'); t18r = load('round19/t18/result.as-returned.md'); t18s = load('round19/t18/result.as-at-second-look.md')
J = load('roundj/j20/result.as-at-second-look.md')
# the quoted block of W20''' in the J20 text stands in R16a
m = re.search(r'> (\*\*Remark W20‴ \(X_W = 2208.*?this text did not use it\.\))', J)
q = m.group(1)
print('Remark W20‴ as quoted in the J20 text stands in R16a\'s final text: %d time(s)' % r16a.count(q))
assert r16a.count(q) == 1
k = r16a.find(q)
print('   what follows it in R16a: ...%s...' % r16a[k + len(q):k + len(q) + 700])
# where is its proof and what does it say of "different split levels" / "both"
for s in ('Proof of Remark W20‴', 'different split levels', 'never splits', 'does not split', 'no split level', 'j_K', 'split levels of the two'):
    hits = [x.start() for x in re.finditer(re.escape(s), r16a)]
    print('\n### R16a "%s": %d place(s)' % (s, len(hits)))
    for h in hits[:4]:
        print('   ...%s[[%s]]%s...' % (r16a[max(0, h - 350):h], s, r16a[h + len(s):h + len(s) + 650]))
# T18's Lemma K6 in three copies
for name, t in (('final', t18), ('as at the second looks', t18s), ('as returned', t18r)):
    m = re.search(r'\*\*Lemma K6 \(a class of six, by its 3-split\)\.\*\*.*?(?=\*\*Lemma 666|\*\*Lemma 15s|\*\*Lemma E666|\*\*Remark)', t)
    print('\n### T18 %s: Lemma K6 statement (%d chars): %s' % (name, len(m.group(0)) if m else -1, m.group(0)[:1500] if m else 'NOT FOUND'))
for s in ('2835 divides', 'divides its modulus', 'divides the modulus', '81 divides', 'four levels of 3', '81 | n', '2835 | n', 'modulus divisible by 2835', 'multiple of 2835', 'on Z_2835 only'):
    print('%-28s R16a: %d, R16b: %d' % (s, r16a.count(s), r16b.count(s)))
