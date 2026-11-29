"""Which of the numbers nu, nu', b enter the thirteen-element rows (with II struck for two classes)?"""
import rows26, rows13
class Rec(dict):
    def __init__(self, d, name, log): super().__init__(d); self.name = name; self.log = log
    def __getitem__(self, k): self.log.add((self.name, k)); return super().__getitem__(k)
log = set(); rows13.nu = Rec(rows26.nu, 'nu', log); rows13.nup = Rec(rows26.nup, "nu'", log); rows13.b = Rec(rows26.b, 'b', log)
for s in rows26.parts3(13):
    if s == (11, 1, 1): continue
    before = set(log); II, III = rows13.rowm(s)
    if len(s) == 2: log.clear(); log |= before; _ = [rows13.b[c] for c in s if min(s) > 1]     # II struck: only b enters
for name in ('nu', "nu'", 'b'): print(name, 'used for', sorted(k for n, k in log if n == name))
print('largest size used:', max(k for n, k in log))
