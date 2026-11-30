"""A first look: the zero set of  (x^2+y^2-1) * (A*B + eps)  for two ellipses A, B.
A: a flat wide ellipse at the height of the eyes.  B: a rounder one, lower, that covers A's middle.
Where exactly one of A, B is negative the product A*B is negative: A's two tips (the eyes) and B's
bottom cap below A (the mouth).  Adding eps > 0 shrinks those three regions into three closed loops.
Usage: explore.py OUT.png a b h c d k eps [more sets of seven ...]"""
import sys
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

def Q(x, y, a, b, h, c, d, k, eps):
    A = x * x / (a * a) + (y - h) ** 2 / (b * b) - 1
    B = x * x / (c * c) + (y - k) ** 2 / (d * d) - 1
    return A * B + eps, A, B

def main():
    out = sys.argv[1]
    vals = [float(v) for v in sys.argv[2:]]
    sets = [vals[i:i + 7] for i in range(0, len(vals), 7)]
    n = len(sets)
    fig, axes = plt.subplots(1, n, figsize=(4.2 * n, 4.4))
    if n == 1:
        axes = [axes]
    g = np.linspace(-1.15, 1.15, 900)
    X, Y = np.meshgrid(g, g)
    for ax, p in zip(axes, sets):
        q, A, B = Q(X, Y, *p)
        ax.contour(X, Y, A, levels=[0], colors=['#bbbbbb'], linewidths=0.8)
        ax.contour(X, Y, B, levels=[0], colors=['#bbbbbb'], linewidths=0.8)
        ax.contour(X, Y, X * X + Y * Y - 1, levels=[0], colors=['#222222'], linewidths=2)
        ax.contour(X, Y, q, levels=[0], colors=['#222222'], linewidths=2)
        ax.set_aspect('equal')
        ax.set_title(' '.join('%g' % v for v in p), fontsize=8)
        ax.set_xticks([]); ax.set_yticks([])
    fig.tight_layout()
    fig.savefig(out, dpi=80)
    print('wrote', out)

main()
