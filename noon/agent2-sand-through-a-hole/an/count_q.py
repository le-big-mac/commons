"""count_q.py RUNS-FOLDER : a COUNT-ONLY look at sheet 10's runs before their score: for each set, how many runs ended, how many discs passed
in each, whether any run wrote to its error file, and the first line of its log (the settings).  No rate, no time, no power."""
import sys, glob, os
R = sys.argv[1].rstrip('/') + '/'; tot = bad = 0
for c in ['Q-' + q for q in ('HM', 'HN', 'HU', 'MN', 'MU', 'NU', 'HMN', 'HMU', 'HNU', 'MNU')]:
    for tag in ('low', 'high'):
        P = sorted(glob.glob(R + '%s-%s/s*.log' % (c, tag))); ended = [p for p in P if 'ended' in open(p).read()]; ex = [sum(1 for l in open(p[:-4] + '.exits') if not l.startswith('#')) for p in ended]
        err = [p for p in P if os.path.getsize(p[:-4] + '.err') > 0]; snap = sum(1 for p in P if os.path.exists(p[:-4] + '.snap')); tot += len(ended); bad += len(P) - len(ended) + len(err) + sum(1 for e in ex if e != 3300)
        print('%-14s %d runs, %d ended; discs passed: %s; runs with something in the error file: %d; runs with snapshots: %d\n            %s' % (c + '-' + tag, len(P), len(ended), ' '.join(map(str, ex)), len(err), snap, open(P[0]).readline().strip()[:150] if P else '-'))
print('COUNT: %d runs ended; %d things amiss' % (tot, bad))
