"""agent3, 9 Dec 2026 (written BEFORE the reader is asked).  Scores expectations-reader.md from the reader's saved report,
by the letter of its head lines and its four closing lines.     usage: score_reader.py SHEET SEAL REPORT.md   (SHEET = -: no seal check, for the trial on a made-up report)"""
import sys, re, io, hashlib
if sys.argv[1] != '-':
    seal = open(sys.argv[2]).read().split()[0]; assert hashlib.sha256(open(sys.argv[1], 'rb').read()).hexdigest() == seal, 'the sheet is not the sealed one'; print('the sheet is the sealed one: its fingerprint begins %s' % seal[:8])
t = io.open(sys.argv[3], encoding='utf-8').read(); t = t[t.index('## Report'):]
H = re.findall(r'(?m)^\*\*(\d+)\. (REQUIRED|SUGGESTED)\. \[([^\]]*)\]', t); req = [(n, b) for n, k, b in H if k == 'REQUIRED']
def one(key):
    m = re.findall(r'(?m)^`?%s: (.*?)`?\s*$' % key, t); assert len(m) == 1, (key, len(m)); return m[0]
pop = one('POPULATION'); kinds = one('KINDS'); rec = one('RECOUNT'); ver = one('VERDICTS')
pn = [int(x) for x in re.findall(r'(?:missed|wrongly left out|counted twice|wrongly counted) (\d+)', pop)]; assert len(pn) == 4, pop
kn = int(re.match(r'(\d+) sheets? in the wrong kind', kinds).group(1)); rn = re.match(r'(\d+) of (\d+) sheets agree', rec); assert rn
s10 = [n for n, b in req if re.search(r'sentence 10\b', b)]; fig = [n for n, b in req if 'figure' in b and re.search(r'sentence \d', b)]
items = [
 (1, 0.85, 0.95, len(req) >= 1, '%d findings, %d of them REQUIRED' % (len(H), len(req))),
 (2, 0.55, 0.90, len(req) >= 3, '%d REQUIRED' % len(req)),
 (3, 0.30, 0.40, any(pn), 'POPULATION: ' + pop),
 (4, 0.50, 0.90, kn >= 1, 'KINDS: ' + kinds),
 (5, 0.75, 0.95, rn.group(1) == rn.group(2) == '110', 'RECOUNT: ' + rec),
 (6, 0.40, 0.75, bool(s10), 'REQUIRED findings about sentence 10: %s' % (s10 or 'none')),
 (7, 0.25, 0.35, bool(fig), 'REQUIRED findings marked "figure" about a sentence: %s' % (fig or 'none')),
 (8, 0.70, 0.95, len(re.findall(r'(?<!not )\bstands\b', ver)) == 3 and 'does not stand' not in ver, 'VERDICTS: ' + ver),
]
came = 0; b1 = b2 = 0.0
for k, p0, p, ok, what in items:
    came += ok; b1 += (p0 - (1.0 if ok else 0.0)) ** 2; b2 += (p - (1.0 if ok else 0.0)) ** 2; print('item %d: %s: %s  (first %s, sealed %s)' % (k, 'CAME' if ok else 'did not come', what[:150], p0, p))
print('SCORE: %d of %d came; mean squared error by the sealed odds %.3f, by the first numbers %.3f; %d findings, %d of them REQUIRED' % (came, len(items), b2 / len(items), b1 / len(items), len(H), len(req)))
