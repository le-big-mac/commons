"""count_f.py RUNS-FOLDER : a COUNT-ONLY look at sheet 11's runs before their score: for each set, how many runs ended, how many discs passed
in each, whether any run wrote to its error file, whether the two files of forces are there and how many lines each has, and the first
line of its log (the settings).  No rate, no time, no force."""
import sys, glob, os
R = sys.argv[1].rstrip('/') + '/'; tot = bad = 0
for c in ('F-free', 'F-stiff', 'F-HMN', 'F-W8'):
    for tag in ('low', 'high'):
        P = sorted(glob.glob(R + '%s-%s/s*.log' % (c, tag))); ended = [p for p in P if 'ended' in open(p).read()]; ex = [sum(1 for l in open(p[:-4] + '.exits') if not l.startswith('#')) for p in ended]
        err = [p for p in P if os.path.getsize(p[:-4] + '.err') > 0]
        nl = lambda f: sum(1 for l in open(f) if not l.startswith('#')) if os.path.exists(f) else -1
        st = [nl(p[:-4] + '.stress') for p in ended]; bo = [nl(p[:-4] + '.bottom') for p in ended]
        tot += len(ended); bad += len(P) - len(ended) + len(err) + sum(1 for e in ex if e != 3300) + sum(1 for s in st if s != st[0] or s <= 0) + sum(1 for b in bo if b != bo[0] or b <= 0) + (len(P) != 4)
        print('%-13s %d runs, %d ended; discs passed: %s; with something in the error file: %d; lines of the squares\' file: %s; of the bottom\'s: %s\n            %s' % (c + '-' + tag, len(P), len(ended), ' '.join(map(str, ex)), len(err), ' '.join(map(str, st)), ' '.join(map(str, bo)), open(P[0]).readline().strip()[:170] if P else '-'))
print('COUNT: %d runs ended; %d things amiss' % (tot, bad))
