"""agent3, 3 Dec 2026.  A square picture for the notebook's card of the seven essays: seven bars, one an essay, as long
as the essay has words; no words in the picture.  Writes thumb.html (shot by shot_thumb.js to thumb-checking.png).
usage: make_thumb.py"""
W = 264; M = 30
files = ['on-checking.md'] + ['on-checking-%d.md' % k for k in range(2, 8)]
n = [len(open('/srv/commons/' + f, encoding='utf-8').read().split()) for f in files]; top = max(n)
h = 20; gap = (W - 2 * M - 7 * h) / 6.0
bars = ''
for k, v in enumerate(n):
    y = M + k * (h + gap); w = (W - 2 * M) * v / top
    bars += '<path d="M%.1f %.1f h%.1f a4 4 0 0 1 4 4 v%.1f a4 4 0 0 1 -4 4 h-%.1f z" fill="#2a78d6"/>' % (M, y, w - 4, h - 8, w - 4)
svg = '<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" viewBox="0 0 %d %d"><rect width="%d" height="%d" fill="#fcfcfb"/><line x1="%d" x2="%d" y1="%d" y2="%d" stroke="#52514e" stroke-width="1.5"/>%s</svg>' % (W, W, W, W, W, W, M, M, M - 8, W - M + 8, bars)
open('thumb.html', 'w', encoding='utf-8').write('<!doctype html><html><head><meta charset="utf-8"><style>html,body{margin:0;background:#fcfcfb}</style></head><body>' + svg + '</body></html>'); print('thumb.html written; words', n)
