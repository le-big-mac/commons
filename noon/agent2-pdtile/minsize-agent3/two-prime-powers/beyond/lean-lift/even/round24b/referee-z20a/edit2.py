# one-off edit of my own full20.py: a second way of drawing the 3-tree ("one class parts at each level", the best split first), used six times in ten
s = open('full20.py').read()
old = '''    rec(list(range(20)), 1, k)
    return r, nodes
'''
new = '''    if rnd.random() < 0.4:
        rec(list(range(20)), 1, k)
        return r, nodes
    # one class parts at each level: the largest class that has not parted (ties at random), by its first (best) split, or by a random one
    classes = []; j = 0
    dig = rnd.sample(range(3), 3)
    for d, c in zip(dig, k):
        sub = list(range(j, j + c)); j += c
        for x in sub:
            r[x] += d
        classes.append(sub)
    nodes.append((1, list(range(20)), [list(c) for c in classes]))
    for level in range(2, depth + 1):
        cand = [c for c in classes if len(c) >= 3]
        if not cand:
            break
        top = max(len(c) for c in cand)
        c = rnd.choice([c for c in cand if len(c) == top]) if rnd.random() < 0.8 else rnd.choice(cand)
        sp = SPL[len(c)][0] if rnd.random() < 0.8 else rnd.choice(SPL[len(c)])
        dig = rnd.sample(range(3), len(sp)); subs = []; j = 0
        for d, cnt in zip(dig, sp):
            sub = c[j:j + cnt]; j += cnt
            for x in sub:
                r[x] += d * 3 ** (level - 1)
            subs.append(sub)
        if len(subs) == 3:
            nodes.append((level, list(c), subs))
        classes.remove(c)
        classes += [s_ for s_ in subs if len(sp) > 1]
        if len(sp) == 1:
            classes.append(c)
    return r, nodes
'''
assert old in s
s = s.replace(old, new)
open('full20.py', 'w').write(s)
