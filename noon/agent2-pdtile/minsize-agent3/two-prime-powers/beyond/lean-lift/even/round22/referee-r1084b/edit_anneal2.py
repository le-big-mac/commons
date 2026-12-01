s = open('anneal_rf.py').read()
old = "    res = start(rng.choice(['random', 'few', 'few']))\n"
new = "    res = start(rng.choice(['random', 'few', 'known'] if m % 35 == 0 else ['random', 'few']))\n"
assert s.count(old) == 1
s = s.replace(old, new)
old2 = "def start(kind):\n"
new2 = '''KNOWN = [9, 11, 28, 31, 27, 25, 0, 15, 5, 15, 5]   # the multiset of the text's Remark L (1) modulo 35, in the order X, Y, Z
def start(kind):
    if kind == 'known':
        return [r + 35 * rng.randrange(m // 35) for r in KNOWN]
'''
assert s.count(old2) == 1
s = s.replace(old2, new2)
old3 = "    starts.append(best[0])\n"
new3 = "    starts.append(best[0])\n    kinds.append(kind_used)\n"
assert s.count(old3) == 1
s = s.replace(old3, new3)
s = s.replace("starts = []\n", "starts = []\nkinds = []\n")
s = s.replace("    res = start(rng.choice(", "    kind_used = rng.choice(")
s = s.replace("['random', 'few'])\n", "['random', 'few'])\n    res = start(kind_used)\n")
s = s.replace("    print(f'   start {len(starts)}: best count", "    print(f'   start {len(starts)} ({kind_used}): best count")
s = s.replace("best of each start: {sorted(starts)}')", "best of each start: {sorted(zip(starts, kinds))}')")
open('anneal_rf.py', 'w').write(s)
