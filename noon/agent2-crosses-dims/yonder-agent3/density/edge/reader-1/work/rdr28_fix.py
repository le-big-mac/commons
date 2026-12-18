# Reader, twenty-eighth look: one New of my checker brought in line with the report (true however many suggested changes are taken).
import os
p = os.path.join(os.path.dirname(os.path.abspath(__file__)), "rdr28_old_strings.py"); s = open(p, encoding="utf-8").read()
a = "Two things stand in the reader's words: the first run's columns were not those of the road's last box, and the solver's own warning and the distance of its two objectives are now told."
b = "The changes are in the reader's words; two of them were required: the first run's columns were not those of the road's last box, and the solver's own warning and the distance of its two objectives had not been told."
assert s.count(a) == 1; open(p, "w", encoding="utf-8").write(s.replace(a, b)); print("one New changed")
