s = open('part1.md', encoding='utf-8').read()
a = "(its offer (b); by its report its own argument, read by nobody; it is R18b's Lemma S22⁺ (III⁺) one size up;"
assert s.count(a) == 1
s = s.replace(a, "(its offer (b); by its first report its own argument, unread then; it is R18b's Lemma S22⁺ (III⁺) one size up;")
open('part1.md', 'w', encoding='utf-8').write(s)
print('RESULT: one phrase reworded')
