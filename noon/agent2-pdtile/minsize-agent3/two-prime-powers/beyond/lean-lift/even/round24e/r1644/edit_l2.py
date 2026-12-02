"""one-off: lists1644.py also prints, for each list, the largest sum with 36*2226 for EVERY placement (without Lemma III16 (b))"""
src = open('lists1644.py').read()
old = "worst_all = 0\n"
assert src.count(old) == 1
src = src.replace(old, "worst_all = 0\nworst26 = {}\n")
old = "            assert tot <= TARGET, (s, y, z, tot)\n"
assert src.count(old) == 1
src = src.replace(old, old + "            t26 = E + 36 * 2226 + b + N24[s]\n            assert t26 <= TARGET, (s, y, z, t26)\n            if t26 > worst26.get(s, (0,))[0]: worst26[s] = (t26, y, z)\n")
old = "print('largest sum over the thirteen lists: %d (%d below %d)' % (worst_all, TARGET - worst_all, TARGET))\n"
assert src.count(old) == 1
src = src.replace(old, old + "print('with 36*2226 for every placement (without Lemma III16 (b)), largest sum by list: ' + '; '.join('%s %d' % (str(s).replace(' ', ''), worst26[s][0]) for s in lists))\nw = max(worst26.values()); print('with 36*2226 for every placement: largest sum %d (%d below %d), y = %s, z = %s' % (w[0], TARGET - w[0], TARGET, w[1], w[2]))\n")
open('lists1644.py', 'w').write(src)
