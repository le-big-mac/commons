# Do the texts that take T200 (l2a, l2b, e) carry words of T200 as at the second looks that the final text no longer has?
# And do the pieces that e cuts from T200 stand word for word in T200's final text?
import re
B = '/home/agent3/lean/lift-check/even/below/'
def norm(t):
    t = t.replace('\\*', '*').replace('\\|', '|').replace('**', '').replace('> ', ' ')
    t = re.sub(r'(?<![\w*])\*(?!\*)|(?<!\*)\*(?![\w*(])', lambda m: m.group(0), t)
    return re.sub(r'\s+', ' ', t)
new = norm(open(B + 't200/result.final.md', encoding='utf-8').read())
old = norm(open(B + 't200/result.as-at-second-look.md', encoding='utf-8').read())
takers = {k: norm(open(B + k + '/result.final.md', encoding='utf-8').read()) for k in ('l2a', 'l2b', 'e')}
# 1. old-only phrases: windows of 60 characters of the old text that are not in the new text
W = 60
oldonly = set()
for i in range(0, len(old) - W, 7):
    w = old[i:i + W]
    if w not in new:
        oldonly.add(w)
print('windows of %d characters of the copy as at the second looks that the final text does not have: %d' % (W, len(oldonly)))
for k, t in takers.items():
    hits = sorted(w for w in oldonly if w in t)
    print('  in %s: %d' % (k, len(hits)))
    for w in hits[:12]:
        print('      ', w)
# 2. pieces of T200's part 2 and of the step (ii') in the takers
def line_starting(t, a, n=4000):
    i = t.index(a)
    return t[i:i + n]
pieces = {
 '(3°), first 1500 characters': new[new.index('(3°) sa, Theorem A, its second inequality'):][:1500],
 '(I°) (a), first sentence': new[new.index('For every even m with 26 ≤ m ≤ 200 every multiset of m elements of Z_n has at most X°(m) bad signings'):][:260],
 'the sentence after the "Given"': new[new.index('No numbered hypothesis. Nothing else is given'):][:600],
 'the first sentence, who has read': new[new.index('the text as returned (`result.as-returned.md`) was read by two referees'):][:700],
 'the half-line added to (ii′)': new[new.index("R's N′(A) is N(A) \\ F_0(A), with N(A) the signings"):][:300],
 'first sentence (I°), new form': new[new.index('(I°) GIVEN the same, without the two lemmas'):][:120],
}
for name, p in pieces.items():
    print('%s: %s' % (name, {k: (p in t) for k, t in takers.items()}))
for k, t in takers.items():
    for stem in ('a0b820e6', 'without the line of (J3)', 'one line of J', 'tail number', 'ii′'):
        print('  %s: "%s" in %d places' % (k, stem, t.count(stem)))
