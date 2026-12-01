s = open('p6-second-looks.md', encoding='utf-8').read()
def rep(old, new):
    global s
    assert s.count(old) == 1, (s.count(old), old[:60])
    s = s.replace(old, new)
rep('1. REQUIRED (part 5, "Proposition 6 (164; 128 for n_X = 0)").', '1. REQUIRED (part 5: the old numbers 164 and 128 of Proposition 6 under "Mine").')
rep('2. REQUIRED (proof of Proposition 12, "8304 + 164)").', '2. REQUIRED (proof of Proposition 12: the old number 164 in the sum for the row (8,6,4)).')
open('p6-second-looks.md', 'w', encoding='utf-8').write(s)
