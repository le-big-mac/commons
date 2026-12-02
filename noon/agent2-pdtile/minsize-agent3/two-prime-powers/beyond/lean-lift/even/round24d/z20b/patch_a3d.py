"""one-off edit of t_a3d.py: a third way of giving the residues modulo 7: the largest class of D modulo 25 gets different
residues 1, 2, ..., the other elements of D the residue 0 (this is the structure (c) when the sizes are (6,1,1,1,1), and
near misses of it for the other lists)"""
s = open('t_a3d.py').read()
old = "    m7 = rng.choice(('pal', 'pal', 'seven'))\n    if m7 == 'seven': d7 = [pos % 7 for pos in range(10)]; rng.shuffle(d7)\n"
new = '''    m7 = rng.choice(('pal', 'pal', 'seven', 'big', 'big'))
    if m7 == 'seven': d7 = [pos % 7 for pos in range(10)]; rng.shuffle(d7)
    elif m7 == 'big':
        cnt = {}
        for x in d5: cnt[x % 25] = cnt.get(x % 25, 0) + 1
        top = max(cnt, key=lambda c: cnt[c]); d7 = []; nxt = 1
        for x in d5:
            if x % 25 == top: d7.append(nxt % 7); nxt += 1
            else: d7.append(0)
'''
assert old in s
open('t_a3d.py', 'w').write(s.replace(old, new))
