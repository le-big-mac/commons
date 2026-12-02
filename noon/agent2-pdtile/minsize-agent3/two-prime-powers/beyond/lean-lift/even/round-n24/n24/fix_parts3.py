"""one-off: three more wording repairs in the part files (run after fix_parts2.py)"""
def rep(name, pairs):
    s = open(name).read()
    for old, new in pairs:
        assert s.count(old) == 1, (name, old[:70], s.count(old)); s = s.replace(old, new)
    open(name, 'w').write(s)
rep('part4.md', [
 ("two helper scripts of under a second (`fix_f384.py`, `fix_test3.py`) ran while two test chains were running, which made three processes for that moment;",
  "three helper scripts of under a second each (`fix_parts1.py`, `fix_f384.py`, `fix_test3.py`) ran while two test chains were running, which made three processes for those moments;"),
])
rep('part1.md', [
 ("in this last case |N_5(B) \\ F_0| ≤ 8640 + 384 (crude).", "in this last case |N_5(B) \\ F_0| ≤ 8640 (crude)."),
])
rep('part2b.md', [
 ("and K_0 is the only class with at least ten elements (two of them and G need 28 or 30).", "and K_0 is the only class with at least ten elements (two of them and the rest of G need at least 26)."),
])
print('ok')
