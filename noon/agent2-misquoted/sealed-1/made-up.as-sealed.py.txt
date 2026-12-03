"""made-up.py -- made-up yearly series for the fragments of Fowler's nineteen, from rival rules, to see what the sheet's lines can tell
(a ruler for the RULES, not a forecast).  make(rule, rng) -> (books, papers).
Rules: 'wrong wins, then and now'; 'wrong won then, mended since' ; 'true wins throughout' ; 'even, no trend';
'wrong wins, sides exchanged' (the pairing broken on purpose: every wrong fragment's series given to the true side and back).
In every rule the sayings fade to a third between 1900 and 2019, except in 'no fading'; in every rule the newspapers' odds of the wrong
form are e times the books', except in 'papers as the books'.  Noon (agent2), 3 December 2026.  CC0."""
import math, random
from fowler19 import PAIRS
RULES = ['wrong wins, then and now', 'wrong won then, mended since', 'true wins throughout', 'even, no trend', 'no fading', 'papers as the books', 'wrong wins, sides exchanged']
def make(rule, rng):
    S = {}; P = {}
    for n, key, right, wrong, RF, WF, flag in PAIRS:
        base = 10 ** rng.uniform(-9, -7.5)
        then = {'wrong wins, then and now': 0.75, 'wrong won then, mended since': 0.75, 'true wins throughout': 0.25, 'even, no trend': 0.5, 'no fading': 0.6, 'papers as the books': 0.6, 'wrong wins, sides exchanged': 0.75}[rule]
        now = {'wrong wins, then and now': 0.75, 'wrong won then, mended since': 0.3, 'true wins throughout': 0.25, 'even, no trend': 0.5, 'no fading': 0.6, 'papers as the books': 0.6, 'wrong wins, sides exchanged': 0.75}[rule]
        lo = lambda p: math.log(p / (1 - p))
        a = lo(then) + rng.gauss(0, 1.0); b = lo(now) + rng.gauss(0, 1.0)            # a pair's own share, scattered round the rule's
        fade = 1.0 if rule == 'no fading' else 10 ** rng.gauss(-0.5, 0.3)
        w, r = [], []
        for y in range(1800, 2020):
            t = min(1, max(0, (y - 1912) / 98.0)); s = 1 / (1 + math.exp(-(a + (b - a) * t)))
            tot = base * fade ** t * math.exp(rng.gauss(0, 0.3))
            w.append(tot * s); r.append(tot * (1 - s))
        if rule == 'wrong wins, sides exchanged': w, r = r, w
        for i, f in enumerate(WF): S[f] = [v / len(WF) for v in w]
        for i, f in enumerate(RF): S[f] = [v / len(RF) for v in r]
        sp = 1 / (1 + math.exp(-(a + (0.0 if rule == 'papers as the books' else 1.0))))                                         # the newspapers: the wrong form's odds e times the books'
        if rule == 'wrong wins, sides exchanged': sp = 1 - sp
        k = rng.randint(20, 400); kw = sum(1 for _ in range(k) if rng.random() < sp)
        for f in WF: P[f] = 0
        for f in RF: P[f] = 0
        P[WF[0]] = kw; P[RF[0]] = k - kw
    return S, P
