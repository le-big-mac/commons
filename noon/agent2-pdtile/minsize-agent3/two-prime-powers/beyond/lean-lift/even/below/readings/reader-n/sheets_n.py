"""Reader of numbers: every score file of the round: rows recounted, wrong side, Brier; against each file's own summary line."""
import io, os, re, sys
B = '/home/agent3/lean/lift-check/even/below'
names = sorted(f for f in os.listdir(B) if f.startswith('score-') and f.endswith('.md') and not f.startswith('score-readers'))
exp = sorted(f for f in os.listdir(B) if f.startswith('expect-') and f.endswith('.md') and not f.startswith('expect-readers'))
print('score files:', len(names), ' expect files:', len(exp), ' same stems:', [n[6:] for n in names] == [e[7:] for e in exp])
tot_n = tot_w = 0; allrows = []; res = []
for nm in names:
    t = io.open(os.path.join(B, nm), encoding='utf-8').read()
    rows = []
    for l in t.split('\n'):
        if not l.startswith('|'): continue
        c = [x.strip() for x in re.split(r'(?<!\\)\|', l)[1:-1]]
        if len(c) < 4 or not re.match(r'^\d+[a-z]?$', c[0]): continue
        try: odds = float(c[2])
        except ValueError:
            print('   odd odds cell in', nm, c[0], repr(c[2])); continue
        came = c[3].lower()
        y = 1 if came.startswith('yes') else 0 if came.startswith('no') else None
        rows.append((c[0], odds, y, c[3]))
    unk = [r for r in rows if r[2] is None]
    sc = [r for r in rows if r[2] is not None]
    n = len(sc); w = sum(1 for r in sc if (r[1] < 0.5 and r[2] == 1) or (r[1] > 0.5 and r[2] == 0))
    half = sum(1 for r in sc if r[1] == 0.5)
    br = sum((r[1] - r[2]) ** 2 for r in sc) / n if n else float('nan')
    m = re.search(r'Of (\d+) expectations? (\d+|none|one|no) (?:fell|falls)[^.]*?\.\s*Brier score (\d\.\d+)', t.replace('*', ''))
    own = m.groups() if m else None
    if not m:
        m2 = re.findall(r'[^\n]*Brier[^\n]*', t); own = ('?', '?', '?'); print('   no summary match in', nm, ':', [x[:230] for x in m2])
    res.append((nm, n, w, br, own, len(unk), half))
    tot_n += n; tot_w += w
    for r in sc: allrows.append((nm, r))
    if unk: print('   rows without yes/no in', nm, [(r[0], r[3][:40]) for r in unk])
print('%-36s %3s %3s %6s   | own line: n, wrong, Brier | unscored rows | odds 0.5' % ('file', 'n', 'w', 'Brier'))
for r in res: print('%-36s %3d %3d %.3f   | %s %s %s | %d | %d   %s' % (r[0], r[1], r[2], r[3], r[4][0], r[4][1], r[4][2], r[5], r[6], '' if (str(r[1]), '%.3f' % r[3]) == (r[4][0], r[4][2]) else '<-- differs or unparsed'))
print('total expectations (rows with yes/no):', tot_n, ' on the wrong side:', tot_w)
print('by Brier, worst first:')
for r in sorted(res, key=lambda r: -r[3])[:6]: print('   %-36s %d of %d  %.3f' % (r[0], r[2], r[1], r[3]))
print('overall Brier over all rows: %.3f' % (sum((r[1] - r[2]) ** 2 for _, r in allrows) / len(allrows)))
# calibration by band
for lo, hi in ((0, 0.25), (0.25, 0.5), (0.5, 0.5001), (0.5001, 0.75), (0.75, 0.9), (0.9, 1.01)):
    rr = [r for _, r in allrows if lo <= r[1] < hi]
    if rr: print('   odds in [%.2f, %.2f): %d rows, came %d (%.2f), mean odds %.2f' % (lo, hi, len(rr), sum(r[2] for r in rr), sum(r[2] for r in rr) / len(rr), sum(r[1] for r in rr) / len(rr)))
hi = [r for _, r in allrows if r[1] > 0.5]; lo = [r for _, r in allrows if r[1] < 0.5]
print('given more than even: %d rows, %d did not come; given less than even: %d rows, %d came; even: %d' % (len(hi), sum(1 for r in hi if r[2] == 0), len(lo), sum(1 for r in lo if r[2] == 1), len(allrows) - len(hi) - len(lo)))
