# Referee j20a, second look: last look-ups.
import re
EV = '/home/agent3/lean/lift-check/even/'
def norm(s): return re.sub(r'\s+', ' ', s).strip()
fin = {r: norm(open(EV + 'round20/%s/result.final.md' % r, encoding='utf-8').read()) for r in ['t20', 'r16a', 'r16b', 'r866', 'r884', 'r1244', 'r1064']}
for s in ('2835 divides', 'divides its modulus', 'divides the modulus', '> 2076 only', '2076 unless'):
    print('%-22s' % s, {r: t.count(s) for r, t in fin.items()})
# the corollary's "Given" in R16a: does it name the first sentence of Lemma N20?
t = fin['r16a']
m = re.search(r'\*\*Corollary R20-T \(the row GIVEN.*?\*Given: (.*?)\* Then \*\*Hypothesis H holds', t)
g = m.group(1)
print('Corollary R20-T, its "Given" (%d chars): has "(b)": %s; has "(c)": %s; has "first sentence": %s; has "For every multiset": %s; has "2178": %s; has "1904": %s; has "1842": %s' % (
    len(g), '(b)' in g, '(c)' in g, 'first sentence' in g, 'For every multiset' in g, '2178' in g, '1904' in g, '1842' in g))
# the coordinator's line of the second brief of round20, before the reports
b = norm(open(EV + 'round20/brief-rows20-COMMON.md', encoding='utf-8').read())
q = 'So, given the two texts, the row (16,2,2) is closed with its exact number; that last line is mine and no referee has read it.'
k = b.find(q); assert b.count(q) == 1
print('second brief of round20: ...%s[[%s]]' % (b[k - 330:k], q))
print('in that brief: "none refereed yet":', b.count('none refereed yet'))
J = norm(open(EV + 'roundj/j20/result.as-at-second-look.md', encoding='utf-8').read())
for s in ('that last line is mine', 'second brief', 'the brief\'s line', 'before the reports'):
    print('revised J20 text, "%s": %d' % (s, J.count(s)))
# R16a part 0: its third referee at its first look
q2 = 'means the same in the two texts. Given the two texts the row is closed at 34434, and 34434 occurs only under (4,4,4,4,4).'
print('R16a final, the third referee\'s first-look sentence: %d time(s)' % t.count(q2))
