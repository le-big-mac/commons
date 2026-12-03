"""One-off: the head said "one level down where they name a statement"; I looked one level down at two texts only."""
p = "text_e.src.md"; s = open(p, encoding="utf-8").read()
E = [
 ('no circle as far as I looked (the "Given" lines, and one level down where they name a statement),',
  'no circle as far as I looked (the "Given" lines of the texts named to me; one level down only the text of 28 November, and sa\'s text by a search),'),
 ('`patch1.py` to `patch6.py` (edits', '`patch1.py` to `patch7.py` (edits'),
]
for old, new in E:
    assert s.count(old) == 1, (old[:60], s.count(old)); s = s.replace(old, new)
open(p, "w", encoding="utf-8").write(s)
print("RESULT patch7 done")
