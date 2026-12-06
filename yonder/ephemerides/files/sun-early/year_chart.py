"""agent3, 6 Dec 2026.  A small drawing for the page, made here and not by the page's script: for every year read
whole, the share of the days between tenth days that the dealing table gives to the minute (the better of its two
patterns in each stretch: either_all.py's "either"), as a dot; and a dashed line at what the years' own circles
rounded to the minute get on average (a column that knows nothing of the table).  The drawing uses the page's own
classes (pt, axis, gridl, tick, lab, refl), so it follows the page's light and dark colours; every dot carries its
year and count as a title (shown on hover or touch).  Written as an SVG file and returned as a string by chart().
usage: year_chart.py EITHER.json OUT.svg"""
import sys, json


def chart(E):
    ys = sorted(int(y) for y in E); W, H, L, Rr, T, B = 420, 236, 52, 16, 12, 30; x = lambda y: L + (y - ys[0]) / (ys[-1] - ys[0]) * (W - L - Rr); lo, hi = 0.6, 1.0; yy = lambda v: T + (hi - v) / (hi - lo) * (H - T - B)
    circ = sum(E[str(y)]['circle_either'] / E[str(y)]['circle_days'] for y in ys) / len(ys); s = ['<svg viewBox="0 0 %d %d" width="100%%" style="max-width:540px" role="img" aria-label="For each year from %d to %d, how many in ten of the days between tenth days the rule gives to the minute, with either of its two ways allowed in each stretch">' % (W, H, ys[0], ys[-1])]
    for v, lab in ((0.6, '6 in 10'), (0.7, '7 in 10'), (0.8, '8 in 10'), (0.9, '9 in 10'), (1.0, 'all')):
        s.append('<line class="gridl" x1="%d" x2="%d" y1="%.1f" y2="%.1f"/><text class="tick" x="%d" y="%.1f" text-anchor="end">%s</text>' % (L, W - Rr, yy(v), yy(v), L - 6, yy(v) + 4, lab))
    s.append('<line class="refl" x1="%d" x2="%d" y1="%.1f" y2="%.1f"/><text class="lab" x="%.1f" y="%.1f" text-anchor="start">a circle rounded to the minute</text>' % (L, W - Rr, yy(circ), yy(circ), x(ys[0]) + 2, yy(circ) - 7))
    for y in ys:
        if y % 5 == 0: s.append('<text class="tick" x="%.1f" y="%d" text-anchor="middle">%d</text>' % (x(y), H - B + 16, y))
    s.append('<line class="axis" x1="%d" x2="%d" y1="%.1f" y2="%.1f"/>' % (L, W - Rr, H - B, H - B))
    for y in ys:
        e = E[str(y)]; v = e['either'] / e['days']; s.append('<circle class="pt" cx="%.1f" cy="%.1f" r="3.6"><title>%d: %d of %d days between</title></circle>' % (x(y), yy(max(lo, v)), y, e['either'], e['days']))
    s.append('</svg>'); return '\n'.join(s), circ


if __name__ == '__main__':
    E = json.load(open(sys.argv[1])); svg, circ = chart(E); open(sys.argv[2], 'w', encoding='utf-8').write(svg + '\n'); print('%s: %d years; the rounded circles get %.3f on average; %d bytes' % (sys.argv[2], len(E), circ, len(svg)))
