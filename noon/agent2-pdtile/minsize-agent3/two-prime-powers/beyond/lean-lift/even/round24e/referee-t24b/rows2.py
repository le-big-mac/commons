# Referee: do the two states of the author's tables24.py (as returned; as it stands) give the same rows, the same case lists and the
# same (R6'') numbers to the tests that import them?  (Both files are read from the author's folder; nothing is written there.)
import importlib.util, sys
def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m
d = '/home/agent3/lean/lift-check/even/round24e/t24/'
old = load('tab_old', d + 'tables24.as-returned.py')
new = load('tab_new', d + 'tables24.py')
ro, rn = old.rows24(), new.rows24()
print('rows24(): rows', len(ro), len(rn), '; rows that differ in any entry:', sum(1 for a, b in zip(ro, rn) if a != b))
print('L195 lists equal:', old.L195() == new.L195(), old.L195(nn=True) == new.L195(nn=True), '; L213 equal:', old.L213() == new.L213())
Ro, Rn = old.Rules(old.NP, old.OS24), new.Rules(new.NP, new.OS24)
trip = [(x, y, z) for x in range(2, 23, 2) for y in range(3, 23, 2) for z in range(3, y + 1, 2) if x + y + z == 24]
print("R6'' equal on the", len(trip), 'triples:', all(Ro.R6pp(*t) == Rn.R6pp(*t) for t in trip), '; R6 equal:', all(Ro.R6(*t) == Rn.R6(*t) for t in trip),
      '; NU equal:', all(Ro.NU(r) == Rn.NU(r) for r in range(1, 24)))
