#!/bin/bash
# one-off: make the second versions (additive: case C and family C) with sed, no Python
cd /home/agent3/lean/lift-check/even/round24b/referee-h24a/
cp reflib.py reflib2.py
cp refrun.py refrun2.py
# reflib2: the branch for case C before the last check
awk '{
 if ($0 ~ /^    if case != .heavy.:/) {
  print "    elif case == \x27C\x27:";
  print "        # not a statement of the text as such: Statement 1 (b), the paragraph \"When T\x27\x27 is empty\" (which does not use (beta)),";
  print "        # and the cover of Statement 2 (b) when no level below i is live (the referee\x27s remark)";
  print "        need(all(tot_all[k] == 0 for k in range(i + 1, a5 + 1)), \x27case C / Statement 1 (b): a signing at a higher exponent of 5\x27, B, n)";
  print "        need(len(Tpp) == 0, \x27case C: T\\\x27\\\x27 not empty\x27, B, n)";
  print "        need(lows == [i], \x27case C: a pure signing at another level\x27, B, n)";
  print "        lowlive = [k for k in range(1, i) if live[k]]";
  print "        U = union(pure[i], A)";
  print "        info[\x27lowlive\x27] = len(lowlive)";
  print "        info[\x27beyond\x27] = len(Np) - len(U)";
  print "        if not lowlive:";
  print "            need(len(U) == len(Np), \x27case C without a live level below i: N\\\x27 is not Pure with A\x27, B, n)";
  print "            need(len(Np) <= P + 2056 and len(Np) <= 3736, \x27case C without a live level below i: above 3736\x27, B, n)";
  print "        else:";
  print "            low = union(*[mixed[k] for k in lowlive])";
  print "            need(subset(Np, union(U, low)), \x27case C: a signing outside Pure, A and the lower live levels\x27, B, n)";
  print "            info[\x27Xj\x27] = len(low)";
 }
 print $0 }' reflib.py > reflib2.py
sed -i 's/^from reflib import analyse, Refuted, v5/from reflib2 import analyse, Refuted, v5/' refrun2.py
sed -i "s/^            elif lower == 'j2':/            elif lower == 'u1':\n                assert 5 <= ng <= 20\n                pre = (g % 5) + 5 * (g \/\/ 5)\n            elif lower == 'j2':/" refrun2.py
awk '{
 if ($0 ~ /^    if fam == .top.:/) {
  print "    if fam == \x27C\x27:";
  print "        pool = bycase[\x27C\x27]";
  print "        while True:";
  print "            if rng.random() < 0.5:";
  print "                full, outside, g = rng.choice(sorted(pool, key=lambda s: -tool1(s[0], s[1]))[:12])";
  print "            else:";
  print "                full, outside, g = rng.choice(pool)";
  print "            ng = len(full) + g";
  print "            if a5 >= 3:";
  print "                i = 3; lower = rng.choice([\x27none\x27, \x27u1\x27, \x27u1\x27] + ([\x27j1\x27, \x27j2\x27] if ng == 5 else []))";
  print "                break";
  print "            elif ng == 5:";
  print "                i = 2; lower = \x27j1\x27";
  print "                break";
  print "        groups = groups_of(full, outside, g)";
  print "        five, classes, grp = place5(groups, i, lower, lambda s: \x27same\x27)";
  print "        if rng.random() < 0.5:";
  print "            gcl = [[e for c in gg for e in c] for gg in grp]";
  print "            r7 = res7_modes(gcl, None)";
  print "        else:";
  print "            r7 = res7_modes(classes, None)";
  print "        cols = other_res(len(five), r7)";
  print "        return assemble(five, cols), \x27C-\x27 + lower + str(i)";
 }
 print $0 }' refrun2.py > refrun2.tmp && mv refrun2.tmp refrun2.py
sed -i "s/d = bytag.setdefault(key, {'count': 0, 'N': 0, 'Tpp': 0, 'Xj': 0, 'Thigh': 0, 'A': 0, 'withj': 0})/d = bytag.setdefault(key, {'count': 0, 'N': 0, 'Tpp': 0, 'Xj': 0, 'Thigh': 0, 'A': 0, 'withj': 0, 'beyond': 0, 'nolow': 0})\n    d['nolow'] += 1 if info.get('lowlive') == 0 else 0\n    d['beyond'] = max(d['beyond'], info.get('beyond', 0))/" refrun2.py
sed -i "s/a = agg.setdefault((tag, case), {'count': 0, 'structures': 0, 'N': 0, 'Tpp': 0, 'Xj': 0, 'Thigh': 0, 'A': 0, 'withj': 0})/a = agg.setdefault((tag, case), {'count': 0, 'structures': 0, 'N': 0, 'Tpp': 0, 'Xj': 0, 'Thigh': 0, 'A': 0, 'withj': 0, 'beyond': 0, 'nolow': 0})\n    a['beyond'] = max(a['beyond'], d['beyond']); a['nolow'] += d['nolow']/" refrun2.py
diff reflib.py reflib2.py | head -30; diff refrun.py refrun2.py | head -60
