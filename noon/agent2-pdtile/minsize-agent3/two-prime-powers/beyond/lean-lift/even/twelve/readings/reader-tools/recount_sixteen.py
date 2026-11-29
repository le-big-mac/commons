"""Reader of round 31, second look: the sixteen-element multiset of the added paragraph, counted from the definition
with the reader's own counter (recount_even_moduli.py), and the two "spread three times as wide" sentences."""
from recount_even_moduli import count
B16 = [15, 15, 66, 66, 78, 78, 81, 81, 87, 87, 114, 114, 128, 128, 133, 133]
c = count(B16, 135, 'SIXTEEN')
print('   15174:', c == 15174, '; of', 2 ** 16, '; 7587/32768:', c * 32768 == 7587 * 65536)
T45 = [5, 22, 26, 27, 29, 38]
print('three times the multiset on Z_45, literally:', sorted(3 * a for a in T45 for _ in (0, 1)), '; the sixteen without the pairs at 128 and 133:',
      sorted(b for b in B16 if b not in (128, 133)), '; equal:', sorted(3 * a for a in T45 for _ in (0, 1)) == sorted(b for b in B16 if b not in (128, 133)))
E15 = [1, 1, 8, 8, 9, 9, 12, 12]
c8 = count(E15, 15, 'EIGHT on Z_15', per_divisor=False)
print('   78:', c8 == 78)
print('three times the eight, shifted by 2, modulo 45:', sorted((3 * a + 2) % 45 for a in E15), '; the twelve on Z_45 without the pairs at 22 and 27:',
      sorted(a for a in T45 for _ in (0, 1) if a not in (22, 27)))
A10 = [2, 9, 15, 18, 20, 21, 22, 31, 33, 39]
print('111 times the ten of section 30, modulo 135:', sorted(111 * a % 135 for a in A10), '; T12\'s ten single elements: [9, 12, 18, 36, 45, 54, 60, 66, 87, 108]:',
      sorted(111 * a % 135 for a in A10) == [9, 12, 18, 36, 45, 54, 60, 66, 87, 108])
