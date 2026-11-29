# First copy: the test copy's two row runs merged (largest values met per split, numbers of multisets analysed), from its output files.
import re
tot = {}
for f in ('tests/rows14-seed11.out', 'tests/rows14b-seed12.out'):
    for l in open(f):
        m = re.match(r"split \(([\d, ]+)\): starts (\d+), multisets analysed (\d+) \(split at level 2: (\d+)\); largest met: II\\F0 (\d+) \(row (\d+)\), III\\F0 (\d+) \(row (\d+)\), N' (\d+), Bad\\F0 (\d+) \(row (\d+)\), bad signings (\d+)", l)
        if m:
            k = tuple(int(x) for x in m.group(1).split(',') if x.strip())
            v = [int(x) for x in m.groups()[1:]]
            t = tot.setdefault(k, [0] * 11)
            t[0] += v[0]; t[1] += v[1]; t[2] += v[2]
            for i in (3, 5, 7, 8, 10):
                t[i] = max(t[i], v[i])
            t[4], t[6], t[9] = v[4], v[6], v[9]
print('splits:', len(tot), '; multisets analysed:', sum(t[1] for t in tot.values()), '; of them split at level 2:', sum(t[2] for t in tot.values()), '; starts:', sum(t[0] for t in tot.values()))
print('largest N\' met over all:', max(t[7] for t in tot.values()), '; largest number of bad signings met:', max(t[10] for t in tot.values()))
for k in sorted(tot, key=lambda k: (-k[0], -k[1] if len(k) > 1 else 0)):
    t = tot[k]
    print('| %s | %d / %d | %d / %d | %d / %d | %d |' % (str(k).replace(' ', '').replace(',)', ')'), t[3], t[4], t[5], t[6], t[8], t[9], t[1]))
