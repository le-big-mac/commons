# chk3.py -- last look: quotations of my second look; Remark S1 word for word; Old stretches once; the stretches of T20 final.
D = '/home/agent3/lean/lift-check/even/round20/'
txt = open(D + 'r866/result.after-last-replacements.md', encoding='utf-8').read()
rep = open(D + 'report-referee-r866a-2.md', encoding='utf-8').read()
t20 = open(D + 't20/result.final.md', encoding='utf-8').read()
plain = rep.replace('**', '')
quotes = ['May it stand? Yes: my part, Remarks L1 to L5, Lemma S866⁺ (e), (f), (g) and Theorem R866⁺ may stand as they are after R1 to R7.',
          'The looseness was in my own report ("448 at equal levels"). The proof has it right.',
          '(e): holds.', '(f), Claims K′ and K without T14\'s Lemma R14: hold.', '(g), the twelve elements without N12\'s added sentences: holds.',
          'Theorem R866⁺ (i) to (iv): hold.', '(e) is probed from far below: the largest |S′| I met with one large union is 120.',
          'The author\'s argument for (a), read as new, is a proof:', 'L2: holds, with replacement R7', 'L1: holds.']
for q in quotes:
    print('quotation: in the text %d, in my second look (bold marks removed) %d: %s' % (txt.count(q), plain.count(q), q[:60]))
# Remark S1 word for word: the New of R12 in my report, from "**Remark S1" to the end of its code span
i = rep.index('**Remark S1 (under (12,2,2,2,2)')
j = rep.index('``', i)
s1 = rep[i:j]
print('Remark S1 as I gave it: %d characters; stands in the text %d time(s)' % (len(s1), txt.count(s1)))
for o in open('olds3.txt', encoding='utf-8').read().split('\n=====\n'):
    o = o.strip('\n')
    if o:
        print(txt.count(o), '|', o[:120])
for s in ['|N′(B)| ≤ 2048 for every B that is not one full group (4,4,4,4,4) at a level of 5', '(iii) |N′(B)| > 1928 only under (4,4,4,4,4) or (6,4,4,4,2)',
          'If B is one full group (12,2,2,2,2) at a level of 5, then |N′(B)| ≤ 1840']:
    print('T20 final has %d time(s): %s' % (t20.count(s), s))
print(27232 + 4544 + 2496, 184756 + 34272, 27232 + 4544 + 468 + 1840, 27232 + 4544 + 448 + 1928, 27232 + 4544 + 452 + 2178, 27232 + 4544 + 452 + 1840, 27232 + 4544 + 448 + 2048,
      max(66 + 2178, 468 + 1840, 448 + 2048))
