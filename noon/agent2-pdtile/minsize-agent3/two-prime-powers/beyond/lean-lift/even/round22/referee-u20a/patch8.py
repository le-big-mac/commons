s = open("chk20.py").read()
old = "        # referee's E5: sums at 11^a 5^k and at 13^c 5^k (k >= 1, top levels live)\n"
new = '''        # (N) of Statement 11 (d): at least four classes modulo 5^k, other than the class of the single elements of the
        # full group of q, have a sum of signs other than 0 (second look)
        for e in Dl:
            k5n = vp(e, 5)
            if k5n >= 1 and toplive(e):
                restn = e // 5**k5n
                for q, lv in ((11, a11), (13, c13), (17, live[17][0] if live.get(17) else None)):
                    if lv and restn == q**lv:
                        gq = {}
                        for b in A: gq.setdefault(b % q**(lv - 1), {}).setdefault(b % q**lv, []).append(b)
                        fulls = [c for c in gq.values() if len(c) == q]
                        singles = [v[0] for c in fulls for v in c.values() if len(v) == 1]
                        cls = {b % 5**k5n for b in singles}
                        sgn = signs_of(idx, 20); csum = Counter()
                        for b, sv in zip(A, sgn): csum[b % 5**k5n] += sv
                        nz = sum(1 for K, v in csum.items() if v != 0 and K not in cls)
                        if len(fulls) != 1 or len(cls) != 1 or nz < 4: bad("(N) (referee): fewer than four classes with a nonzero sum", idx, e, len(fulls), len(cls), nz)
                        STAT["(N) asserted, signings and divisors q^l 5^k (half count)"] += 1
                        STAT["(N): least number of classes with a nonzero sum met"] = min(STAT.get("(N): least number of classes with a nonzero sum met", 99), nz)
'''
assert old in s; s = s.replace(old, new + old)
open("chk20.py", "w").write(s)
