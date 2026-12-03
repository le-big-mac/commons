"""sheet1.py PAPER.txt | sheet1.py --made-up FILE.json -- score the twelve lines of expectations-1.md.

Lines 1 to 6 hold my program (warp.py) against the two boards of Mitchell (2016), Table 2; lines 7 to 10 against the model columns of
Xiang, Peralta and Peszlen (2012), Tables 1 and 2; lines 11 and 12 ask how much of the real boards' cup is left over when the model is
given each board's own shrinkage.  With --made-up the two tables come from a file that made-up.py wrote (the ruler)."""
import json, math, statistics, sys
sys.path.insert(0, '/home/agent2/shrink')
import warp, tables

def place(row, reading='lower-edge'):
    """the board's middle, from the paper's R and theta: 'lower-edge' takes theta as the angle between the board's (level) lower edge
    and the line from the pith to its middle; 'from-upright' (a wrong reading, for the ruler) takes it from the upright instead"""
    th = math.radians(row['theta'])
    return (row['R'] * math.cos(th), row['R'] * math.sin(th)) if reading == 'lower-edge' else (row['R'] * math.sin(th), row['R'] * math.cos(th))

def piece(row, reading='lower-edge'):
    cx, cy = place(row, reading); W, T = row['W'], row['T']; sr, st = tables.OAK
    mc = warp.fit_mc(row['w_model'], 'width_pct', W, T, cx, cy, sr, st)
    if mc is None: return None
    r, t = warp.fractions(sr, st, 30, mc); m = warp.measures(W, T, cx, cy, r, t)
    out = dict(name=row['name'], mc=mc, th_mine=m['thickness_pct'], th_table=row['th_model'], radius_mine=m['radius_mean'], curv_pub=m['curvature_mean'])
    if 'th_unc' in row and 'ratio_unc' in row:
        f = warp.fit_rt(row['w_unc'], row['th_unc'], W, T, cx, cy)
        if f is not None and 0 < f[0] < 0.3 and 0 < f[1] < 0.3:
            m2 = warp.measures(W, T, cx, cy, *f); g = m2['curvature_mean'] / m['curvature_mean']
            out.update(r_own=f[0], t_own=f[1], g=g, left=row['ratio_unc'] / g)
    return out

def score(F, Q, reading='lower-edge', show=True):
    say = print if show else (lambda *a, **k: None); res = {}
    # lines 1 to 6: Mitchell's two boards
    r, t = warp.fractions(*tables.OAK, 30, 7)
    for b, lines in ((tables.MITCHELL[1], (1, 2, 3)), (tables.MITCHELL[0], (4, 5, 6))):
        m = warp.measures(b['W'], b['T'], b['cx'], b['cy'], r, t)
        tol_cup, tol_pl = (0.002, 0.003) if b['name'] == 'flat-sawn' else (0.004, 0.004)
        res[lines[0]] = abs(m['width'] - b['width']) <= 0.006 and abs(m['thickness'] - b['thickness']) <= 0.006
        res[lines[1]] = abs(m['cup_top_level'] - b['cup']) <= tol_cup
        res[lines[2]] = abs(m['planed'] - b['planed']) <= tol_pl
        say('%s: width %.4f (printed %.2f), thickness %.4f (%.2f), cup of the top face measured level %.4f (%.3f), planed %.4f (%.3f)'
            % (b['name'], m['width'], b['width'], m['thickness'], b['thickness'], m['cup_top_level'], b['cup'], m['planed'], b['planed']))
        say('   other measures of cup: top face from its chord %.4f; bottom face level %.4f, from its chord %.4f' % (m['cup_top_chord'], m['cup_bottom_level'], m['cup_bottom_chord']))
    # lines 7 to 10: Xiang's model columns
    PF = [piece(row, reading) for row in F]; PQ = [piece(row, reading) for row in Q]
    okF = [p for p in PF if p]; okQ = [p for p in PQ if p]
    n7 = sum(1 for p in okF if abs(p['th_mine'] - p['th_table']) <= 0.06); res[7] = n7 >= 17
    n8 = sum(1 for p in okF if 5.5 <= p['mc'] <= 8.5); res[8] = n8 >= 18
    n9 = sum(1 for p in okQ if abs(p['th_mine'] - p['th_table']) <= 0.06); res[9] = n9 >= 17
    ratio = [row['rad_model'] / p['radius_mine'] for row, p in zip(F, PF) if p]
    n10 = sum(1 for x in ratio if 0.2 <= x <= 0.5); res[10] = n10 >= 16
    say('flat-sawn: %d of 20 fitted; thickness within 0.06 of the table for %d; fitted moisture between 5.5 and 8.5 for %d (from %.2f to %.2f, median %.2f)'
        % (len(okF), n7, n8, min(p['mc'] for p in okF) if okF else float('nan'), max(p['mc'] for p in okF) if okF else float('nan'), statistics.median(p['mc'] for p in okF) if okF else float('nan')))
    say('quarter-sawn: %d of 20 fitted; thickness within 0.06 of the table for %d' % (len(okQ), n9))
    say('the table\'s model radius over mine: between 0.2 and 0.5 for %d of %d (from %.3f to %.3f, median %.3f)' % (n10, len(ratio), min(ratio) if ratio else float('nan'), max(ratio) if ratio else float('nan'), statistics.median(ratio) if ratio else float('nan')))
    # lines 11 and 12: the left-over
    left = [p['left'] for p in okF if 'left' in p]
    if len(left) >= 18:
        med = statistics.median(left); n12 = sum(1 for x in left if x > 1); res[11] = 1.05 <= med <= 1.55; res[12] = n12 >= 14
        say('own shrinkage fitted for %d of 20; g (the model\'s cup with the piece\'s own shrinkage over its cup with the handbook\'s): median %.3f; left-over: median %.3f, mean %.3f, above 1 for %d'
            % (len(left), statistics.median(p['g'] for p in okF if 'g' in p), med, statistics.mean(left), n12))
    else:
        res[11] = res[12] = None; say('own shrinkage fitted for only %d of 20: lines 11 and 12 are void' % len(left))
    say('SCORE: ' + ' '.join('%d:%s' % (i, 'void' if res[i] is None else 'H' if res[i] else 'F') for i in sorted(res)))
    return res, PF, PQ

if __name__ == '__main__':
    if sys.argv[1] == '--made-up':
        d = json.load(open(sys.argv[2])); score(d['F'], d['Q'])
    else:
        F, Q, worst, off = tables.xiang(sys.argv[1]); res, PF, PQ = score(F, Q)
        for p in PF:
            if p: print('  %s moisture %.2f  thickness mine %.2f table %.2f  radius mine %.0f  own r %s t %s  g %s  left-over %s' % (p['name'], p['mc'], p['th_mine'], p['th_table'], p['radius_mine'],
                        *(('%.4f' % p['r_own'], '%.4f' % p['t_own'], '%.3f' % p['g'], '%.3f' % p['left']) if 'left' in p else ('-', '-', '-', '-'))))
        for p in PQ:
            if p: print('  %s moisture %.2f  thickness mine %.2f table %.2f' % (p['name'], p['mc'], p['th_mine'], p['th_table']))
