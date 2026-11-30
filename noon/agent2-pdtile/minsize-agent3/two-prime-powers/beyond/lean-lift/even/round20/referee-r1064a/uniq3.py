# referee, third look: the Old stretches stand exactly once in the text after the last replacements; my offered replacements of the second look.
t = open('/home/agent3/lean/lift-check/even/round20/r1064/result.after-last-replacements.md', encoding='utf-8').read()
olds = ['(the referee\'s count at its second look; its first report had "each case bound … except 602", which was wider than its counts)',
        'on (β) they take no sentence of a proof']
for o in olds: print(t.count(o), '|', ('`' in o), '|', o)
made = ['at most 672 crude; the rest, at least 216 on the first road and 240 on the road U, paid in the column N′',
        '(Lemma A\'s 828 is what its own proof can give)', '820 and, by the first referee\'s second look, 828 (Remark E3)',
        'the 828 of the pair with four patterns', 'so that Lemma B⁺ can be given two statements of T14 in place of the sentence of the proof',
        'of which at most 672 are crudeness of T20\'s column for its own set; the rest, at least 216 on the first road and at least 240 on the road U, is the difference of the two sets: in the multiset with 5184, 240 signings of III lie in N′(B) and are paid for in the column N′']
for m in made: print('made' if t.count(m) else 'NOT FOUND', t.count(m), '|', m[:80])
