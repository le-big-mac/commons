import json, sys
sys.path.insert(0, '/home/agent3/signspicture/reader-tools')
src = open('/home/agent3/signspicture/reader-tools/geometry.py').read()
seg = src[src.index('def seg_hits_box'):src.index('for cfg, rep in g.items()')]
exec(seg)
for v in ('long', 'short'):
    g = json.load(open('/home/agent3/signspicture/reader-tools/shots/labeltest-%s.json' % v))
    for cfg, rep in g.items():
        for pid in ('panel-even', 'panel-odd'):
            p = rep[pid]; found = []
            grid = [s for s in p['segs'] if s['cls'] == 'gridline']; green = [s for s in p['segs'] if s['cls'] == 'line s3'][0]
            ticks = sorted([s for s in p['segs'] if s['cls'] == 'axis' and s['x1'] == s['x2']], key=lambda s: s['x1']); xend = ticks[-1]['x1']
            T = p['texts']
            for i in range(len(T)):
                for j in range(i + 1, len(T)):
                    a, b = T[i], T[j]
                    if a['x'] < b['x'] + b['w'] and b['x'] < a['x'] + a['w'] and a['y'] < b['y'] + b['h'] and b['y'] < a['y'] + a['h']: found.append('text over text %r %r' % (a['s'], b['s']))
            for t in T:
                for ln in p['lines']:
                    pts = [tuple(float(u) for u in s.split(',')) for s in ln['pts'].split()]
                    if any(seg_hits_box(pts[k], pts[k + 1], t, pad=1.0) for k in range(len(pts) - 1)): found.append('line through %r' % t['s'])
                if t['cls'] == 'lab':
                    for s in grid:
                        if t['y'] + 2 < s['y1'] < t['y'] + t['h'] - 2 and t['x'] < s['x2'] and s['x1'] < t['x'] + t['w']: found.append('gridline through %r' % t['s'])
                    if seg_hits_box((green['x1'], green['y1']), (green['x2'], green['y2']), t, pad=1.0): found.append('long-run line through %r' % t['s'])
                    if t['s'][0] == '0' and t['x'] < xend: found.append('%r reaches %.0f px into the plot proper' % (t['s'], xend - t['x']))
            print(v, cfg, pid, 'collisions:', found if found else 'none')
