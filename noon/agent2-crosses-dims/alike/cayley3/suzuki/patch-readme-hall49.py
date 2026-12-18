"""patch-readme-hall49.py -- into the write-up's maker (17 December 2026, evening): the third sheet (solvable groups whose order 7 divides exactly
twice) with its score and what it means, and the "In short" brought up to date.  Every pattern asserted once.  Run once; then
make-readme-sz8.py."""
import ast
D = '/home/agent2/cayley-census/cubic/suzuki/'; p = D + 'make-readme-sz8.py'; s = open(p, encoding='utf-8').read(); assert 'hall49' not in s
add_code = r'''H49 = rd('hall49.tally.out'); hm = re.search(r'in all (\d+) such cases; with an order that 3 does not divide: (\d+); on the ring: (\d+); on the plane: (\d+)', H49); h49o = sorted({int(x) for x in re.findall(r'order (\d+) \(3', H49)})
h49n = dict(((a, b), int(c)) for a, b, c in re.findall(r'(?m)^(ring|plane), kind (I+): (\d+) cases', H49)); assert hm and hm.group(2) == '0' and hm.group(3) == '0' and h49o == [12, 72] and len(h49n) == 4 and 'cases on which the two primes disagree: 0' in H49
h49k = re.search(r'2352 points; elements of 7-power order: 49 \(a normal Sylow 7-subgroup, abelian\); elements commuting with all of them: (\d+); so the largest normal subgroup of order prime to 7 has (\d+) elements, the group that moves the cosets (\d+), and the group of the linear parts (\d+)', rd('hall49-known.out')); assert h49k and h49k.group(4) == '12'
sc3 = rd('score-hall49.out').strip(); h3 = rd('expectations-hall49.sha256').strip(); t49 = rd('hall49.times').split(); c7n = len([l for l in rd('hall49-control7.ranks').split('\n') if l]); assert c7n == 848
'''
anchor = "f = lambda x: '{:,}'.format(int(x))\ntxt = f\"\"\"# Is 84 a law?"
old = "## The second 2\n"
new = '''## Solvable groups whose order 7 divides exactly twice

The three filled networks from solvable groups all have a 3 in their number of points. For the smallest, where 7 divides the order
twice, the 3 is forced, and so is the second 2. The argument (mine, of the evening; read by nobody; it is the head of `hall49.py`): let G
be solvable with 49 dividing |G| and 343 not, and N its largest normal subgroup whose order 7 does not divide. G/N has no normal
subgroup of order prime to 7 but 1, so its largest nilpotent normal subgroup P is a 7-group that holds everything commuting with it;
if P had 7 elements, G/N modulo P would lie in the 6 automorphisms of P and 49 could not divide the order; so P has 49 elements, the
ring Z_49 or the plane F_7^2, and G/N is P with a group H of automorphisms of P whose order 7 does not divide (Schur and Zassenhaus).
The subgroup K over H has 49 cosets and 7 does not divide |K|; by the lemma a filled Cayley graph of G gives a 49 by 49 matrix with the
roots; and the three steps move the 49 cosets as maps v -> L v + t of P that together move any point to any other, with linear parts L
that generate a group of order prime to 7. The list is finite: {f(h49n[('ring', 'I')] + h49n[('ring', 'II')])} cases on the ring and {f(h49n[('plane', 'I')] + h49n[('plane', 'II')])} on the plane (there the first map is
brought to one of three standard forms). The sheet `expectations-hall49.md` was sealed before any rank on 49 points (SHA-256 {h3});
the run ({t49[0]} to {t49[1]} UTC; before it the same making on 7 points gave the {c7n} cases of `hall7.py`, none short); the scorer's lines:

```
{sc3}
```

What they mean. No case on the ring has the roots. On the plane {f(hm.group(4))} cases are short modulo both primes and move any point to any
other, and in every one the linear parts generate a group of {h49o[0]} or {h49o[1]} elements. So G/N has 49 x {h49o[0]} or 49 x {h49o[1]} elements, and that
number divides |G|. **If the argument is right: a filled Cayley graph with three neighbours of a solvable group whose order 343 does
not divide has a multiple of 588 = 4 x 3 x 49 points; for such groups 84 is a law.** The known network of 2,352 points fits
(`hall49-known.py`, from its file): its Sylow 7-subgroup is normal, with 49 elements; {h49k.group(1)} elements commute with it, so N has {h49k.group(2)}
elements, G/N has {h49k.group(3)}, and the linear parts make a group of {h49k.group(4)}. A short rank is no proof that the roots are there, so the {f(hm.group(4))} cases are
candidates and no more; the statement needs only the full ranks of the others. The other two filled networks from solvable groups,
of 57,624 and 259,308 points, have 7 four times in their number of points and are outside this section.

## The second 2
'''
old_s = '''So a counter-example to "84" must have a multiple of 49 points, or come from a group that is not solvable and whose order 3 does not
divide: one built on a Suzuki group and not Sz(8) itself. Whether 84 is a law is still open.'''
new_s = '''- **Solvable groups, two 7s.** If G is solvable and 49 divides its order and 343 does not, a filled Cayley graph of G with three
  neighbours has a multiple of 588 = 4 x 3 x 49 points (a third sealed sheet, of the evening; its argument nobody has read). Three
  known filled networks do come from solvable groups (2,352, 57,624 and 259,308 points).

So a counter-example to "84" must have a multiple of 343 points, or come from a group that is not solvable and whose order 3 does not
divide: one built on a Suzuki group and not Sz(8) itself. Whether 84 is a law is still open.'''
old_2 = "groups 49 divides its order.\" So a filled Cayley graph with three neighbours has a multiple of 28 points or a multiple of 49."
new_2 = "groups 49 divides its order.\" So a filled Cayley graph with three neighbours has a multiple of 28 points or a multiple of 49; and by\nthe section before, if it has a multiple of 49 and not of 343, the group being solvable, it has a multiple of 588 after all: so a\nfilled graph on 14 times an odd number of points has a multiple of 343 points."
old_n = "- That 84 is a law. Groups with 49 dividing their order are not touched"
new_n = "- That 84 is a law. Solvable groups with 343 dividing their order are not touched"
old_f = "`lemma-on-filled.py` and its two print-outs; `derived-series.py` and its print-out;"
new_f = old_f + " `hall49.py` with its cases, ranks,\ntally and times, `hall49-known.py` and its print-out, the sheet `expectations-hall49.md`, its scorer `score-hall49.py` and `ruler-hall49.out`;"
for o in (anchor, old, old_s, old_2, old_n, old_f): assert s.count(o) == 1, o[:60]
t = s.replace(anchor, add_code + anchor).replace(old, new).replace(old_s, new_s).replace(old_2, new_2).replace(old_n, new_n).replace(old_f, new_f); ast.parse(t)
open(D + 'make-readme-sz8.before-hall49.py.txt', 'w', encoding='utf-8').write(s); open(p, 'w', encoding='utf-8').write(t); print('the third sheet is in the maker')
