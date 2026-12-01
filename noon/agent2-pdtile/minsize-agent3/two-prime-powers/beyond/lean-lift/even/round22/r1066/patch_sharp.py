"""R1066: adds the form of Remark F' (the last term of T_C counted once) to iiibound.py, t_frame.py and makes ext66b.py.
Each old string must stand exactly once."""
def rep(name, pairs, out=None):
    s = open(name).read()
    for old, new in pairs:
        assert s.count(old) == 1, (name, old[:50], s.count(old)); s = s.replace(old, new)
    open(out or name, 'w').write(s)
rep('iiibound.py', [
 ("import itertools\n", "import itertools, sys\nSHARP = len(sys.argv) > 1 and sys.argv[1] == 'sharp'      # Remark F': when v_Y and v_Z are both below j_X the last term of T_C is counted once, for the lower of the two levels\n"),
 ("    if hY and vY < jX: t += npr * 8 * qb(Z, vY)\n    if hZ and vZ < jX: t += npr * 8 * qb(Y, vZ)\n",
  "    ey = hY and vY < jX; ez = hZ and vZ < jX\n    if SHARP and ey and ez: t += npr * 8 * (qb(Z, vY) if vY <= vZ else qb(Y, vZ))\n    else:\n        if ey: t += npr * 8 * qb(Z, vY)\n        if ez: t += npr * 8 * qb(Y, vZ)\n    if SHARP and ey and ez: assert t <= 16976, (npr, jX, ostar, Y, Z, t)      # both levels below j_X\n"),
 ("assert max(res.values()) == 17104 and res[((6, 2, 2), 2)] == 17104\n",
  "TOP = 17072 if SHARP else 17104\nassert max(res.values()) == TOP and res[((6, 2, 2), 2)] == TOP\n"),
 ("print('ASSERTED: the largest value is 16992 if N\\'(X) is empty ((6,2,2)); 17104 in all",
  "if SHARP: print('WITH THE LAST TERM OF T_C AS IN REMARK F\\':')\nprint('ASSERTED: the largest value is 16992 if N\\'(X) is empty ((6,2,2)); ' + str(TOP) + ' in all"),
])
rep('t_frame.py', [
 ("INF = 99\n", "INF = 99\nimport os\nSHARP = os.environ.get('R1066_SHARP') == '1'      # Remark F': the last term of T_C counted once\n"),
 ("    if hY and vY < jX: rC += npr * 8 * qbZ(vY)\n    if hZ and vZ < jX: rC += npr * 8 * qbY(vZ)\n",
  "    ey = hY and vY < jX; ez = hZ and vZ < jX\n    if SHARP and ey and ez: rC += npr * 8 * (qbZ(vY) if vY <= vZ else qbY(vZ))\n    else:\n        if ey: rC += npr * 8 * qbZ(vY)\n        if ez: rC += npr * 8 * qbY(vZ)\n"),
 ("    assert t <= 17104 and (npr > 0 or t <= 16992), (n, X, Y, Z, t)\n", "    assert t <= (17072 if SHARP else 17104) and (npr > 0 or t <= 16992), (n, X, Y, Z, t)\n"),
])
rep('ext66.py', [
 ("for r, t in zip([0, 27, 54, 9, 18], range(5)):", "for r, t in zip([0, 9, 18, 3, 6], range(5)):"),
 ("Y = six([0, 1, 2], PY_); Z = six([0, 3, 6], PZ_)", "Y = six([0, 1, 2], PY_); Z = six([0, 27, 54], PZ_)"),
 ("assert t <= 17104 and tA <= 2 * 254 * 20 and tB <= 2 * 254 * 8 and tC <= 64 * 38 + 2 * (8 * 20 + 8 * 8)", "assert t <= 17072 and tA <= 2 * 254 * 20 and tB <= 2 * 32 * 8 and tC <= 30 * 160 + 8 * 160 + 2 * 8 * 20"),
 ("(T_A; bound 10160) + %d (T_B; bound 4064) + %d (T_C; bound 2880); the bound of the lemma is 17104", "(T_A; bound 10160) + %d (T_B; bound 512) + %d (T_C; bound 6400); the bound of this order is 17072"),
 ("in the order\nv_Y < v_Z < j_X: X = (6,2,2) at level 3 with its class of six (2,2,2) at level 4,", "in the order\nv_Y < j_X < v_6 < v_Z (this file is ext66.py with other residues modulo 81): X = (6,2,2) at level 2 with its class of six (2,2,2) at level 3,"),
 ("Y = (2,2,2) at\nlevel 1, Z = (2,2,2) at level 2,", "Y = (2,2,2) at\nlevel 1, Z = (2,2,2) at level 4,"),
], out='ext66b.py')
print('patched: iiibound.py, t_frame.py; made ext66b.py')
