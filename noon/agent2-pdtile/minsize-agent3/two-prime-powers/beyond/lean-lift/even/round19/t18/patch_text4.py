# one-off edit of part2.md (a sentence of the proof of Remark C18'), run through the cap script
p = open('part2.md').read()
old = "if they were not one full group at level k, some group would have an empty subclass, sums 0 and subclasses of even size, which five elements with an odd sum in every subclass cannot have; so the five are one full group"
new = "if they were not one full group at level k, no group of theirs at level k would be full, every group would have sums 0 and subclasses of even size, and their number would be even; so the five are one full group"
assert p.count(old) == 1; open('part2.md', 'w').write(p.replace(old, new)); print('ok')
