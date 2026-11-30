# referee, second look: every Old stretch of my replacements stands exactly once in the text at the second look.
t = open('/home/agent3/lean/lift-check/even/round20/r1064/result.as-at-second-look.md', encoding='utf-8').read()
olds = [
 'So no finer count inside the proof of Lemma A gives 4944: the step of Lemma A⁺ is needed. (828 itself, with four sign patterns, was not built, by the referee or by me.)',
 'the set that Lemma A\'s own proof counts reaches 820 pairs (above 816), so the step of Lemma A⁺ is needed for 4944.',
 '(Lemma A\'s 828 is near what its own proof can give)',
 'of which at most 672 are crudeness of T20\'s column for its own set and at least 240 are signings of III that lie in N′(B) and are paid for in the column N′',
 'at most 672 crude, at least 240 paid in the column N′',
 'Each case bound of W⁺(A) in Lemma B (2) is attained except the one for N_5(A) = ∅: 526, 536 (counted by me too)',
 '(added there after T14\'s first referee\'s report, in that referee\'s words; it rests there on T14\'s Lemma R14 (ii), which I did not open)',
 '820 (Remark E3)',
 'Remark E3: counted (820, 812, 4872).',
]
for o in olds: print(t.count(o), '|', ('`' in o), '|', o[:90])
