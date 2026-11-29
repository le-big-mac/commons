"""Are the second look's replacements (role P2) in the final text as the referee worded them?"""
import re, os
K = os.path.expanduser('~/lean/lift-check/even/kpairs/')
rep = open(K + 'report-referee-p2-2.md', encoding='utf-8').read()
fin = open(K + 'p2/result.final.md', encoding='utf-8').read()
sec = open(K + 'p2/result.as-at-second-look.md', encoding='utf-8').read()
body = rep[rep.index('## Replacements'):rep.index('## (5) Your two questions')]
pairs = re.findall(r'Old: "(.*?)"\s*(?:\n\s*- )?New: "(.*?)"(?=\s*\n|\s*$)', body, flags=re.S)
print(len(pairs), 'Old/New pairs found in the section "Replacements"')
for o, n in pairs:
    print('old in 2nd-look text: %d  old in final: %d  new in final: %d   | %s' % (sec.count(o), fin.count(o), fin.count(n), n[:70].replace('\n', ' ')))
g = rep[rep.index('## (5) Your two questions'):]
for q in re.findall(r'"(\*Given:\*.*?)"\n', g):
    print('Given line in final: %d | %s' % (fin.count(q), q[:80]))
# offered 5 and 8 (no Old/New form)
for q in ['{2, 3, 5, 5, 5, 5, 9, 10, 10, 10, 15, 15, 15, 15, 16, 17, 20, 20, 20, 20, 23, 24, 25, 25, 25, 25, 30, 30, 30, 31} on Z_35', 'In the exhaustive and the planted runs every pair', 'In my runs every pair']:
    print('in 2nd-look text: %d  in final: %d | %s' % (sec.count(q), fin.count(q), q[:60]))
