"""Reader: does the drawing show data.json?  The scales are recovered from the drawing's own ticks and gridlines
(not from the page's script), then every plotted point is compared with data.json; labels are tested for overlap
with each other and with the lines; readouts are compared with the table rows."""
import json, math, re
g = json.load(open('/home/agent3/signspicture/reader-tools/shots/geometry.json'))
rows = json.load(open('/home/agent3/signspicture/data.json'))['rows']
def seg_hits_box(p, q, b, pad=0.0):
    # does segment p-q pass through the box (x, y, w, h)?  (Liang-Barsky)
    x0, y0, x1, y1 = b['x'] - pad, b['y'] - pad, b['x'] + b['w'] + pad, b['y'] + b['h'] + pad
    dx, dy = q[0] - p[0], q[1] - p[1]; t0, t1 = 0.0, 1.0
    for pp, qq in ((-dx, p[0] - x0), (dx, x1 - p[0]), (-dy, p[1] - y0), (dy, y1 - p[1])):
        if pp == 0:
            if qq < 0: return False
        else:
            t = qq / pp
            if pp < 0: t0 = max(t0, t)
            else: t1 = min(t1, t)
    return t0 <= t1
for cfg, rep in g.items():
    print('=====', cfg, 'script errors:', len(rep['errors']), 'horizontal overflow px:', rep['overflow'], 'table wrappers (scroll width, client width):', [(t['scrollW'], t['clientW']) for t in rep['tablewrap']])
    for pid, par in (('panel-even', 0), ('panel-odd', 1)):
        p = rep[pid]; R = [r for r in rows if r['m'] % 2 == par]
        grid = sorted([s for s in p['segs'] if s['cls'] == 'gridline'], key=lambda s: -s['y1'])       # 0.5, 1.0, 1.5
        y05, y10, y15 = grid[0]['y1'], grid[1]['y1'], grid[2]['y1']
        def val(y): return 0.5 + (y05 - y) / (y05 - y10) * 0.5
        assert abs(val(y15) - 1.5) < 1e-9
        ticks = sorted([s for s in p['segs'] if s['cls'] == 'axis' and s['x1'] == s['x2']], key=lambda s: s['x1'])
        x2, x1000 = ticks[0]['x1'], ticks[-1]['x1']
        def marks(x): return math.exp(math.log(2) + (x - x2) / (x1000 - x2) * (math.log(1000) - math.log(2)))
        ticklabels = [t['s'] for t in p['texts'] if t['cls'] == 'tick']
        worst = 0; worstm = 0; n = 0
        for ln in p['lines']:
            pts = [tuple(float(u) for u in s.split(',')) for s in ln['pts'].split()]
            assert len(pts) == len(R)
            key = 'example_scaled' if 's2' in ln['cls'] else 'ceiling_scaled'
            for (x, y), r in zip(pts, R):
                dm = abs(marks(x) / r['m'] - 1); dv = abs(val(y) - r[key]); n += 1
                if dv > worst: worst = dv
                if dm > worstm: worstm = dm
        dots = [(round(marks(d['cx'])), round(val(d['cy']), 4)) for d in p['dots'] if d['cls'] == 'dot2']
        green = [s for s in p['segs'] if s['cls'] == 'line s3'][0]
        base = [s for s in p['segs'] if s['cls'] == 'axis' and s['y1'] == s['y2']]
        print(' ', pid, 'svg %dx%d;' % (p['W'], p['H']), n, 'plotted points; largest difference from data.json: value %.2e, number of marks %.2e (relative)' % (worst, worstm))
        print('    dots "known exactly" at (marks, value):', dots, '| long-run line at value %.4f, x from %.0f to %.0f; plot proper ends at x = %.0f' % (val(green['y1']), green['x1'], green['x2'], x1000))
        print('    bottom axis at value %.3f; tick labels: %s' % (val(base[0]['y1']), ticklabels))
        # label collisions: text boxes against each other, against the two polylines, the green line and the gridlines
        T = p['texts']
        for i in range(len(T)):
            for j in range(i + 1, len(T)):
                a, b = T[i], T[j]
                if a['x'] < b['x'] + b['w'] and b['x'] < a['x'] + a['w'] and a['y'] < b['y'] + b['h'] and b['y'] < a['y'] + a['h']:
                    print('    TEXT OVER TEXT: %r and %r' % (a['s'], b['s']))
        for t in T:
            if t['x'] < 0 or t['x'] + t['w'] > p['W'] + 0.5: print('    TEXT OUTSIDE THE DRAWING: %r from x = %.1f to %.1f (width of the drawing %d)' % (t['s'], t['x'], t['x'] + t['w'], p['W']))
            for ln in p['lines']:
                pts = [tuple(float(u) for u in s.split(',')) for s in ln['pts'].split()]
                if any(seg_hits_box(pts[k], pts[k + 1], t, pad=1.0) for k in range(len(pts) - 1)):
                    print('    LINE THROUGH TEXT: the %s line passes through the label %r (box x %.0f..%.0f, y %.0f..%.0f)' % ('ceiling' if 's1' in ln['cls'] else 'found', t['s'], t['x'], t['x'] + t['w'], t['y'], t['y'] + t['h']))
            if t['cls'] == 'lab':
                for s in grid:
                    if t['y'] + 2 < s['y1'] < t['y'] + t['h'] - 2 and t['x'] < s['x2'] and s['x1'] < t['x'] + t['w']:
                        print('    GRIDLINE THROUGH TEXT: the gridline at %.1f passes through the label %r' % (val(s['y1']), t['s']))
                if seg_hits_box((green['x1'], green['y1']), (green['x2'], green['y2']), t, pad=1.0): print('    LONG-RUN LINE THROUGH TEXT: %r' % t['s'])
                if t['s'] not in ('number of marks',) and t['x'] < x1000 and t['x'] + t['w'] > x1000 + 10: print('    LABEL %r reaches from the long-run column into the plot proper: x from %.0f, the plot ends at %.0f' % (t['s'], t['x'], x1000))
        # readouts against the tables
        tab = {int(tr[0]): tr for tr in rep['tables'][par][1:]}
        seen = {}; offs = 0
        for rd in p['reads']:
            if not rd['rows'] or not re.match(r'\d+ marks', rd['rows'][0]): continue
            m = int(rd['rows'][0].split()[0]); seen[m] = rd
            if rd['left'] < -0.5 or rd['right'] > rd['vw'] + 0.5: offs += 1
        bad = 0
        for m, rd in seen.items():
            tr = tab[m]; txt = ' | '.join(rd['rows'])
            ok = (tr[2] in rd['rows'][1]) and (tr[4] in rd['rows'][2]) and (tr[3] in rd['rows'][2]) and (tr[5] in rd['rows'][4])
            c = tr[1].replace(' (exact)', '')
            ok = ok and (c.replace('at most ', '').replace('below ', '') in rd['rows'][1])
            if not ok: bad += 1; print('    READOUT DIFFERS FROM TABLE at', m, ':', txt, '|| table:', tr)
        print('    readouts read at %d numbers of marks (%s); differing from the table row: %d; readouts reaching outside the window: %d' % (len(seen), ', '.join(str(m) for m in sorted(seen)), bad, offs))
        if cfg == 'phone-light':
            for m in sorted(seen)[:1] + sorted(seen)[-1:]: print('    example readout:', ' | '.join(seen[m]['rows']))
    print('  keyboard End on the even panel:', rep['keyEnd'][:2])
    print('  table rows: even %d, odd %d (without the head row)' % (len(rep['tables'][0]) - 1, len(rep['tables'][1]) - 1))
