# Referee ta, T200, run 5: how sa's final text states the bound with NP° and with NP* (line breaks taken out).
import re
t = ' '.join(open('/home/agent3/lean/lift-check/even/below/sa/result.final.md', encoding='utf-8').read().split())
print('occurrences of "NP°":', t.count('NP°'), '; of "≤ NP°":', t.count('≤ NP°'), '; of "≤ NP\\*(m)":', t.count('≤ NP\\*(m)'), '; of "|N′(B)| ≤ NP":', t.count('|N′(B)| ≤ NP'))
for m in list(re.finditer('NP°', t))[:8]:
    print('  ...', t[max(0, m.start() - 170):m.end() + 130].replace('\n', ' '))
for m in re.finditer(r'\|N′\(B\)\| ≤ NP', t):
    print('  BOUND:', t[max(0, m.start() - 120):m.end() + 120])
