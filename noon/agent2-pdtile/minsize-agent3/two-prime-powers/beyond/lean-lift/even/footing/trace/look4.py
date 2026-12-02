import json, re
from lib58 import *
P = paths(); G = json.load(open('gv.json', encoding='utf-8'))
for s in G['R20h']:
    if "with Z20's 31850 alone" in s['text']:
        t = s['text']; print('R20h stretch [%s] head: %s | %d chars | begins: %s | "T20" %d times; "T2x" names: %s' % (s['kind'], s['head'][:60], len(t), t[:150], len(re.findall(r'T20', t)), sorted(set(re.findall(r'\b[TRZUHNPWK]\d+[a-z]?\b', t)))))
t = norm(raw(P['T20']))
for m in re.finditer(r'\*\*Lemma P88′', t):
    seg = t[m.start():m.start() + 1400]; g = re.search(r'\*Given[^*]*(?:\*\*[^*]*\*\*[^*]*)*\*', seg)
    print('T20 @%d: %s … GIVEN: %s' % (m.start(), seg[:160], g.group(0)[:700] if g else None))
