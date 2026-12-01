s = open('t_row22.py').read()
old = "NAMED = [(n, sorted(P + P)) for n, P in NAMED]\n"
new = old + "T14X = [97, 97, 127, 127, 298, 298, 469, 469, 481, 481, 500, 500, 870, 870]      # T14's multiset on Z_945 with 4046 bad signings, 3-split (10,2,2)\nNAMED.append((2835, sorted([3 * x for x in T14X] + [1] * 4 + [2] * 4)))             # tripled, with two classes of four equal elements\nNAMED.append((2835, sorted([3 * x for x in T14X] + [1891] * 4 + [1892] * 4)))\n"
assert s.count(old) == 1; s = s.replace(old, new); open('t_row22.py', 'w').write(s)
s = open('t_w18.py').read()
old = "        else: assert wmax <= 2304, ('W18 low', n, A, wmax); cases['P5 <= 140'] += 1"
new = "        else: assert wmax <= 2304 and nN <= 384, ('W18 low', n, A, wmax, nN); cases['P5 <= 140'] += 1"
assert s.count(old) == 1; s = s.replace(old, new)
old = "  Fact E18+ / Lemma U18 (I) as used in Lemma S64:"; new = "  side check, not used by my proofs (R16a's Fact E18+ and Lemma U18 (I)):"
assert s.count(old) == 1; s = s.replace(old, new); open('t_w18.py', 'w').write(s)
print('patched')
