t = open('r11_ref.py').read()
old = '''    if rng.random() < 0.6:
        Kk = [k - (k % 3 ** K3) * 0 for k in Kk]
'''
assert old in t
t = t.replace(old, '')
old2 = '''assert tot == (46428 if what == 'a' else 44028)
'''
new2 = old2 + '''# further classes K of the 3-splits of Remark 10 at level 1 beside the same C (level 2)
tried = 0
while tried < 60:
    s = [(2, 2, 2), (4, 1, 1)][int(rng.integers(0, 2))] if kr == 6 else (4, 2, 2)
    Kk = rand_class(s, 1, 4, 35, rng, pstay=float(rng.choice([0.3, 0.6, 0.85])))
    K = Big(Kk, 2835)
    tried += 1
    if K.j == 1 and K.split == s:
        check10(ci, K, "[random K beside the named C]")
print(f"Remark 10: {n10} pairs so far; {time.time() - t0:.0f} seconds")
'''
assert old2 in t
t = t.replace(old2, new2)
open('r11_ref.py', 'w').write(t)
