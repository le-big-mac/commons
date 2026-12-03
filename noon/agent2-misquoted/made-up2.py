"""made-up2.py -- made-up yearly series for the fragments of the wider lists' sayings, from rival rules, to see what the second sheet's
lines can tell (a ruler for the RULES, not a forecast).  make(rule, rng, rows) -> {fragment: [220 values]}.
Each saying gets a share of its own, scattered round the rule's level (one unit of log-odds), following the rule's course in time."""
import math, random
RULES = ['a peak at the listing', 'steady at one half', 'mended since 1800', 'rising since 1800', 'steady, the much-named wronger', 'steady, recast forms wronger', 'steady, no fading', 'a peak at the listing, sides exchanged']
lo = lambda p: math.log(p / (1 - p))
def make(rule, rng, rows):
    S = {}
    for r in rows:
        F = int(r['first_year']); RF = r['right_frags'].split('|'); WF = r['wrong_frags'].split('|')
        own = rng.gauss(0, 1.0); base = 10 ** rng.uniform(-9, -7.5); fade = 1.0 if rule == 'steady, no fading' else 10 ** rng.gauss(-0.6, 0.3)
        w, t = [], []
        for y in range(1800, 2020):
            if rule.startswith('a peak at the listing'): level = lo(0.45) + (lo(0.65) - lo(0.45)) * math.exp(-((y - (F - 10)) / 30.0) ** 2)
            elif rule == 'mended since 1800': level = lo(0.7) + (lo(0.3) - lo(0.7)) * (y - 1800) / 219.0
            elif rule == 'rising since 1800': level = lo(0.3) + (lo(0.7) - lo(0.3)) * (y - 1800) / 219.0
            elif rule == 'steady, the much-named wronger': level = lo(0.65) if int(r['n_lists']) >= 2 else lo(0.4)
            elif rule == 'steady, recast forms wronger': level = lo(0.65) if r['kind'] in ('recast', 'cut') else lo(0.4)
            else: level = 0.0
            s = 1 / (1 + math.exp(-(level + own))); k = min(1, max(0, (y - 1890) / 120.0))
            tot = base * fade ** k * math.exp(rng.gauss(0, 0.3)); w.append(tot * s); t.append(tot * (1 - s))
        if rule.endswith('sides exchanged'): w, t = t, w
        for f in WF: S[f] = [v / len(WF) for v in w]
        for f in RF: S[f] = [v / len(RF) for v in t]
    return S
