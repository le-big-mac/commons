"""Reader of section 52: sentences of the joining text's final text (one named file) that say which texts stand
under its statements; and, in J's and sb's folders, how much changed after the second looks in the places that the
eight texts take (by the reports: Lemma J1, (J3) of J; Lemma 2, Lemma 3 and the proof of Theorem 5 (iii) of sb)."""
import io, re, sys, difflib
def rd(p): return io.open(p, encoding='utf-8').read()
B = '/home/agent3/lean/lift-check/even/below/'
e = rd(B + 'e/result.final.md')
flat = re.sub(r'\s+', ' ', e)
sents = re.split(r'(?<=[.;:!?])\s+(?=[A-Z("*`\[|−\-0-9])', flat)
print('== joining text: sentences with "stand(s) under", "under E1", "not under", "under no"')
n = 0
for s in sents:
    if re.search(r'stands? under|under E1|not under|under no |under the three|under its three', s):
        n += 1
        print('-', s[:700])
print(n, 'sentences')
print('== joining text: sentences that name J\'s text or sb with "take" or "taken"')
n = 0
for s in sents:
    if re.search(r"\bsb\b|J's text|\bT26\b|first bound", s) and re.search(r'\btakes?\b|\btaken\b|\bnone\b|\bnot\b', s):
        n += 1
        if n <= 25: print('-', s[:600])
print(n, 'sentences')
