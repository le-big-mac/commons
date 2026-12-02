"""one-off: after1644.py checks W by enumeration on EVERY laying with W > 0 and on a sample of the others"""
s = open('after1644.py').read()
old = "            if w > 0 and rnd.random() < 0.02: sample.append((y7, z7, w))\n        for y7, z7, w in sample[:25] + [best[1] + (best[0],)]:\n            assert W_brute(t7, y7, z7) == w, (t7, y7, z7)\n"
assert s.count(old) == 1
s = s.replace(old, "            if w > 0 or rnd.random() < 0.003: sample.append((y7, z7, w))\n        for y7, z7, w in sample:\n            assert W_brute(t7, y7, z7) == w, (t7, y7, z7)\n")
old = "(%d layings, %d with W > 0; %d checked by enumeration)' % (str(t7).replace(' ', ''), best[0], best[1][0], best[1][1], n, pos, len(sample[:25]) + 1))"
assert s.count(old) == 1
s = s.replace(old, "(%d layings, %d with W > 0; all of these and %d others checked by enumeration)' % (str(t7).replace(' ', ''), best[0], best[1][0], best[1][1], n, pos, len(sample) - pos))")
open('after1644.py', 'w').write(s)
