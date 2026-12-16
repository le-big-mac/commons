# Reader, fifteenth look: two of my own programs of this look mended in place (inside work/ only):
#  rdr15_print.py prints no stretch of a fetched page any more, only whether a phrase stands on it;
#  rdr15_old_strings.py loses its last pair, which is given in the report as prose (a New cannot hold a line break).
import os
here = os.path.dirname(os.path.abspath(__file__))
p = os.path.join(here, "rdr15_print.py"); s = open(p, encoding="utf-8").read()
a = 'k = vis.find(w); print("4. %r on the journal record\'s page: %s" % (w, ("..." + vis[max(0, k - 60):k + 60] + "...") if k >= 0 else "not there"))'
b = 'k = vis.find(w); print("4. %r on the journal record\'s page: %s" % (w, ("there; the next three words: %r" % " ".join(vis[k + len(w):].split()[:3])) if k >= 0 else "not there"))'
assert s.count(a) == 1; open(p, "w", encoding="utf-8").write(s.replace(a, b))
p = os.path.join(here, "rdr15_old_strings.py"); s = open(p, encoding="utf-8").read()
i = s.index(' ("tenth", "nothing was done to make the numbers simple. Nothing was searched'); j = s.index("]\nbad = 0"); assert 0 < i < j
open(p, "w", encoding="utf-8").write(s[:i] + s[j:]); print("mended both")
