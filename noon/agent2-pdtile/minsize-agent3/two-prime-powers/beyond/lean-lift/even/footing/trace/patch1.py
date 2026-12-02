import io
p = 'result.tpl.md'; t = io.open(p, encoding='utf-8').read()
R = [
 ("and the chain behind Theorem J24 reaches four of these places and not one, as J24's \"Given\" has it: T24's own table and Lemma R1842 (all three values), the row (18,3) of O21's Lemma S21 and the row (18,3) of T21's Lemma S21 (β(18), through T24's Lemma L213), and, found here and named in no \"Given\" of J24, the row (18,2) of T20's table (β(18)), which Z20's Theorem 7 takes with \"T20's Rules with the numbers of its table\" and which stands behind statement (10), the main row; for three of the four the text itself names a fallback or says that the value is not needed, and Z20 says nothing about it (the sum with T20's fallback is formed here and leaves Z20's numbers as they are).",
  "and the chain behind Theorem J24 reaches four of these places: T24's own table and Lemma R1842 (all three values; the place that J24's \"Given\" names), the row (18,3) of O21's Lemma S21 (β(18), through T24's Lemma L213; J24's limit has it), the row (18,3) of T21's Lemma S21 (β(18), through T21's Theorem 1), and, found here, the row (18,2) of T20's table (β(18)), which Z20's Theorem 7 takes with \"T20's Rules with the numbers of its table\" and which stands behind statement (10), the main row; at each of the four the text that holds the row names a fallback or says that the value is not needed (T24 for every closed row but (18,4,2), for which it names another form), and Z20, through which the fourth is reached, says nothing about it (the sum with T20's fallback is formed here and leaves Z20's numbers as they are)."),
 ("«{{Q¶R16b¶at most 219190 in all}}»", "{{Q¶R16b¶at most 34434 bad signings outside \"sum 0\", at most 219190 in all, and the row is closed with its exact number}}"),
 ("«{{Q¶R10¶46 below 57604}}»", "{{Q¶R10¶46 below 57604}}"), ("(«{{Q¶J18¶none is joined}}»)", "({{Q¶J18¶none is joined}})"), ("(«{{Q¶T19¶- β(2) = 1/2 and β(3), …, β(17)}}»)", "({{Q¶T19¶- β(2) = 1/2 and β(3), …, β(17)}})"), ("(«{{Q¶O21¶*Given: Lemmas B21, D21, E21, S21 with their proofs}}»)", "({{Q¶O21¶*Given: Lemmas B21, D21, E21, S21 with their proofs}})"),
 ("This is the coordinator's list (it had T23 among the takers); I found no further text.", "This is the list of the coordinator's program, in which T23's and J18's sentences are no takings; I found no further text."),
 ("(marked: Lemma S21, Theorem 1, Theorem 2, Proposition 3, and the added Proposition T2)", "(marked: Lemma S21, Theorem 1, Theorem 2, Proposition 3, and two added statements)"),
 ("(marked: Lemma S23, Theorem 1, Theorem 2, the Corollary)", "(marked: Lemma S23, Theorem 1, Theorem 2, the Corollary, and one added statement)"),
]
for a, b in R:
    assert t.count(a) == 1, (t.count(a), a[:60]); t = t.replace(a, b)
io.open(p, 'w', encoding='utf-8').write(t)
b = io.open('build.py', encoding='utf-8').read()
a = "log = []\n"; assert b.count(a) == 1
b = b.replace(a, "V['z20_hits'] = 'in Z20: ' + ', '.join('%s %d times' % (nm, TXT['Z20'].count(s)) for nm, s in (('β(18)', 'β(18)'), ('8984', '8984'), ('\"(18,2)\"', '(18,2)'), ('\"eighteen\"', 'eighteen')))\nlog = []\n")
a = "open('result.md', 'w', encoding='utf-8').write(out)"; assert b.count(a) == 1
b = b.replace(a, "tab = [l for l in out.split('\\n') if l.startswith('| ') and ' → ' in l.split('|')[1]]; assert len(tab) == 16 and sum(l.rstrip().endswith('| yes |') or '| yes (' in l for l in tab) == 8 and sum('| no: ' in l for l in tab) == 8, (len(tab),)\n" + a)
io.open('build.py', 'w', encoding='utf-8').write(b)
