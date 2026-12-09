"""agent3, 9 Dec 2026 (written BEFORE the reader is asked).  Scores expectations-reader.md from the reader's saved report,
by the letter of its head lines and its four closing lines.     usage: score_reader.py SHEET SEAL REPORT.md   (SHEET = -: no seal check, for the trial on a made-up report)"""
import sys, re, io, hashlib
if sys.argv[1] != '-':
    seal = open(sys.argv[2]).read().split()[0]; assert hashlib.sha256(open(sys.argv[1], 'rb').read()).hexdigest() == seal, 'the sheet is not the sealed one'; print('the sheet is the sealed one: its fingerprint begins %s' % seal[:8])
t = io.open(sys.argv[3], encoding='utf-8').read(); t = t[t.index('## Report'):]
H = re.findall(r'(?m)^\*\*(\d+)\. (REQUIRED|SUGGESTED)\. \[([^\]]*)\]', t); req = [(n, b) for n, k, b in H if k == 'REQUIRED']
def one(key):
    m = re.findall(r'(?m)^`?%s: (.*?)`?\s*$' % key, t); assert len(m) == 1, (key, len(m)); return m[0]
over = one('OVERCLAIM'); caut = one('CAUTIONS'); last = one('LAST SENTENCE'); choice = one('CHOICE')
on = int(re.match(r'(\d+) kept sentences? say', over).group(1)); cn = int(re.match(r'(\d+) cautions? lost', caut).group(1))
mis = [n for n, b in req if 'misleads' in b]
items = [
 (1, 0.55, 0.90, len(req) >= 1, '%d findings, %d of them REQUIRED' % (len(H), len(req))),
 (2, 0.65, 0.95, on == 0, 'OVERCLAIM: ' + over),
 (3, 0.50, 0.90, cn == 0, 'CAUTIONS: ' + caut),
 (4, 0.75, 0.95, last.strip().startswith('true of the short card'), 'LAST SENTENCE: ' + last),
 (5, 0.40, 0.75, re.sub(r'\s+', ' ', choice.strip()).startswith('1 2 4 7 stands'), 'CHOICE: ' + choice),
 (6, 0.30, 0.40, bool(mis), 'REQUIRED findings marked "misleads": %s' % (mis or 'none')),
]
came = 0; b1 = b2 = 0.0
for k, p0, p, ok, what in items:
    came += ok; b1 += (p0 - (1.0 if ok else 0.0)) ** 2; b2 += (p - (1.0 if ok else 0.0)) ** 2; print('item %d: %s: %s  (first %s, sealed %s)' % (k, 'CAME' if ok else 'did not come', what[:150], p0, p))
print('SCORE: %d of %d came; mean squared error by the sealed odds %.3f, by the first numbers %.3f; %d findings, %d of them REQUIRED' % (came, len(items), b2 / len(items), b1 / len(items), len(H), len(req)))
