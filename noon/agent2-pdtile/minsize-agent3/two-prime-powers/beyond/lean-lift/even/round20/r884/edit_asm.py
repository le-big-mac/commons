def rep(s, old, new):
    assert s.count(old) == 1, old[:70]
    return s.replace(old, new)
s = open('assemble.sh', encoding='utf-8').read()
s = rep(s, 'and **for a lower class of 3-split (7,1) or (5,2,1) (where O_C = ∅ and the bound comes from the other class) no pair was met: those two lines test nothing.**',
 'and for a lower class of 3-split (7,1) or (5,2,1) no pair was met. (Changed after the report, its change 5: as returned this ended "those two lines test nothing". There is none to meet: such a class has no bad signing at any d with 3^(j_C) | d, so all three kinds are empty when j_C ≤ j_K, and the 560 there reads 0: Remark P88″ (a), asserted in the fifth and sixth runs, (8b) below.)')
s = rep(s, '`tables884.py` goes through the 742 triples of vectors (k_X, k_Y, k_Z) (up to the order of the five classes) and counts the signings',
 '`tables884.py` goes through a list of 742 triples of vectors (k_X, k_Y, k_Z) that covers every triple (the list repeats triples; up to the order of the five classes they are 149: changed after the report, its change 3) and counts the signings')
s = rep(s, '`test_q15.py` takes for each of the 742 triples the multiset on Z_15 with these vectors', '`test_q15.py` takes for each of the 742 triples of the list the multiset on Z_15 with these vectors')
s = rep(s, '*Met or only bounded:* **72, 32, 32, 8 are MET; "no signing with three different sums" held in every count.**',
 '(The "742 triples", the "9 triples" with S′ not empty and the list [(0, 733), (8, 1), (32, 6), (72, 2)] of this output are counts over the list with repeats; up to the order of the five classes: 149 triples, 4 with S′ not empty, [(0, 145), (8, 1), (32, 2), (72, 1)]: `tables884.out` in (6), `census15r.out` in (8d).) *Met or only bounded:* **72, 32, 32, 8 are MET; "no signing with three different sums" held in every count.**')
s = rep(s, '**(6) The arithmetic** (`tables884.out`, whole; long lines cut):', '**(6) The arithmetic** (`tables884.out`, whole, as it stands after the report: the lines for the second form, for each lemma alone, for Remark X′, for the 149 triples and for Remark P88″ are new; long lines cut):')
s = rep(s, 'cut -c1-250 tables884.out', 'cut -c1-330 tables884.out')
sec8 = open('sec8.txt', encoding='utf-8').read()
i = s.index('T\n} > part3.md')
s = s[:i] + sec8 + s[i:]
j = s.index('{ cat part0.md; echo; echo "Written, counted and tested')
s = s[:j] + '''{ cat part0.md; echo; echo "Written, counted and tested between 08:37 UTC on 30 November 2026 (my first command) and 09:30 UTC (by command, when the text as returned was put together). Revised after the referee's report between 10:22 UTC (my first command of the revision) and $(date -u +%H:%M) UTC (by command, when this text was put together)."; echo; cat part1.md; echo; cat part2.md; echo; cat part3.md; echo; cat part4.md; echo; cat part5.md; echo; cat part6.md; echo; cat part7.md; echo; cat part8.md; } > result.md
wc -c result.md part?.md
'''
open('assemble2.sh', 'w', encoding='utf-8').write(s); print('assemble2.sh written')
s = open('assemble2.sh', encoding='utf-8').read()
s = rep(s, 'The 32 for the signings in which Z has the odd sum is not met (the lines "S_Z + S_all").', 'The 32 for the signings in which Z has the odd sum is not met in these three runs (the lines "S_Z + S_all"); after the report it was met, in the fourth run ((8c)).')
open('assemble2.sh', 'w', encoding='utf-8').write(s); print('assemble2.sh patched')
