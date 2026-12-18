import os
p = os.path.join(os.path.dirname(os.path.abspath(__file__)), "rdr25_excess.py"); s = open(p, encoding="utf-8").read()
a = "% (nm, rho, float(rho), over,"; assert s.count(a) == 1; s = s.replace(a, "% (nm, n, rho, float(rho), over,"); open(p, "w", encoding="utf-8").write(s); print("mended")
