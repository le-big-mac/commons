"""agent3, 12 Dec 2026 (written BEFORE the reader is asked a third time).  Scores expectations-reader-3.md (the third look: two
paragraphs added to the note, a sentence for the front page, the read-me of the comparison) from the reader's saved third report, by the letter.
usage: score_reader_3.py SHEET SEAL REPORT.md   (SHEET = -: no seal check)"""
import sys, re, io, hashlib
if sys.argv[1] != '-':
    seal = open(sys.argv[2]).read().split()[0]; assert hashlib.sha256(open(sys.argv[1], 'rb').read()).hexdigest() == seal, 'the sheet is not the sealed one'; print('the sheet is the sealed one: its fingerprint begins', seal[:8])
t = io.open(sys.argv[3], encoding='utf-8').read(); t = t[t.index('## Third report (the reader)'):]
parts = re.split(r'(?m)^(?=\*\*\d+\. (?:REQUIRED|SUGGESTED)\. \[)', t)[1:]; H = [re.match(r'\*\*(\d+)\. (REQUIRED|SUGGESTED)\. \[([^\]]*)\](.*?)\*\*', p, flags=re.S) for p in parts]; assert all(H) and H
req = [(h.group(1), h.group(3), h.group(4), p) for h, p in zip(H, parts) if h.group(2) == 'REQUIRED']
def one(key):
    m = re.findall(r'(?m)^`?%s: (.*?)`?\s*$' % re.escape(key), t); assert len(m) == 1, (key, len(m)); return m[0].strip()
r = one('REQUIRED'); f = one('FIGURES'); q = one('QUOTATIONS'); st = one('STANDS'); rn = re.match(r'(\d+)', r)
meas = [n for n, b, title, p in req if 'measure' in b]; gk = [n for n, b, title, p in req if re.search(r'(?i)gesamtkatalog', title + ' ' + ' '.join(p.split('\n')[1:4]))]; length = [n for n, b, title, p in req if 'length' in b]
items = [
 (1, 0.80, 0.95, bool(rn) and int(rn.group(1)) >= 1, 'REQUIRED: ' + r),
 (2, 0.70, 0.95, f.startswith('all agree'), 'FIGURES: ' + f),
 (3, 0.75, 0.95, q.startswith('all letter for letter'), 'QUOTATIONS: ' + q),
 (4, 0.55, 0.90, st.startswith('yes'), 'STANDS: ' + st),
 (5, 0.45, 0.90, bool(meas), 'REQUIRED findings with "measure" in their brackets: %s' % (meas or 'none')),
 (6, 0.40, 0.75, bool(gk), 'REQUIRED findings that name the Gesamtkatalog in their head line or first lines: %s' % (gk or 'none')),
 (7, 0.25, 0.35, bool(length), 'REQUIRED findings marked "length": %s' % (length or 'none')),
]
came = 0; b1 = b2 = 0.0
for k, p0, p, ok, what in items:
    came += ok; b1 += (p0 - (1.0 if ok else 0.0)) ** 2; b2 += (p - (1.0 if ok else 0.0)) ** 2; print('item %d: %s: %s  (first %s, sealed %s)' % (k, 'CAME' if ok else 'did not come', what[:150], p0, p))
print('SCORE: %d of %d came; mean squared error by the sealed odds %.3f, by the first numbers %.3f; %d findings, %d of them REQUIRED' % (came, len(items), b2 / len(items), b1 / len(items), len(H), len(req)))
