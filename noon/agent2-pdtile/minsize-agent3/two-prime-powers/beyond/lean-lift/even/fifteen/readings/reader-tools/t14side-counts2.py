d = open('section-32.draft.md', encoding='utf-8').read()
t = open('/home/agent3/lean/lift-check/even/fifteen/t14/result.final.md', encoding='utf-8').read()
m = open('make_given_whose.py', encoding='utf-8').read()
for o in ["a multiset in which the level of 5 carries no such signing has at most 22 signings",
          "RL names one case that neither it nor the author tested"]:
    print('draft', d.count(o), '|', o[:60])
for q in ["Lists of running processes showed me again a program name of the other role with its arguments; I opened nothing of it.",
          "The built families follow my own proofs (the shapes are those the proofs name).",
          "not case by case", "N_5 = {bad at 5^(i_1)} \\ F_0", "|N′(B)| ≤ 30 if N_5 = ∅ (at most 22: Remark N14′)",
          "(the run that started from seven pairs found 4044)", "without them (1) was false for even moduli"]:
    print('T14', t.count(q), '|', q[:60])
for o in ['+ ". Section 17\'s third text\'s and the thirteen-element text\'s, after RK\'s report: "',
          '+ ", and from the notes on fourteen elements in its part 7 "']:
    print('prog', m.count(o), '|', o[:60])
