"""agent3, 4 Dec 2026.  Scores expectations-south.md by the letter, from the summaries that ../summary2.py wrote of
four fits by ../fit2.py with allsnow (December to February together; November, December, January alone) in the box
to the south.  Written before any of the fits was run.     usage: score_south.py OUT.md     (run in the folder south/)"""
import json, re, hashlib, sys
L = lambda n: json.load(open('summary-%s.json' % n)); SW, SN, SD, SJ = L('winter'), L('november'), L('m12'), L('m1'); FW = json.load(open('fit-winter.json')); C, B = '1997-2007', '2012-2022'
CAR, RBW, JUN, WBN = 'northern cardinal', 'red-bellied woodpecker', 'dark-eyed junco', 'white-breasted nuthatch'
def ev(S, b, a, c, fit='M2'):
    T = S['birds'][b][fit]['standing']; return sum(((T[str(w)] > 0) if w % 2 == 0 else (T[str(w)] < 0)) for w in range(a, c + 1))
st = lambda S, b, span, fit='M2': S['birds'][b][fit][span]['step']
snow_all = sum(s * n for s, n in zip(FW['snow_share_by_winter'], FW['checklists_by_winter']) if s is not None) / sum(n for s, n in zip(FW['snow_share_by_winter'], FW['checklists_by_winter']) if s is not None)
rows = [(1, ev(SJ, CAR, 1997, 2022) >= 20, '%d of the 26' % ev(SJ, CAR, 1997, 2022)), (2, ev(SJ, CAR, 2012, 2022) >= 9, '%d of the 11 (step %+.2f)' % (ev(SJ, CAR, 2012, 2022), st(SJ, CAR, B))),
        (3, ev(SN, CAR, 2012, 2022) >= 9, '%d of the 11 (step %+.2f)' % (ev(SN, CAR, 2012, 2022), st(SN, CAR, B))), (4, st(SN, CAR, B) > st(SJ, CAR, B), 'November %+.2f, January %+.2f (December %+.2f)' % (st(SN, CAR, B), st(SJ, CAR, B), st(SD, CAR, B))),
        (5, ev(SN, RBW, 2012, 2022) >= 9, '%d of the 11 (step %+.2f)' % (ev(SN, RBW, 2012, 2022), st(SN, RBW, B))), (6, ev(SJ, JUN, 1997, 2007) >= 8, '%d of the 11 (step %+.2f)' % (ev(SJ, JUN, 1997, 2007), st(SJ, JUN, C))),
        (7, ev(SJ, JUN, 2012, 2022) <= 4, '%d of the 11 (step %+.2f)' % (ev(SJ, JUN, 2012, 2022), st(SJ, JUN, B))), (8, st(SW, WBN, C) < 0 and st(SW, WBN, B) > 0, 'steps %+.2f and %+.2f' % (st(SW, WBN, C), st(SW, WBN, B))),
        (9, 100 * snow_all < 25, '%.1f in 100 (weighted by the winters\' checklists)' % (100 * snow_all))]
sheet = open('expectations-south.md', encoding='utf-8').read(); assert hashlib.sha256(sheet.encode('utf-8')).hexdigest() == open('seal-south.sha256').read().split()[0], 'the sheet is not the sealed one'
lines = []; i = 0; sc = []
for l in sheet.split('\n'):
    m = re.match(r'\| (\d+) \|', l)
    if m:
        n, came, why = rows[i]; i += 1; assert int(m.group(1)) == n; c = l.split('|'); p = float(c[3].split('→')[-1]); f = float(c[3].split('→')[0]); c[4] = ' yes ' if came else ' no '; c[5] = ' ' + why + ' '; l = '|'.join(c); sc.append((f, p, bool(came)))
    lines.append(l)
assert i == 9; nc = sum(c for _, _, c in sc); br = sum((p - c) ** 2 for _, p, c in sc) / len(sc); b0 = sum((f - c) ** 2 for f, _, c in sc) / len(sc)
MON = (('Nov', SN), ('Dec', SD), ('Jan', SJ)); names = list(SW['birds'])
table = '\n\n| bird | on checklists in 100 | December to February: winters on the even foot of 26 | ' + ' | '.join('%s: step 1997 to 2007, 2012 to 2022' % k for k, _ in MON) + ' |\n|---|---|---|---|---|---|\n' + '\n'.join(
    '| %s | %.1f | %d | %s |' % (b, 100 * FW['birds'][b]['checklists_with'] / FW['checklists_used'], ev(SW, b, 1997, 2022), ' | '.join('%+.2f, %+.2f' % (st(S, b, C), st(S, b, B)) for _, S in MON)) for b in names)
tail = '\n\n**Scored by `score_south.py` (written before the fits were run; the sheet checked against its sealed fingerprint).** %d of %d came; mean squared error %.3f as sealed, %.3f with the first numbers (saying one half always gives 0.250). All figures with the snow class (and "no entry"), the effort and the half-days held.' % (nc, len(sc), br, b0)
open(sys.argv[1], 'w', encoding='utf-8').write('\n'.join(lines).rstrip('\n') + tail + table + '\n'); print(tail.strip())
for n, c, why in rows: print('  %d  %-3s  %s' % (n, 'yes' if c else 'no', why))
print(table)
