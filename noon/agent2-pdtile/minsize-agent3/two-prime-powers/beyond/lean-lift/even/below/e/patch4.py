"""One-off edits (the last): two more checks, one level down at sa, N's "Given" quoted, three trims."""
# ---- quote_e.py
p = "quote_e.py"; s = open(p, encoding="utf-8").read()
old = '    L1r=EV + "below/l1/result.as-returned.md",\n)'
new = '    L1r=EV + "below/l1/result.as-returned.md", SA=EV + "below/sa/result.final.md",\n)'
assert s.count(old) == 1; s = s.replace(old, new)
mark = 'print("RESULT quotations cut:"'
add = '''cut("sa_A_given", "SA", "**Theorem A (the sum).** *Given: Proposition A7; that different fully live divisors have different patterns")
cut("sa_notcovered", "SA", "NOT covered: any m > 200.")
'''
assert s.count(mark) == 1; s = s.replace(mark, add + mark)
old = 'with open("quotes_e.json", "w", encoding="utf-8") as f:'
new = '''udef = "U(m) := ⌊2^m·Σ over the patterns e prime to 3 with need(e) ≤ m of T3(e, m)⌋"
t3def = "T3(e, m) = 2^(1−κ⁺(e))·c\\\\*_(m − 2κ⁺(e) + 2)"
Q["chk_U"] = f"the definition of U(m): places in R {T['R'].count(udef)}, in L1 {T['L1'].count(udef)}; of T3(e, m): in R {T['R'].count(t3def)}, in L1 {T['L1'].count(t3def)}"
print("RESULT", Q["chk_U"])
Q["search_sa"] = "; ".join(f'"{ph}": {T["SA"].count(ph)}' for ph in ["T200", "numbers-200", "T26", "β(m) < 1/√m", "b(18)", "β(18)"])
print("RESULT places in sa's final text:", Q["search_sa"])
i = T["SA"].find("β(m) < 1/√m"); print("RESULT sa's place of the inequality:", T["SA"][max(0, i - 160):i + 60])
with open("quotes_e.json", "w", encoding="utf-8") as f:'''
assert s.count(old) == 1; s = s.replace(old, new)
open(p, "w", encoding="utf-8").write(s)
# ---- arith_e.py
p = "arith_e.py"; s = open(p, encoding="utf-8").read()
old = 'with open("arith_e.json", "w", encoding="utf-8") as f:'
new = '''pc = re.findall(r"X°\\((\\d+)\\) = (\\d+)", t200); ps = re.findall(r"X\\\\\\*\\((\\d+)\\) = (\\d+)", t200)
dc = sorted({int(m) for m, v in pc if circ[int(m)]["b"] != int(v)}); ds = sorted({int(m) for m, v in ps if star[int(m)]["b"] != int(v)})
out["printed"] = dict(circ_sizes=len({m for m, v in pc}), star_sizes=len({m for m, v in ps}), circ_differs=dc, star_differs=ds)
print(f"RESULT numbers X°(m) printed in T200's final text: {len({m for m, v in pc})} sizes, differing from the file at {dc}; X*(m): {len({m for m, v in ps})} sizes, differing at {ds}")
with open("arith_e.json", "w", encoding="utf-8") as f:'''
assert s.count(old) == 1; s = s.replace(old, new)
open(p, "w", encoding="utf-8").write(s)
# ---- text_e.src.md
p = "text_e.src.md"; s = open(p, encoding="utf-8").read()
E = [
 # trims
 ('Who has read T200, in its own words: "{{q:t200_who}}" And: "{{q:t200_nochange}}".',
  'T200 on its own revision: "{{q:t200_nochange}}".'),
 (' The proof of the corollary goes by ranges: "{{q:r3_ranges}}"', ''),
 ('its Statement 6: "{{q:l1_6head}} […]", and:', 'its Statement 6 is given "{{f:l1_6head|the definition of U(r) in R\'s Statement 3 (nothing of its proof); Statements 1, 2, 5}}" and programs, and:'),
 # N's "Given" quoted, not retold
 ('Under N\'s Theorem N (a): sa\'s Lemmas A1, A3 and Proposition A7 (0), bounds from the PROOF of sb\'s Theorem 5 (iii), weights of `kconst/one`, `root/one`\'s (c4), (T6) and §4 (N\'s "Given"; `below/sb/result.final.md`).',
  'Under N\'s Theorem N (a), in the first clauses of its "Given": "{{q:n_given1}}" […]; then bounds "{{f:T:N|from the PROOF of sb\'s Theorem 5 (iii), not from its statement}}", weights of `kconst/one` and `root/one` §4; and: "{{q:n_nokpairs}}" (next: `below/sa/result.final.md`, `below/sb/result.final.md`).'),
 # one level down at sa, and U
 ('One level down I opened the text of 28 November (named to me):',
  'L1\'s U is R\'s U ({{q:chk_U}}). One level down I searched sa\'s final text, which T200\'s (3°) names: its Theorem A begins "{{q:sa_A_given}}", it says "{{q:sa_notcovered}}", and the places of six strings in it are {{q:search_sa}} (the one place of the inequality is in a sentence on what the planner aims at, by my look at it). And I opened the text of 28 November (named to me):'),
 ('*Not opened:* sa, sb, J,', '*Not opened:* sa beyond that search, sb, J,'),
 ('The two hashes of T200\'s number files are those its text prints.',
  'The two hashes of T200\'s number files are those its text prints; the numbers X°(m) and X\\*(m) that its text prints ({{n:printed.circ_sizes}} and {{n:printed.star_sizes}} sizes) are those of the files (differing at: {{n:printed.circ_differs}} and {{n:printed.star_differs}}).'),
 ('The two accounts `report-l2a.md` and `report-l2b.md`: not opened.',
  'The two accounts `report-l2a.md` and `report-l2b.md`: searched for five phrases only (each has the joining sentence too). sa\'s final text: searched for seven strings, not read.'),
 ('Beyond the brief\'s list I opened three files that the texts name: sa\'s `np-star.tsv`',
  'Beyond the brief\'s list I opened files that the texts name: sa\'s final text (by search), sa\'s `np-star.tsv`'),
 ('`patch1.py`, `patch2.py`, `patch3.py` (edits', '`patch1.py` to `patch4.py` (edits'),
]
for old, new in E:
    assert s.count(old) == 1, (old[:60], s.count(old)); s = s.replace(old, new)
open(p, "w", encoding="utf-8").write(s)
print("RESULT patch4 done")
