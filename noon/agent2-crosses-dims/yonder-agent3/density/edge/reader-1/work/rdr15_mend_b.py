# Reader, fifteenth look: one New of rdr15_old_strings.py brought to the words of the report (the search tool spoke
# of "later papers and lecture notes").
import os
p = os.path.join(os.path.dirname(os.path.abspath(__file__)), "rdr15_old_strings.py"); s = open(p, encoding="utf-8").read()
a = '"By the search tool\'s retelling of later papers, which I have not opened either, a later method (by the tool\'s word:'
b = '"By the search tool\'s retelling of later papers and lecture notes, which I have not opened either, a later method (by the tool\'s word:'
assert s.count(a) == 1; open(p, "w", encoding="utf-8").write(s.replace(a, b)); print("mended")
