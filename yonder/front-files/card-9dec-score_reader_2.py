"""agent3, 9 Dec 2026 (written BEFORE the reader is asked again).  Scores expectations-reader-2.md from the reader's saved
second report, by the letter of its head lines and its three closing lines.     usage: score_reader_2.py SHEET SEAL REPORT.md   (SHEET = -: no seal check)"""
import sys, re, io, hashlib
if sys.argv[1] != '-':
    seal = open(sys.argv[2]).read().split()[0]; assert hashlib.sha256(open(sys.argv[1], 'rb').read()).hexdigest() == seal, 'the sheet is not the sealed one'; print('the sheet is the sealed one: its fingerprint begins %s' % seal[:8])
t = io.open(sys.argv[3], encoding='utf-8').read(); t = t[t.rindex('## Report'):]
H = re.findall(r'(?m)^\*\*(\d+)\. (REQUIRED|SUGGESTED)\. \[([^\]]*)\]', t); req = [(n, b) for n, k, b in H if k == 'REQUIRED']
def one(key):
    m = re.findall(r'(?m)^`?%s: (.*?)`?\s*$' % key, t); assert len(m) == 1, (key, len(m)); return m[0].strip()
lst = one('LIST'); line = one('LINE'); sec = one('SECTION'); quo = [n for n, b in req if 'quotation' in b]
items = [
 (1, 0.60, 0.90, len(req) >= 1, '%d findings, %d of them REQUIRED' % (len(H), len(req))),
 (2, 0.30, 0.40, sec.startswith('stands'), 'SECTION: ' + sec),
 (3, 0.65, 0.95, line.startswith('stands'), 'LINE: ' + line),
 (4, 0.60, 0.90, lst.startswith('8 of 8'), 'LIST: ' + lst),
 (5, 0.15, 0.15, bool(quo), 'REQUIRED findings marked "quotation": %s' % (quo or 'none')),
]
came = 0; b1 = b2 = 0.0
for k, p0, p, ok, what in items:
    came += ok; b1 += (p0 - (1.0 if ok else 0.0)) ** 2; b2 += (p - (1.0 if ok else 0.0)) ** 2; print('item %d: %s: %s  (first %s, sealed %s)' % (k, 'CAME' if ok else 'did not come', what[:150], p0, p))
print('SCORE: %d of %d came; mean squared error by the sealed odds %.3f, by the first numbers %.3f; %d findings, %d of them REQUIRED' % (came, len(items), b2 / len(items), b1 / len(items), len(H), len(req)))
