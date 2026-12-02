"""made-up.py PLAN.csv TABLES.csv WORLD SEED OUT.csv [SETFILE] -- a made-up table of tones for the plan's leaves, drawn from one RULE (a ruler for
the sheet's lines, not a forecast of the scans).  Every copy has a paper of its own, steps of paper stock between gatherings (spread 0.5), a level for each side
of the opening (the scanner's two cameras), noise from leaf to leaf (spread 0.5), both times a roughness of the copy's own (lognormal, sigma 0.5), and pages of text that read a little lighter than pages of figures.  Then, in half of the copies (the other half shows nothing):
  none   nothing more
  use    the numbers' rule: a table leaf is darker by beta * x, x = 100000 / its argument (beta drawn from an exponential of mean 2.5)
  front  the front of the book: every leaf is darker by A * exp(-leaf / tau), tau between 20 and 120 leaves, A exponential of mean 3
  heads  the head of every section: table and stand-in section alike darker by A * exp(-(leaves from the section's head) / tau), tau 8 to 40
  line   a straight fall through the whole book: darker by c * (1 - leaf / leaves of the book), c exponential of mean 3
  both   use and front together, each in its own half of the copies
  flip   use, with every table's arguments turned end for end (the pairing broken on purpose: the END of the table is the dark one)"""
import csv, os, sys
import numpy as np
plan, tables, world, seed, out = sys.argv[1:6]
only = set(open(sys.argv[6]).read().split()) if len(sys.argv) > 6 else None
rng = np.random.default_rng(int(seed))
T = {r['identifier']: r for r in csv.DictReader(open(tables)) if r['found'] == 'table'}
P = {}
for r in csv.DictReader(open(plan)):
    if only is None or r['identifier'] in only: P.setdefault(r['identifier'], []).append(r)
with open(out, 'w', newline='') as fo:
    w = csv.writer(fo); w.writerow(['identifier', 'leaf', 'role', 'argument', 'L', 'a', 'b'] + ['g%d' % i for i in range(1, 10)] + ['width'])
    for it, rows in P.items():
        t = T[it]; first, last, nl = int(t['first']), int(t['last']), int(t['book_leaves']); m0, m1 = float(t['m_first']), float(t['m_last'])
        noise = rng.lognormal(0, 0.5)                                      # some copies are twice as rough as others (the pilot: 0.4 to 1.7 of spread)
        base = rng.normal(85, 4); g = int(rng.choice([8, 12, 16])); stock = rng.normal(0, 0.5 * noise, nl // g + 2); ink = rng.normal(0.5, 0.3)
        on = rng.random() < 0.5; on2 = rng.random() < 0.5
        side = rng.normal(0, 1.2)                                          # the two cameras: odd leaves stand 2 * side above even ones (the pilot: 0 to 5)
        beta, A, tau, tau2, c = rng.exponential(2.5), rng.exponential(3), rng.uniform(20, 120), rng.uniform(8, 40), rng.exponential(3)
        for r in rows:
            leaf = int(r['leaf']); L = base + stock[leaf // g] + rng.normal(0, 0.5 * noise) + (side if leaf % 2 else -side)
            if r['role'] == 'before': L += ink
            arg = float(r['argument']) if r['argument'] else None
            if world in ('use', 'both', 'flip') and on and r['role'] == 'table':
                x = 100000 / (arg if world != 'flip' else m0 + m1 - arg); L -= beta * x
            if world == 'front' and on or world == 'both' and on2: L -= A * np.exp(-leaf / tau)
            if world == 'heads' and on and r['role'] != 'before': L -= A * np.exp(-(leaf - (first if r['role'] == 'table' else last)) / tau2)
            if world == 'line' and on: L -= c * (1 - leaf / nl)
            w.writerow([it, leaf, r['role'], r['argument'], '%.3f' % L, '-2.0', '15.0'] + ['%.3f' % L] * 9 + [350])
