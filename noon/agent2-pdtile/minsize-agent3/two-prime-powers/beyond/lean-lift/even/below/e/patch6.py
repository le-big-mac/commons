"""One-off: the fifth place of the head said too much (Corollary 3 states the odd sizes up to 17); put right
in the head, in part 2 (b) and in part 4; one softening in part 1."""
p = "text_e.src.md"; s = open(p, encoding="utf-8").read()
E = [
 ('(5) for the sizes up to 17 and for the even sizes 18 to 24 no text named to me states β(m) < 1/√m: the numbers are given or stated, and the comparison is made here.',
  '(5) for the even sizes up to 24 no text named to me states β(m) < 1/√m: the numbers are given (up to 16) or stated as bounds (18 to 24), and the comparison is made here (for the odd sizes up to 17 Corollary 3 of the text of 28 November states it).'),
 ('among the even sizes and {{n:small.largest_odd}} at m = {{n:small.at_odd}} among the odd ones.',
  'among the even sizes and {{n:small.largest_odd}} at m = {{n:small.at_odd}} among the odd ones. For the odd m ≤ 17 the second way of (c) states the inequality without these numbers. For the even m ≤ 16 no text named to me does (places of "β(m) < 1/√m": {{q:search_ineq}}; these are the even sizes from 26 on, the odd sizes, and lists of what is not proved), but for m = 2, where the text of 28 November has "{{f:T:R3|Even m with Ψ(m) < 1/√m: only m = 2.}}"'),
 ('E2 at the even m ≤ 16 rests on these values directly, with nothing between.',
  'E2 at the even m from 4 to 16 rests on these values directly, with nothing between.'),
 ('and β(m) in the text of 28 November (taken from its brief, which I did not open).',
  'and β(m) in the text of 28 November (not defined in the text itself; its Corollary 3 points to its brief, which I did not open).'),
 ('`patch1.py` to `patch5.py` (edits', '`patch1.py` to `patch6.py` (edits'),
]
for old, new in E:
    assert s.count(old) == 1, (old[:60], s.count(old)); s = s.replace(old, new)
open(p, "w", encoding="utf-8").write(s)
p = "quote_e.py"; s = open(p, encoding="utf-8").read()
old = 'Q["search_cm"] ='
new = 'Q["search_ineq"] = ", ".join(f"{k}: {v}" for k, v in table("β(m) < 1/√m").items())\nQ["search_cm"] ='
assert s.count(old) == 1; open(p, "w", encoding="utf-8").write(s.replace(old, new))
print("RESULT patch6 done")
