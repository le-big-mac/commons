s = open('saquotes.py').read()
old = " ('below/report-referee-sab.md', 'In my part the text stands: Lemma A5, Lemma A6, Proposition A7 (b), (c), (d) and Theorem A are proved as written, given the lemmas they name'),\n"
assert s.count(old) == 1
new = ''' ('below/report-referee-sab.md', "In my part the text stands: Lemma A5, Lemma A6, Proposition A7 (b), (c), (d) and Theorem A are proved as written, given the lemmas they name (`kconst/one`'s Lemmas N and R, P2's Lemma J (ii) and J′, `root/one`'s Lemma B and the tail) and given Lemma A4 and Direct from the first half, which were not mine to referee."),
 ('below/report-referee-saa-2.md', "The revision is sound in its mathematics: every one of my six changes is made, the new proofs hold, and the rows of Theorem B come out again with my own tables for the prime powers."),
 ('below/report-referee-sab-2.md', "The revision stands in what it proves: my changes are made, the tail from 38 and NP*(36) = 115552024 hold, U°(m) is proved by the proof of Theorem A, and Proposition A7 (0) and both examples of two least divisors hold."),
 ('below/report-referee-sac-2.md', "the new numbers all hold by my own program, and none of my changes made a neighbouring sentence false."),
 ('kconst/two/result.md', 'at least two i with ρ_i ≥ 1 and at least two with γ_i ≥ 1'),
 ('kpairs/p2/result.final.md', 'Let L be odd, p ≠ q primes ≥ 5, p^a·q^b | L (a, b ≥ 1), d = p^a·q^b, k = k(d)'),
 ('kpairs/p2/result.final.md', 'integers if a is integral'),
'''
s = s.replace(old, new)
open('saquotes.py', 'w').write(s)
a = open('asm2.py').read()
old = "out += open('part10-changes.md').read().rstrip('\\n') + '\\n'\n"
assert a.count(old) == 1
a = a.replace(old, old + "out += '\\n' + open('part11-last.md').read().rstrip('\\n') + '\\n'\n")
open('asm3.py', 'w').write(a)
