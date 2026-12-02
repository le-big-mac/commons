"""one-off: the sub-table of lists1644.py for (8,4,4,4,4) takes its sums from sbound (it had 770 typed in)"""
src = open('lists1644.py').read()
old = "            key = (F(s, y, z), zc)\n"
assert src.count(old) == 1
src = src.replace(old, "            key = (F(s, y, z), zc, sbound(s, y, z)[0])\n")
old = "    f, zc = key\n    print('   F = %d, column III 36*%d, sum %d: %d placements, e.g. y = %s, z = %s' % (f, zc, E + 36 * zc + f + 770 + N24[s], len(rows[key]), rows[key][0][0], rows[key][0][1]))\n"
assert src.count(old) == 1
src = src.replace(old, "    f, zc, sb = key\n    print('   F = %d, bound for S\\' outside N\\'(B) %d, column III 36*%d, sum %d: %d placements, e.g. y = %s, z = %s' % (f, sb, zc, E + 36 * zc + sb + N24[s], len(rows[key]), rows[key][0][0], rows[key][0][1]))\n")
open('lists1644.py', 'w').write(src)
