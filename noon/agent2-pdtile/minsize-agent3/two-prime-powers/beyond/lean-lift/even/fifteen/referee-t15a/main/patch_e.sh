# inserts the family 'deep' into ref15e.py (a shell patch, no Python)
awk '
/^seed = int\(sys.argv\[1\]\)/ {
  print "def deep(f, rnd):";
  print "    \"\"\"heavy at 7; modulo 5: the ten elements T_7 + b_0 as (2,2,2,2,2) at level 1, S_7 in the class of b_0; at level 2 the pairs stay together and the class of seven is mostly (3,1,1,1,1)\"\"\"";
  print "    ids = list(range(15)); rnd.shuffle(ids); S7 = ids[:6]; T7 = ids[6:]; lay = {}";
  print "    for p, a in f.items():";
  print "        if p == 7: lay[7] = R.heavy_lay(7, a, rnd.randint(1, a), S7, rnd)";
  print "        elif p == 3: lay[3] = R.lay3(a, rnd)";
  print "        elif p == 5:";
  print "            res = [0] * 15; A = T7 + [S7[0]]; cls7 = [A[8]] + S7; rnd.shuffle(cls7)";
  print "            for t in range(4):";
  print "                d2 = rnd.randrange(5); d3 = rnd.randrange(5)";
  print "                for j in A[2 * t:2 * t + 2]: res[j] = t + (5 * (d2 if rnd.random() < 0.93 else rnd.randrange(5)) + 25 * d3 if a >= 2 else 0) % 5 ** a";
  print "            digs = [0, 0, 0, 1, 2, 3, 4] if rnd.random() < 0.6 else [rnd.randrange(5) for _ in range(7)]";
  print "            for j, d in zip(cls7, digs): res[j] = (4 + 5 * d + 25 * rnd.randrange(5)) % 5 ** a";
  print "            lay[5] = res";
  print "        elif rnd.random() < 0.7: lay[p] = R.heavy_lay(p, a, rnd.randint(1, a), rnd.sample(range(15), p - 1), rnd)";
  print "        else: lay[p] = R.rtree(p, a, rnd)";
  print "    return lay";
}
{ print }' ref15e.py > ref15e.tmp && mv ref15e.tmp ref15e.py
sed -i "s/^    lay = R.gen(fam.rstrip('~'), f, rnd)$/    lay = deep(f, rnd) if fam.rstrip('~') == 'deep' else R.gen(fam.rstrip('~'), f, rnd)/" ref15e.py
