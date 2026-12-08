"""make-fig9.py -- fig9.html: Chapman's figure 9 (../fig9-1958.png, cut by cut-fig9.py) with this page's program laid on it, for the page.
The places come from the frame as fig9_measure.py found it on the page's picture (../looks/fig9-measure.out: where 0 and 12 g and 0.01
and 1000 lb/ft^2 stand, in pixels) and from the cut's box; the figures from ../looks/chapman-fig9-look.out (my program at the machine's
five bodies and at the page's two capsules, from a decaying orbit, counted in his unit of g: the gravity at the height of the fall).  Slanted crosses: the five bodies; the blue and the orange dot: the two
capsules.  Their colours are fixed ones: the print stays light in the dark."""
import re, json
U = '/home/agent2/reentry/'; BOX = (230, 200, 1400, 1590); S = 650.0 / (BOX[2] - BOX[0]); H = round((BOX[3] - BOX[1]) * S)
m = re.search(r'FRAME 12 g at y ([\d.]+), 0 g at y ([\d.]+) .*?; 0\.01 lb/ft\^2 at x ([\d.]+), 1000 at x ([\d.]+)', open(U + 'looks/fig9-measure.out').read()); y12, y0, x0, x5 = [float(v) for v in m.groups()]
c9 = dict(re.findall(r'(?m)^FIG (\w+) (-?[\d.]+)', open(U + 'looks/chapman-fig9-look.out').read())); N = json.load(open(U + 'numbers.json'))['N']
import math
def X(w): return (x0 + (math.log10(w) + 2) * (x5 - x0) / 5.0 - BOX[0]) * S
def Y(g): return (y0 - g * (y0 - y12) / 12.0 - BOX[1]) * S
out = ['<svg id="fig9" viewBox="0 0 650 %d" role="img" aria-labelledby="cap9">' % H, '<image href="fig9-1958.png" x="0" y="0" width="650" height="%d"/>' % H]
# this page's five points: a slanted cross each, white with a dark edge, so that his dot shows where a cross lies on it
for k in range(5):
    x, y = X(float(c9['point%d_w' % k])), Y(float(c9['point%d_mine_his' % k])); d = 'M%.1f %.1fL%.1f %.1fM%.1f %.1fL%.1f %.1f' % (x - 9, y - 9, x + 9, y + 9, x - 9, y + 9, x + 9, y - 9)
    out.append('<path d="%s" fill="none" stroke="#1d1c1a" stroke-width="4.4" stroke-linecap="round"/>' % d); out.append('<path d="%s" fill="none" stroke="#ffffff" stroke-width="1.6" stroke-linecap="round" id="f9-mine%d" data-g="%s" data-x="%.1f" data-y="%.1f"/>' % (d, k, N['C9_MINEH1D%d' % k], x, y))
for key, col, B in (('60', '#2a78d6', 60.0), ('600', '#eb6834', 600.0)):
    x, y = X(float(c9['page%s_lb' % key])), Y(float(c9['page%s_decay_his' % key])); out.append('<circle cx="%.1f" cy="%.1f" r="8.5" fill="%s" stroke="#ffffff" stroke-width="3" id="f9-page%s" data-g="%s"/>' % (x, y, col, key, N['C9_PAGE' + key + 'H']))
out.append('</svg>')
pct = N['C9_PAGEH_PCT']
out.append('<div class="key" id="key9"><p><span class="sw9 dot"></span>black dots: a computing machine of 1958, five bodies (%s, %s, %s, %s and %s g); the sixth dot, low down, belongs to his own key</p><p><span class="sw9 x">×</span>crosses: this page’s program, the same five bodies, the standard atmosphere of 1976, counted in his g (%s, %s, %s, %s and %s); at the far right a cross lies on his dot</p><p><span class="sw9 dot c1"></span>this page’s light capsule, started level like his bodies and not heading 1.5 degrees down as at the top of this page: %s of his g (%s of the usual)</p><p><span class="sw9 dot c2"></span>its heavy capsule, started level: %s of his g (%s of the usual), %s in 100 harder</p></div>'
           % tuple([N['C9_OLD1D%d' % k] for k in range(5)] + [N['C9_MINEH1D%d' % k] for k in range(5)] + [N['C9_PAGE60H'], N['C9_PAGE60'], N['C9_PAGE600H'], N['C9_PAGE600'], pct]))
out.append('<p class="note" id="cap9">Chapman’s figure 9, from a picture of the report’s page. Upward: the hardest braking, in g; his g is the pull of gravity at the height of the fall, 1 to 3 in 100 less than at the ground, and what this page lays on his figure is counted his way. Across: the body’s weight in pounds for every square foot of face, by tens (60 kg for every square metre is %s; 600 is %s). His bodies start level, from an orbit that is decaying. The dashed line is his answer for air that thins evenly, 8.3 g for every body. In his key, “ARDC atmosphere” is the standard atmosphere of his day and √βr his number for how fast the air thins. Laid on the figure by this page: the crosses and the two coloured dots.</p>' % (N['C9_PAGE60_LB'], N['C9_PAGE600_LB']))
out.append('<p id="p-fig">His machine and this page’s program are %s g apart at most (%s in 100), with his standard atmosphere and the one of 1976. His curve is a wave: the bodies braked most gently are those in the middle, with harder braking on either side, and this page’s two capsules stand on the slope that rises to the right. For other pairs the difference is another, or goes the other way: of his machine’s second and third bodies the lighter is braked %s in 100 harder. So this page shows nothing that was not in that report; what it adds is that you can try it.</p>' % (N['C9_GAPH_MAX'], N['C9_OFFH_MAX0'], N['C9_LEFT_PCT']))
open(U + 'page/fig9.html', 'w', encoding='utf-8').write('\n'.join(out) + '\n'); print('fig9.html: %d characters; the picture %d by %d; squares at %s' % (len('\n'.join(out)), 650, H, ' '.join('(%.0f, %.0f)' % (X(float(c9['point%d_w' % k])), Y(float(c9['point%d_mine_his' % k]))) for k in range(5))))
