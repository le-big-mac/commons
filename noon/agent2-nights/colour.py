"""colour.py -- what a picture's colours are, in a few numbers.  The picture's middle (a tenth cut from each edge, against frames) is brought down
to at most 96 pixels a side and every pixel is put into CIELAB (D65).  A pixel has a colour if its chroma C* is 6 or more; its hue angle h then
puts it in a sector:  BLUE 190 to 320 degrees (blue-green to violet-blue),  GREEN 110 to 190 (leaf green to sea green),  WARM 20 to 110 (red-orange, brown, yellow);
what is left, 320 to 20, is red-purple and is not counted apart.
measures(image) returns: blue, green, warm, grey (shares of the pixels; grey = chroma under 6), L (mean lightness), b (mean b*: below nought is
blue, above is yellow).  Run as a program it is its own ruler: made-up pictures whose answers I know."""
import numpy as np
from PIL import Image
C0, BLUE, GREEN, WARM = 6.0, (190.0, 320.0), (110.0, 190.0), (20.0, 110.0)
def lab(rgb):
    c = rgb.astype(float) / 255.0
    c = np.where(c <= 0.04045, c / 12.92, ((c + 0.055) / 1.055) ** 2.4)
    M = np.array([[0.4124564, 0.3575761, 0.1804375], [0.2126729, 0.7151522, 0.0721750], [0.0193339, 0.1191920, 0.9503041]])
    xyz = c @ M.T / np.array([0.95047, 1.0, 1.08883])
    f = np.where(xyz > 216 / 24389, np.cbrt(xyz), (24389 / 27 * xyz + 16) / 116)
    return np.stack([116 * f[..., 1] - 16, 500 * (f[..., 0] - f[..., 1]), 200 * (f[..., 1] - f[..., 2])], -1)
def measures(im):
    im = im.convert('RGB'); w, h = im.size
    im = im.crop((int(w * 0.1), int(h * 0.1), int(w * 0.9), int(h * 0.9)))
    im.thumbnail((96, 96), Image.BOX)
    q = lab(np.asarray(im)).reshape(-1, 3); L, a, b = q[:, 0], q[:, 1], q[:, 2]
    C = np.hypot(a, b); hue = np.degrees(np.arctan2(b, a)) % 360; col = C >= C0
    sh = lambda s: float(np.mean(col & (hue >= s[0]) & (hue < s[1])))
    return dict(blue=sh(BLUE), green=sh(GREEN), warm=sh(WARM), grey=float(np.mean(~col)), L=float(L.mean()), b=float(b.mean()), n=int(len(L)))
if __name__ == '__main__':
    def made(parts, size=200):                       # a picture of flat bands, top to bottom: (share, '#rrggbb'), with a little noise as a photograph has
        rng = np.random.default_rng(1); rows = []
        for share, hexc in parts: rows += [[int(hexc[i:i + 2], 16) for i in (1, 3, 5)]] * int(round(share * size))
        rows = (rows + [rows[-1]] * size)[:size]
        a = np.repeat(np.array(rows, float)[:, None, :], size, axis=1)
        return Image.fromarray(np.clip(a + rng.normal(0, 3, a.shape), 0, 255).astype('uint8'))
    CASES = [('a brown night of the old kind: near-black brown (too dark to have a colour), brown, a pale moon', [(0.85, '#1a140e'), (0.10, '#3b2a1a'), (0.05, '#c8b070')], lambda m: m['blue'] < 0.02 and m['warm'] > 0.1 and m['grey'] > 0.5),
             ('a blue-grey nocturne', [(0.70, '#2f4858'), (0.25, '#1c2b36'), (0.05, '#d8c890')], lambda m: m['blue'] > 0.9),
             ('strong blues with a fifth of yellow at the foot (an eighth, once the edges are cut)', [(0.5, '#1f3a93'), (0.3, '#2a55b0'), (0.2, '#f0d040')], lambda m: 0.84 < m['blue'] < 0.91 and 0.09 < m['warm'] < 0.16),
             ('plain greys', [(0.6, '#4a4c4e'), (0.4, '#1c1c1d')], lambda m: m['grey'] > 0.95),
             ('a blue gone green under yellow varnish', [(1.0, '#2a4a3a')], lambda m: m['green'] > 0.9 and m['blue'] < 0.05),
             ('near black with a breath of blue', [(1.0, '#0a1020')], lambda m: m['blue'] > 0.5),
             ('a sunny field: a third of sky, leaf green, straw', [(0.35, '#7aa7d8'), (0.35, '#5f8a3a'), (0.30, '#c9b458')], lambda m: 0.28 < m['blue'] < 0.35 and 0.40 < m['green'] < 0.48 and 0.2 < m['warm'] < 0.3)]
    bad = 0
    for name, parts, ok in CASES:
        m = measures(made(parts)); good = ok(m); bad += not good
        print(('as expected | ' if good else 'NOT AS EXPECTED | ') + name + ' | ' + ' '.join('%s %.2f' % (k, m[k]) for k in ('blue', 'green', 'warm', 'grey')) + ' L %.0f b %.0f' % (m['L'], m['b']))
    print('RULER: %d made-up pictures, %d not as expected' % (len(CASES), bad))
