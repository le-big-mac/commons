"""one-off, after the second looks: mk_result.py gets the time of the text as at the second look, the checks of run (i),
of the order of the files and of the new quotations at their sources"""
m = open('mk_result.py', encoding='utf-8').read()
def sub(old, new):
    global m
    assert m.count(old) == 1, (old[:70], m.count(old))
    m = m.replace(old, new)
sub("there was no background command.' %", "there was no background command. *After the second looks:* `run_i.py`, the edit scripts and this assembling program, each a single foreground run through the wrapper, one at a time.' %")
sub("rep = {'@@H_SECS@@': str(H_SECS),", r'''sec = [ln for ln in rd('result.as-at-second-look.md').split('\n') if ln.startswith('(As returned: assembled')]; assert len(sec) == 1
mm = re.search(r"revised after the two referees' reports and put together at (\d\d:\d\d UTC on [0-9A-Za-z ]+), by command\.\)$", sec[0]); SECOND = mm.group(1)
ri = rd('run_i.out')
assert 'run (i): the three conditions hold; outside sum 0 421330 = 382096 + 8706 + 0 + 30528; |R| = 512; |A(B)| = 1800; pure on both sides 8194; every assertion passed' in ri
assert 'C = [72, 72, 129, 129, 147, 147, 243, 243, 564, 564, 750, 750, 810, 810, 918, 918], Y = [76, 76, 1021, 1021], Z = [671, 671, 671, 671]' in ri
assert os.path.getmtime('run_h.out') < os.path.getmtime('after1644.py') and os.path.getmtime('after2.out') < os.path.getmtime('after1644.py') < os.path.getmtime('after1644.out')
assert os.path.getmtime(EV + 'round24d/z20b/result.final.md') < os.path.getmtime('result.as-returned.md')
assert N_BOTH2 == 130 and N_EQ == 42
QUO2 = [(EV + 'round24e/report-referee-r1644a-2.md', ['I assumed the added theorem wrong and did not break it: Theorem R1644⁺ (the row\'s largest count is 500818) holds as written, given what it names.',
          'One added statement has a gap that one line closes (Lemma W7\'s 128 for the first list).', 'No number of any statement differs from my recomputation, and no assertion of mine failed.', 'Lemma W7 holds with change 1.', 'Lemma S⁺ holds as written.',
          'Holds, each part is what I offered and is said as what it is. Two small changes (4 and 5 below) and one caution on the second footing.', '… and, both of them, on R16a\'s Remark W20′ (ii) (through Lemma III16 (a), and through Z20\'s Lemma B).',
          'The three conditions are not sufficient (referee r1644a\'s count: 421330 with all three). By the proof a multiset with 500818 also has |III°| = 79488, so |Z(C)| = 2208 and C has 3-split (6,6,4) or (10,4,2); |R| = 512; and 8194 signings pure on both sides outside N′(B).',
          "'meets at most four classes' (2218) and 'each of at most six' (2212) are each needed; whether 'at most two classes of more than four elements' is needed is not shown.", 'the use where level i itself has no signing outside F_0',
          'by Lemma E20\'s last clause such a signing needs nine elements of A congruent modulo 7^l, l ≥ l_B, and no class of B modulo 7^(l_B) has more than eight']),
        (EV + 'round24e/report-referee-r1644b-2.md', ['The revised text stands: all six of my changes are made, Theorem R1644⁺ and Lemma S⁺ hold as written, and referee r1644a\'s points hold as written out.', 'No number changes, and Theorem R1644⁺ is not touched by it.',
          'Lemma W7 (Statement 13): needs one line', 'Theorem R1644⁺ (Statement 14): is what I argued; the proof holds as written.', 'Lemma S⁺ (Statement 15): holds as written.',
          'For the five lists whose classes have at most eight elements, E(A) has no signing of the kinds 11, 13. Such a signing needs nine elements of A congruent modulo 7^l, l the first live level of 7 of A (Lemma E20, last clause; l exists by U20\'s Statement 2 (P)). l ≥ l_B, because A lies in one class modulo 7^(l_B − 1). So nine elements of B would lie in one class modulo 7^(l_B). So |R| ≤ W for these lists.',
          'The only laying with W > 0 has Y and Z in the class of twelve. There, 32 of the 232 pairs are the signings with one sign u on all of C and σ(Y) = σ(Z) = 2u. They have five equal sums 4u at 5^i and lie in N′(B).', 'outputs identical to the author\'s files', 'No assertion failed in any run.',
          'a final text of round24d, which I was allowed to read after the reports']),
        (EV + 'round20/r16b/result.final.md', ['if a signing with q = 11 or 13 exists, at least nine elements of B are congruent modulo 7^l, and no signing outside F_0(B) is bad at a power of 7']),
        (EV + 'round20/t20/result.final.md', ['the first step of T(B, i) ("every group at level k lies inside one class c_t") is in T18 and T16']),
        (EV + 'round24d/z20b/result.final.md', ['Statement 3⁰ (so R16a\'s Remark W20′ (ii)'])]
for path_, qs in QUO2:
    t_ = rd(path_)
    for q_ in qs:
        assert q_ in t_, (path_, q_[:60])
        if 'Statement 3⁰ (so' not in q_: assert q_ in src, ('not in my text', q_[:60])
rep = {'@@SECOND@@': SECOND, '@@H_SECS@@': str(H_SECS),''')
open('mk_result.py', 'w', encoding='utf-8').write(m)
print('mk_result.py changed')
