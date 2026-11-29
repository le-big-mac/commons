"""Reader, second look: the remade drawing against the new data.json; labels; readouts against the tables (7 columns);
the rows "as in the row above" expanded and compared with data.json."""
import json, math, re
g = json.load(open('/home/agent3/signspicture/reader-tools/shots/geometry.json'))
rows = json.load(open('/home/agent3/signspicture/data.json'))['rows']; R_by = {r['m']: r for r in rows}
src = open('/home/agent3/signspicture/reader-tools/geometry.py').read()
exec(src[src.index('def seg_hits_box'):src.index('for cfg, rep in g.items()')])
def times(k): return 'once' if k == 1 else 'twice' if k == 2 else '%d times' % k
for cfg, rep in g.items():
    print('=====', cfg, 'script errors:', len(rep['errors']), '; horizontal overflow px:', rep['overflow'], '; table wrappers (scroll, client):', [(t['scrollW'], t['clientW']) for t in rep['tablewrap']])
    for pid, par in (('panel-even', 0), ('panel-odd', 1)):
        p = rep[pid]; R = [r for r in rows if r['m'] % 2 == par]
        grid = sorted([s for s in p['segs'] if s['cls'] == 'gridline'], key=lambda s: -s['y1']); y05, y10 = grid[0]['y1'], grid[1]['y1']
        def val(y): return 0.5 + (y05 - y) / (y05 - y10) * 0.5
        ticks = sorted([s for s in p['segs'] if s['cls'] == 'axis' and s['x1'] == s['x2']], key=lambda s: s['x1']); x2, x1000 = ticks[0]['x1'], ticks[-1]['x1']
        def marks(x): return math.exp(math.log(2) + (x - x2) / (x1000 - x2) * (math.log(1000) - math.log(2)))
        worst = worstm = 0; n = 0; L = {}
        for ln in p['lines']:
            pts = [tuple(float(u) for u in s.split(',')) for s in ln['pts'].split()]; assert len(pts) == len(R)
            key = 'example_scaled' if 's2' in ln['cls'] else 'ceiling_scaled'; L[key] = pts
            for (x, y), r in zip(pts, R):
                worst = max(worst, abs(val(y) - r[key])); worstm = max(worstm, abs(marks(x) / r['m'] - 1)); n += 1
        dots = [(round(marks(d['cx'])), round(val(d['cy']), 4)) for d in p['dots'] if d['cls'] == 'dot2']
        green = [s for s in p['segs'] if s['cls'] == 'line s3'][0]
        print(' ', pid, 'svg %dx%d; %d plotted points; largest difference from data.json: value %.1e, marks %.1e (relative); dots at %s; long-run line at %.4f' % (p['W'], p['H'], n, worst, worstm, dots, val(green['y1'])))
        found = []; T = p['texts']
        for i in range(len(T)):
            for j in range(i + 1, len(T)):
                a, b = T[i], T[j]
                if a['x'] < b['x'] + b['w'] and b['x'] < a['x'] + a['w'] and a['y'] < b['y'] + b['h'] and b['y'] < a['y'] + a['h']: found.append('text over text %r %r' % (a['s'], b['s']))
        for t in T:
            if t['x'] < -0.5 or t['x'] + t['w'] > p['W'] + 0.5: found.append('%r outside the drawing' % t['s'])
            for ln in p['lines']:
                pts = [tuple(float(u) for u in s.split(',')) for s in ln['pts'].split()]
                if any(seg_hits_box(pts[k], pts[k + 1], t, pad=1.0) for k in range(len(pts) - 1)): found.append('the %s line through %r' % ('ceiling' if 's1' in ln['cls'] else 'found', t['s']))
            if t['cls'] == 'lab':
                for s in grid:
                    if t['y'] + 2 < s['y1'] < t['y'] + t['h'] - 2 and t['x'] < s['x2'] and s['x1'] < t['x'] + t['w']: found.append('gridline %.1f through %r' % (val(s['y1']), t['s']))
                if seg_hits_box((green['x1'], green['y1']), (green['x2'], green['y2']), t, pad=1.0): found.append('long-run line through %r' % t['s'])
                if re.match(r'0\.\d', t['s']) and t['x'] < x1000: found.append('%r reaches %.0f px into the plot proper' % (t['s'], x1000 - t['x']))
        print('    labels:', [(t['s'], round(t['x']), round(t['y'])) for t in T if t['cls'] == 'lab'])
        print('    collisions:', found if found else 'none')
        # where the label "lowest proved ceiling" sits against its line and the found line
        lab = [t for t in T if t['s'] == 'lowest proved ceiling']
        if lab:
            t = lab[0]; cy = [y for (x, y) in L['ceiling_scaled'] if t['x'] <= x <= t['x'] + t['w']]; fy = [y for (x, y) in L['example_scaled'] if t['x'] <= x <= t['x'] + t['w']]
            print('    "lowest proved ceiling": box y %.0f..%.0f; ceiling line above it at y %.0f..%.0f (gap %.0f px); found line at y %.0f..%.0f (gap below the label %.0f px)' % (t['y'], t['y'] + t['h'], min(cy), max(cy), t['y'] - max(cy), min(fy), max(fy), min(fy) - (t['y'] + t['h'])))
        # tables and readouts
        tab = {}; prev = None; badrows = 0
        for tr in rep['tables'][par][1:]:
            m = int(tr[0]); r = R_by[m]; mk = tr[5]
            mt = re.match(r'as in the row above, with one hour marked (.*)$', mk)
            if mt: mk = 'one hour marked %s, and %s' % (mt.group(1), prev)
            if r.get('heavy'): prev = r['rest']
            else: prev = None
            ceil = (r['ceiling'] + ' (exact)') if r['kind'] == 'exact' else (r['ceiling'] or '%.6f' % r['ceiling_value'])
            ex = r.get('example') or '%.6f' % r['example_value']
            srcs = 'section 17 (section 16 for two marks)' if r['kind'] == 'exact' else r['source']
            ok = len(tr) == 7 and mk == r['example_marks'] and tr[1] == ceil and tr[2] == '%.4f' % r['ceiling_scaled'] and tr[3] == ex and tr[4] == '%.4f' % r['example_scaled'] and tr[6] == srcs
            badrows += not ok
            if not ok: print('    TABLE ROW DIFFERS FROM data.json:', tr, '| expanded:', mk)
            tab[m] = (tr, mk)
        seen = {}; offs = 0
        for rd in p['reads']:
            if not rd['rows'] or not re.match(r'\d+ marks', rd['rows'][0]): continue
            seen[int(rd['rows'][0].split()[0])] = rd
            if rd['left'] < -0.5 or rd['right'] > rd['vw'] + 0.5: offs += 1
        bad = 0
        for m, rd in seen.items():
            tr, mk = tab[m]; r = R_by[m]
            ok = (tr[2] in rd['rows'][1]) and (tr[1].replace(' (exact)', '') in rd['rows'][1]) and (tr[3] in rd['rows'][2]) and (tr[4] in rd['rows'][2]) and (('The marking: ' + mk + '.') in rd['rows'][4])
            if r['kind'] != 'exact': ok = ok and rd['rows'][4].endswith(' The ceiling is from ' + tr[6] + '.')
            if not ok: bad += 1; print('    READOUT DIFFERS at', m, ':', ' | '.join(rd['rows']))
        print('    table rows against data.json: %d, differing %d; readouts at %d numbers of marks, differing from the table: %d; reaching outside the window: %d' % (len(tab), badrows, len(seen), bad, offs))
        if cfg == 'phone-light':
            for m in sorted(seen)[len(seen) // 2:len(seen) // 2 + 1] + sorted(seen)[-1:]: print('    example readout:', ' | '.join(seen[m]['rows']))
    print('  legend:', [l['s'] for l in rep['legend']])
