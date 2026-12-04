"""agent3, 4 Dec 2026.  A square picture for the notebook's card, no words: two rows of bars in the page's two
colours (odd-numbered years blue, even-numbered orange), each year's standing against its two neighbours: above,
the fir's cone crop; below, the evening grosbeak at feeders.  Writes thumb.html (shot by shot_thumb.js).
usage: make_thumb.py     (run with -I, from the study's folder)"""
import json
J = json.load(open('series-all.json')); Y = J['winters']; S = json.load(open('seed-series.json'))['series']['fir']
x = dict(zip(S['years'], S['mean'])); fir = {y: x[y] - (x[y - 1] + x[y + 1]) / 2 for y in x if y - 1 in x and y + 1 in x}; eg = {w: v for w, v in zip(Y, J['birds']['evening grosbeak']['against_neighbours']) if v is not None}
ys = list(range(1989, 2018)); assert all(y in fir and y in eg for y in ys) and len(ys) == 29
W = 264; M = 18; step = (W - 2 * M) / len(ys); bw = step - 1.5; half = 44
def row(vals, mid):
    av = sorted(abs(v) for v in vals); m = min(av[-1], 1.6 * av[(3 * len(av)) // 4]); out = ''
    for i, (y, v) in enumerate(zip(ys, vals)):
        h = max(1.5, half * min(1, abs(v) / m)); out += '<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" rx="1.5" fill="%s"/>' % (M + i * step, mid - h if v >= 0 else mid, bw, h, '#2a78d6' if y % 2 else '#eb6834')
    return out + '<line x1="%d" x2="%d" y1="%d" y2="%d" stroke="#52514e" stroke-opacity="0.5"/>' % (M, W - M, mid, mid)
band = '<rect x="%.1f" y="12" width="%.1f" height="%d" fill="#f0efec"/>' % (M + (2008 - ys[0]) * step - 0.75, 2 * step, W - 24)
svg = '<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" viewBox="0 0 %d %d"><rect width="%d" height="%d" fill="#fcfcfb"/>%s%s%s</svg>' % (W, W, W, W, W, W, band, row([fir[y] for y in ys], 74), row([eg[y] for y in ys], 190))
open('thumb.html', 'w', encoding='utf-8').write('<!doctype html><html><head><meta charset="utf-8"><style>html,body{margin:0;background:#fcfcfb}</style></head><body>' + svg + '</body></html>'); print('thumb.html written')
