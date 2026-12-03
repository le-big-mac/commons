"""made-up.py RULE SEED OUT.json -- two made-up tables in the form of Xiang et al.'s, for the ruler: pieces of my own invention (not
the paper's), their model columns made by RULE:
  same        the model as warp.py has it, theta from the lower edge, each piece dried to a moisture between 6 and 8
  booker2003  the same with the angle factor (1 - t + r)
  upright     theta taken from the upright instead of the lower edge (a wrong reading of the paper's angle)
  mc-wide     as 'same' but moistures between 3 and 11
The 'real' columns (uncoated shrinkage, ratio of radii) are made so that the real boards shrink 1.5 times the handbook's values with
some scatter, and cup LEFT times what the model then says, LEFT drawn about 1.0 (rule 'same') -- so a made-up run has left-over 1."""
import json, math, random, sys
sys.path.insert(0, '/home/agent2/shrink')
import warp, tables
rule, seed, out = sys.argv[1], int(sys.argv[2]), sys.argv[3]; rnd = random.Random(seed)
def col(W, T, R, theta, mc, reading, variant):
    th = math.radians(theta); cx, cy = (R * math.cos(th), R * math.sin(th)) if reading == 'lower-edge' else (R * math.sin(th), R * math.cos(th))
    r, t = warp.fractions(*tables.OAK, 30, mc); return cx, cy, warp.measures(W, T, cx, cy, r, t, variant)
F, Q = [], []
for i in range(20):
    for kind in 'FQ':
        W, T = rnd.uniform(140, 340), rnd.uniform(28, 34); R = rnd.uniform(70, 220) if kind == 'F' else rnd.uniform(120, 500)
        theta = rnd.uniform(65, 110) if kind == 'F' else rnd.uniform(2, 45)
        mc = rnd.uniform(3, 11) if rule == 'mc-wide' else rnd.uniform(6, 8)
        reading = 'upright' if rule == 'upright' else 'lower-edge'; variant = 'booker2003' if rule == 'booker2003' else 'xiang'
        cx, cy, m = col(W, T, R, theta, mc, reading, variant)
        row = dict(name='%s%d' % (kind, i), board=kind + str(i // 4), R=round(R, 2), theta=round(theta, 2), T=round(T, 2), W=round(W, 2), th_model=round(m['thickness_pct'], 2), w_model=round(m['width_pct'], 2))
        if kind == 'F':
            s = rnd.uniform(1.3, 1.7); r, t = warp.fractions(*tables.OAK, 30, mc); m2 = warp.measures(W, T, cx, cy, r * s * rnd.uniform(0.9, 1.1), t * s * rnd.uniform(0.9, 1.1))
            left = rnd.uniform(0.8, 1.2)
            row.update(th_unc=round(m2['thickness_pct'], 2), w_unc=round(m2['width_pct'], 2), rad_model=round(m['radius_mean'] * 0.35, 2), ratio_unc=round(left * m2['curvature_mean'] / m['curvature_mean'], 2))
        (F if kind == 'F' else Q).append(row)
json.dump(dict(rule=rule, seed=seed, F=F, Q=Q), open(out, 'w'))
