"""Reader, second look: the multiset with 496908 read off itself: its reduction's type, and which elements are odd."""
from words21 import conditions
B = [3731716, 2220206, 8453433, 4375359, 2966952, 4231215, 7526166, 8884776, 7345656, 6497856, 1175916, 3440646, 4788156, 646326, 2446236, 5954496, 1475196, 9474306, 8173146, 2057106, 7140786]
L = 4849845
c, s, j, h = conditions([b % L for b in B], L)
odd = set(t for t, b in enumerate(B) if b % 2)
print('ten conditions as worded: %s; j = %s, h = %s; of Y in S7: %d; of Z in S7: %d; odd elements: %s; S5: %s; odd and in S5: %d of %d odd'
      % (all(c.values()), j, h, len(s['Y'] & s['S7']), len(s['Z'] & s['S7']), sorted(odd), sorted(s['S5']), len(odd & s['S5']), len(odd)))
