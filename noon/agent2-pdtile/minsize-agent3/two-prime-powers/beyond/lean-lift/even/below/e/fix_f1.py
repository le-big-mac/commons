"""One-off edits of text_f.src.md after my own reading of the built text."""
p = "text_f.src.md"; s = open(p, encoding="utf-8").read()
E = [
 ('E2 rests directly on given numbers that no text named to me proves;',
  'E2 rests directly on numbers that the texts named to me take as given;'),
 ('in both final texts (text a: (G-N) with its part 3.2; text b: (G3)), in lines that no referee of theirs is said to have read as new, and in T200\'s step (ii′), in a line added after its second looks.',
  'in both final texts (text a: (G-N) with its part 3.2; text b: (G3); whether their second looks read these lines I did not look up), and in T200\'s step (ii′), in a line added after its second looks and read by nobody.'),
 ('the identity of N\'s N′ with R\'s is now in both texts of Theorem L (unread lines);',
  'the identity of N\'s N′ with R\'s is now in both texts of Theorem L;'),
 ('For the others I found no proof in the nine texts; what I searched is this: the "Given" lines quoted here, and the strings of part 5.',
  'The others are taken as given by every text named to me that takes them (T24\'s bracket, T200\'s (4), the two "Given" of Theorem L); I searched no text for a proof of them.'),
 ('"{{f:T:EB|none above b(m); equal to b(m) at m = 1, 2, 3, 4, 5, 6, 8}}", over 289981 multisets on small moduli.',
  '"{{f:T:EB|exact counts over 289981 multisets}}" on small moduli: "{{f:T:EB|none above b(m); equal to b(m) at m = 1, 2, 3, 4, 5, 6, 8}}".'),
 ('every limit point of β(m)·√m lies between √(2/π) and (5/4)·√(2/π) along the even m,',
  'every limit point of β(m)·√m lies between √(2/π) and (5/4)·√(2/π) along the even m (both sides of L1\'s Statement 2 (b) for c_m·√m),'),
 ('(rounded up; the two texts of Theorem L have the first rounded to the nearest and with 1 added)',
  '(rounded up; text a has the first as {{f:T:L2a|0.249169}}, text b as {{f:T:L2b|1.249170}} for b(m)/Z(m))'),
 ('(my program: text a {{q:abc_a}}, text b {{q:abc_b}}; the coordinator and both my referees found the same)',
  '(my program: text a {{q:abc_a}}, text b {{q:abc_b}}; the coordinator found the same, and both my referees found it of the revised copies that they read)'),
 ('`build_f.py` with `text_f.src.md` (this text).', '`build_f.py` with `text_f.src.md` (this text), `fix_f1.py` (edits after my own reading).'),
]
for old, new in E:
    assert s.count(old) == 1, (old[:60], s.count(old)); s = s.replace(old, new)
open(p, "w", encoding="utf-8").write(s)
print("RESULT fix_f1 done")
