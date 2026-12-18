# Reader, twenty-fourth look: the two News of my checker brought in line with the report ("here" for the folder, as the page says it).
import os
p = os.path.join(os.path.dirname(os.path.abspath(__file__)), "rdr24_pairs.py"); s = open(p, encoding="utf-8").read()
for a, b in (("at a later look whose report is not in the copy yet):", "at a later look whose report is not here yet):"), ("(the copy's about-this-copy.md says what is wrong there).", "(the folder's about-this-copy.md says what is wrong there).")):
    assert s.count(a) == 1, a; s = s.replace(a, b)
open(p, "w", encoding="utf-8").write(s); print("two News changed")
