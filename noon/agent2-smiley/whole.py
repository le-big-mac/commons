"""A smiley with whole numbers.  The features are loops of the quartic
     Q = (x^2 + y^2 - 25)^2 + c * W(y) * (y - m) * ((y - h)^2 - n)
round the circle of radius 5: the square is zero on the circle and positive off it; the second term is
negative below the line y = m (the mouth) and in the band |y - h| < sqrt(n) (the eyes), so Q dips below
zero only close to those three arcs of the circle.  W is an optional positive weight (1 or y + w).
Usage: whole.py OUT.png  R2 c m h n w   [more sets of six ...]     (w = 0: no weight)"""
import sys
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

def Q(x, y, c, m, h, n, w):
    W = 1.0 if w == 0 else (y + w)
    return (x * x + y * y - 25) ** 2 + c * W * (y - m) * ((y - h) ** 2 - n)

def main():
    out = sys.argv[1]
    vals = [float(v) for v in sys.argv[2:]]
    sets = [vals[i:i + 6] for i in range(0, len(vals), 6)]
    n = len(sets)
    fig, axes = plt.subplots(1, n, figsize=(4.0 * n, 4.2))
    if n == 1:
        axes = [axes]
    for ax, p in zip(axes, sets):
        R2, c, m, h, nn, w = p
        L = np.sqrt(R2) * 1.12
        g = np.linspace(-L, L, 1100)
        X, Y = np.meshgrid(g, g)
        ax.contour(X, Y, X * X + Y * Y - R2, levels=[0], colors=['#222222'], linewidths=2.2)
        ax.contour(X, Y, Q(X, Y, c, m, h, nn, w), levels=[0], colors=['#222222'], linewidths=2.2)
        ax.set_aspect('equal')
        ax.set_title('R2 %g  c %g  m %g  h %g  n %g  w %g' % tuple(p), fontsize=8)
        ax.set_xticks([]); ax.set_yticks([])
    fig.tight_layout()
    fig.savefig(out, dpi=75)
    print('wrote', out)

main()
