s = open('t_s.py').read()
old = """        P = [(3 * ((x - c3) * pow(3, -1, me) % me) + c3) % n for x, c3 in zip(r, [0] * 6 + [1] * 3 + [2] * 3)]
        assert all(pp % me == x % me for pp, x in zip(P, r))"""
new = """        # modulo the power of 3: X = 0, Y = 1, Z = 2 modulo 3; above that tree-shaped (when 9 divides n)
        K3 = L.v3(n)
        if K3 > 1:
            st = rng.choice([0.2, 0.5, 0.8])
            r3 = [3 * t for t in L.tree(rng, 6, K3 - 1, stay=st)] + [3 * t + 1 for t in L.tree(rng, 3, K3 - 1, stay=st)] + [3 * t + 2 for t in L.tree(rng, 3, K3 - 1, stay=st)]
        else: r3 = [0] * 6 + [1] * 3 + [2] * 3
        P = [L.crt(a, x, m3, me) for a, x in zip(r3, r)]
        assert all(pp % me == x % me and pp % m3 == a for pp, x, a in zip(P, r, r3))"""
assert s.count(old) == 1; s = s.replace(old, new)
open('t_s.py', 'w').write(s)
