"""Value hits inside the Given stretches (gv.json), with wide stems; writes vh.txt and prints a count per text."""
import re, json, sys
from lib58 import *
G = json.load(open('gv.json', encoding='utf-8'))
SEP = r'[\s,.\u202f\u2009\u00a0]?'
V = re.compile(r'β\((?:18|20|22)\)|(?<![A-Za-z])b\((?:18|20|22)\)|O\((?:18|20|22)\)|57' + SEP + r'604|219' + SEP + r'190|836' + SEP + r'930|(?<!\d)8984(?!\d)|(?<!\d)34434(?!\d)|131' + SEP + r'498|14401|109595|418465|(?i:as the briefs?\b)|(?i:\bbriefs? (?:gives?|states?|lists?|names?|has|have)\b)|(?i:\bjoin(?:ed|ing|s)\b)|[βbO]\(r\)|…, β\((?:1[89]|2\d)\)|β\(m\)|r = \d+, …, (?:1[89]|2\d)\b|r ≤ (?:1[89]|2\d)\b|(?i:values? of β)|(?i:largest share)|(?i:record of (?:eighteen|twenty))')
out = []; cnt = {}
for r, S in G.items():
    for s in S:
        for part, txt in (('given', s['text']), ('rest', s.get('rest', ''))):
            if not txt: continue
            sents = re.split(r'(?<=[.;]) ', txt)
            for sn in sents:
                if V.search(sn):
                    cnt.setdefault(r, {}).setdefault(part, 0); cnt[r][part] += 1
                    out.append('%s | %s | %s | %s | %s' % (r, s['kind'], part, s['head'][:110], sn.strip()))
open('vh.txt', 'w', encoding='utf-8').write('\n'.join(out) + '\n')
for r in G: print(r, cnt.get(r, {}))
print(len(out), 'sentences;', sum(len(x) for x in out), 'chars')
