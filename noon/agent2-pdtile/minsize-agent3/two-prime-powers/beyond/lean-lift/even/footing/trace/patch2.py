import io
p = 'result.tpl.md'; t = io.open(p, encoding='utf-8').read()
R = [
 ("T22's Rules say what the letter O is: «{{Q¶T22¶For a class size r let O(r) be a number such that every multiset of r elements has at most O(r) bad signings outside its F_0}}»;", "T22's Rules say what the letter O is: {{Q¶T22¶For a class size r let O(r) be a number such that every multiset of r elements has at most O(r) bad signings outside its F_0}};"),
 ("no circle but the two pairs named above, read in place (part 5).", "no circle but the two pairs named above, read in place (part 4)."),
 ("names J18, J20 or J22 ({{=names_J}}) |", "names J18, J20 or J22 |"),
 ("Named by T23 only ({{=names_O23}}), in its list,", "Named by T23 only, in its list,"),
 ("No \"Given\" stretch of the other 47 texts has", "No \"Given\" stretch of the other {{=n_other}} texts has"),
 ("takes, for 36 of the 44 first splits of twenty elements, the columns of T20's table;", "takes, for the {{=n_oth}} first splits of twenty elements that are not three classes of even sizes, the columns of T20's table ({{Q¶Z20¶and for each of the 36 other 3-splits at most 30688 (T20's columns; the largest is (17,3))}});"),
 ("The texts behind Theorem J24 name of the two R16a's Lemma W20, Remark W20′ (ii), Lemma U18, Facts E18⁺ and E20 and R16b's Lemma E20, neither remark (`last.py`).", "No \"Given\" stretch of the 58 texts names R16a's Remark B or R16b's Remark X (`last.py`); the texts of twenty-four elements that I looked at for it name R16a's Lemma W20 with Remark W20′ (ii), Lemma U18, Facts E18⁺ and E20, and R16b's Lemma E20."),
 ("(10) R20h's Statement 12 → Z20's Theorem 7, directly ({{Q¶R20h¶Z20's Lemma W and Theorem 7 (first sentence)}}, in Statement 6) and through R20a's Theorem R24", "(10) R20h's Statement 12 → Z20's Theorem 7, in its own \"Given\" ({{Q¶R20h¶sentence of Z20's Theorem 7 and the referees' remarks behind it}}), through R20h's Statement 6 ({{Q¶R20h¶Z20's Lemma W and Theorem 7 (first sentence)}}), through R20a's Theorem R24"),
 ("I searched nothing outside the 58 texts, so I cannot say that it stands nowhere else.", "I searched nothing outside the 58 texts, so I cannot say that it stands nowhere else.\n\nThe programs and their outputs are in this folder: `lib58.py` (the list of paths, from the brief), `gv.py` → `gv.json`, `vh.py` → `vh.txt`, `scan2.py`, `stems1.py`, `taint.py` → `taint.json`, `who.py`, `tbl.py`, `into.py`, `graph3.py` → `graph3.json` (`graph.py`, `graph2.py`: two earlier forms of the pattern), `last.py`, `ctx.py` and `pg.py` (reading in place), `build.py` with `result.tpl.md` → `result.md` and `quotes.log`."),
]
for a, b in R:
    assert t.count(a) == 1, (t.count(a), a[:70]); t = t.replace(a, b)
io.open(p, 'w', encoding='utf-8').write(t)
b = io.open('build.py', encoding='utf-8').read()
a = "log = []\n"; assert b.count(a) == 1
b = b.replace(a, "V['n_other'] = len(P) - len({'T20', 'O21', 'T21', 'T22', 'O23', 'T23', 'T24', 'J18', 'J20', 'J22', 'J24'})\nlog = []\n")
io.open('build.py', 'w', encoding='utf-8').write(b)
