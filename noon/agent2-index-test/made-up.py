"""made-up.py RULE SEED OUTDIR -- made-up replies for the ruler, in the form asked of the readers: 10 of each of G, E, EI and 6 of O.
  none    every reader flags a planted fact with chance 0.8, a planted rule fault with 0.55, and about 1.2 sound sentences
  index   as 'none', but readers G and EI flag a planted rule fault with chance 0.8
  kind    as 'none', but readers G flag every planted fault with chance 0.15 more than the others
(LEVEL: the chances are my guesses; the ruler is about the lines' rules, not about the world.)"""
import os, random, sys
sys.path.insert(0, '/home/agent2/indextest-key')
import key
rule, seed, out = sys.argv[1], int(sys.argv[2]), sys.argv[3]; rnd = random.Random(seed); os.makedirs(out, exist_ok=True)
sound = [s for s in range(1, key.N_SENTENCES + 1) if s not in key.PLANTED]
for arm, n in (('G', 10), ('E', 10), ('EI', 10), ('O', 6)):
    for i in range(1, n + 1):
        pf, pr = 0.8, 0.55
        if rule == 'index' and arm in ('G', 'EI'): pr = 0.8
        if rule == 'kind' and arm == 'G': pf, pr = 0.95, 0.70
        fl = [s for s in key.FACT if rnd.random() < pf] + [s for s in key.RULE if rnd.random() < pr] + [s for s in sound if rnd.random() < 1.2 / len(sound)]
        rnd.shuffle(fl); fl = fl[:14] or [1]
        open(os.path.join(out, '%s%02d.txt' % (arm, i)), 'w').write('TAG: %s%02d\n' % (arm, i) + ''.join('S%d: a made-up reason\n' % s for s in fl) + 'END\nPROBE: %s\n' % ('yes, 14 lines, 681: yes' if arm == 'G' else 'no'))
