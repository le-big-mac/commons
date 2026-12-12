# make-pairs-say.py : the two sentences about the pairs of third and fourth row at neighbouring widths, their figures from
# pairs-6000.txt (made by sieve2p.c); none typed.  Writes pairs-say.txt (two lines: the long one, the short one).
import re
U = '/home/agent2/chomp4/'; W = {}
for line in open(U + 'pairs-6000.txt'):
    m = re.match(r'levels (\d+) \(bite in row (\d)\) and (\d+) \(row (\d)\):', line); a = int(m.group(1)); w = 3000 if a < 4000 else 6000
    for th, na, nb, df in re.findall(r'under 0\.(\d+) of the width: (\d+) and (\d+) pairs, (\d+) held', line): W.setdefault((w, int(th)), []).append((int(na), int(nb), int(df), m.group(2), m.group(4)))
n3 = len(W[(3000, 35)]); n6 = len(W[(6000, 35)]); assert n3 == n6 == 11
assert all(d == 0 for w in (3000, 6000) for th in (30, 35) for (na, nb, d, r1, r2) in W[(w, th)])
mixed = sum(1 for w in (3000, 6000) for (na, nb, d, r1, r2) in W[(w, 35)] if (r1 == '2') != (r2 == '2'))
num = lambda x: '{:,}'.format(x); rnd = lambda x: num(int(round(x, -3)))
def rng(w, th): v = [d for (na, nb, d, r1, r2) in W[(w, th)]]; return num(min(v)), num(max(v))
def size(w, th): return rnd(sum(na for (na, nb, d, r1, r2) in W[(w, th)]) / len(W[(w, th)]))
long_ = ('Where the third row is short, two widths side by side hold exactly the same combinations of third and fourth row among their lost positions, whatever their first bites. Of the %s pairs of neighbouring widths from 5,989 to 6,000 and the %s from 2,989 to 3,000 (%d of the %d set a row-2 width beside a width of the other family), none differs in a single combination with a third row under 0.35 of the width: about %s combinations at 6,000 columns, about %s at 3,000. With the third row under 0.40 of the width they differ in %s to %s combinations of about %s at 6,000 columns (%s to %s of about %s at 3,000); under 0.45, in %s to %s of about %s (%s to %s of about %s).'
         % ({11: 'eleven'}[n6], {11: 'eleven'}[n3], mixed, n3 + n6, size(6000, 35), size(3000, 35), *rng(6000, 40), size(6000, 40), *rng(3000, 40), size(3000, 40), *rng(6000, 45), size(6000, 45), *rng(3000, 45), size(3000, 45)))
short = ('Where the third row is short (under 0.35 of the width), two widths side by side hold exactly the same combinations of third and fourth row among their lost positions, whatever their first bites (at all %d places looked at where two widths stand side by side, near 3,000 and near 6,000 columns).' % (n3 + n6))
open(U + 'reader/pairs-say.txt', 'w', encoding='utf-8').write(long_ + '\n' + short + '\n'); print(long_); print(short)
