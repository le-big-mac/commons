"""sheets.py: every score-*.md of round24e (not the files named score-readers*): my own count of rows, of rows that
fell on the side given less than even odds, and the Brier score, from the rows of its table; beside the file's own
bold line."""
import re, glob, os
R = '/home/agent3/lean/lift-check/even/round24e/'
for fn in sorted(glob.glob(R + 'score-*.md')) + ['/home/agent3/lean/lift-check/even/shapes/score-long.md']:
    base = os.path.basename(fn)
    if base.startswith('score-readers'): continue
    t = open(fn, encoding='utf-8').read()
    rows = []
    for l in t.split('\n'):
        c = [x.strip() for x in l.split('|')]
        if len(c) >= 6 and re.fullmatch(r'[0-9]+[a-z]?', c[1]):
            # find the odds cell (a number between 0 and 1) and the came cell
            odds = None; came = None
            for i, x in enumerate(c[2:], 2):
                if odds is None and re.fullmatch(r'0?\.\d+|0|1(\.0+)?', x):
                    odds = float(x); came = c[i + 1]; break
            rows.append((c[1], odds, came))
    n = len(rows); wrong = 0; br = 0.0; odd = []
    for it, o, cm in rows:
        if o is None: odd.append((it, o, cm)); continue
        cml = cm.lower()
        if cml.startswith('yes'): y = 1
        elif cml.startswith('no'): y = 0
        else: odd.append((it, o, cm)); continue
        br += (o - y) ** 2
        if (o < 0.5 and y == 1) or (o > 0.5 and y == 0): wrong += 1
    scored = n - len(odd)
    bold = re.findall(r'\*\*(Of [^*]*)\*\*', t.replace('\n', ' '))
    print('%-32s rows %2d scored %2d  wrong side %d  Brier %.3f %s' % (base, n, scored, wrong, br / max(1, scored), ('UNSCORED ' + str(odd)) if odd else ''))
    for b in bold: print('      file: ' + b[:230])
