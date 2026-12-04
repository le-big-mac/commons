# Made-up targets for the dry runs: built from the Bishops' and Geneva states verse by verse, with each marker's share of x over the WHOLE Old Testament in the 1769 text as the only
# King James figure.  No King James state is used by book.
import numpy as np
import wcore as w
def base(ms, B, G, share, rng, follow=0.5):
    """nothing planted: where both older Bibles have one of the marker's words the target takes the Bishops' with chance follow, else Geneva's; where only one has, that one 8 times
    in 10, else a coin with the marker's share; where neither has, the coin; 15 verses in 100 are then given neither word"""
    T = []
    for j in range(len(ms)):
        b, g = B[j], G[j]; n = len(b); r = rng.random(n); coin = (rng.random(n) >= share[j]).astype(int)
        t = np.where((b < 2) & (g < 2), np.where(r < follow, b, g), np.where(b < 2, np.where(r < 0.8, b, coin), np.where(g < 2, np.where(r < 0.8, g, coin), coin)))
        T.append(np.where(rng.random(n) < 0.15, 2, t))
    return T
def plant_word(ms, T, rng, strength, part=0.25):
    """a habit of one word: in a part of the markers, on Westminster's side, y is turned to x so often"""
    planted = rng.random(len(ms)) < part; out = []
    for j in range(len(ms)):
        t = T[j]
        if planted[j]: t = np.where((ms.U[j] < w.PEND['W']) & (t == 1) & (rng.random(len(t)) < strength), 0, t)
        out.append(t)
    return out, int(planted.sum())
def plant_which(ms, T, B, G, rng, west, rest):
    """a leaning to one older Bible: where the Bishops' and Geneva have different words of a marker, the target takes the Bishops' so often on Westminster's side, and so often elsewhere"""
    out = []
    for j in range(len(ms)):
        t = T[j].copy(); b, g = B[j], G[j]; k = (b < 2) & (g < 2) & (b != g) & (t < 2); pr = np.where(ms.U[j] < w.PEND['W'], west, rest); t[k] = np.where(rng.random(len(t)) < pr, b, g)[k]; out.append(t)
    return out
def by_book(ms, T, rng, spread=0.10):
    """books that differ from one another, with nothing at the companies' lines: in every book each marker gets its own lean, drawn from a normal law of this spread;
    y is turned to x (lean above nought) or x to y (below) in a share of the verses equal to the lean's size"""
    out = []
    for j in range(len(ms)):
        t = T[j].copy(); lean = rng.normal(0, spread, len(w.BOOKS))[w.BOOK[ms.U[j]]]; r = rng.random(len(t)); pr = np.minimum(np.abs(lean), 1.0)
        out.append(np.where((t == 1) & (lean > 0) & (r < pr), 0, np.where((t == 0) & (lean < 0) & (r < pr), 1, t)))
    return out
