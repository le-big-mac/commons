# adds to even_r.py the family 'three': every class has counts of one parity on its three subclasses modulo 9,
# so that every class has a part bad at 9 and the multiset has signings of III
s = open('even_r.py', encoding='utf-8').read()
old = "if __name__ == '__main__':"
new = '''def three(rng, mrange):
    while True:
        n = rng.choice([9, 9, 9, 27, 45, 63]); ncl = rng.choice([2, 3, 3]); cls3 = rng.sample(range(3), ncl); el = []
        for t in cls3:
            par = rng.randrange(2)
            for i in range(3):
                cnt = par + 2 * rng.choice([0, 0, 1, 1, 2] if par == 0 else [0, 0, 0, 1])
                for _ in range(cnt):
                    r9 = t + 3 * i
                    if n == 9: el.append(r9)
                    elif n == 27: el.append(r9 + 9 * (rng.randrange(3) if rng.random() < 0.1 else 0))
                    else: el.append(crt([r9, 1 if rng.random() < 0.1 else 0], [9, n // 9], n))
        if len(el) % 2 or not (mrange[0] <= len(el) <= mrange[1]): continue
        if len(set(b % 3 for b in el)) < 2: continue
        return n, el

if __name__ == '__main__':'''
assert s.count(old) == 1
s = s.replace(old, new)
old2 = "gen = {'nine': nine, 'random': C.randomcase, 'planted': C.planted, 'plantedD': C.plantedD}[fam]"
assert s.count(old2) == 1
s = s.replace(old2, "gen = {'nine': nine, 'three': three, 'random': C.randomcase, 'planted': C.planted, 'plantedD': C.plantedD}[fam]")
s = s.replace("FAMILY in: nine, random, planted, plantedD, big", "FAMILY in: three, nine, random, planted, plantedD, big")
open('even_r.py', 'w', encoding='utf-8').write(s)
print('patched')
