"""R20a: family F for frame24.py: the brief's record lifted to a larger modulus, every element with a residue of its own
at the new prime or the new power (so the count is at least 501954, and Theorem R24 says: exactly).
usage: gen3.py     (writes fam-f.txt)"""
import random

REC = [45270, 45826, 45826, 117603, 117603, 123045, 144075, 159401, 159401, 167160, 176247, 185604, 185604, 210579, 210579,
       237630, 254022, 260715, 261378, 261378, 284727, 303312, 378282, 396867]
N = 467775
rnd = random.Random(77)
lines = []
for q, reps in ((13, 3), (7, 2), (5, 2), (11, 1), (3, 1)):
    for rep in range(reps):
        while True:
            if rep == 0 and q == 13:
                # only the two elements of each pair of equal elements are parted
                seen = {}; B = []
                for x in REC:
                    t = seen.get(x, 0); seen[x] = t + 1
                    B.append(x + N * t)
            else:
                B = [x + N * rnd.randrange(q) for x in REC]
            if q != 3 or (len(set(b % 3 for b in B)) == 3):
                break
        lines.append('F record lifted to Z_%d (times %d), %d | %d | %s' % (N * q, q, rep, N * q, ' '.join(str(b) for b in B)))
with open('fam-f.txt', 'w') as f:
    f.write('\n'.join(lines) + '\n')
print('RESULT: fam-f.txt written with %d multisets' % len(lines))
