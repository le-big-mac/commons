"""R884: the last replacements after the second looks.  Each Old of the two referees' replacements is asserted to stand exactly
once in the frozen text (result.as-at-second-look.md) and exactly once in the part that carries it, and is replaced word for word;
then the sentences on who has read what, and on the other texts, are brought up to date (each old stretch asserted to stand once)."""
FROZEN = open('result.as-at-second-look.md', encoding='utf-8').read()
parts = {f: open(f, encoding='utf-8').read() for f in ['part0.md', 'part1.md', 'part2.md', 'part4.md', 'part6.md', 'part7.md', 'part8.md', 'assemble2.sh']}
def rep(f, old, new, frozen=True):
    if frozen: assert FROZEN.count(old) == 1, ('not exactly once in the frozen text', old[:70])
    assert parts[f].count(old) == 1, ('not exactly once in ' + f, old[:70])
    parts[f] = parts[f].replace(old, new)
REF = []   # the referees' replacements, word for word: (name, part, Old, New)
REF.append(('R-1 (required)', 'part1.md', r'''**for the numbers 800 and 34044 only**''', r'''**for the numbers 800, 34044 and 34016 only**'''))
REF.append(('R-2 (required)', 'part1.md', r'''they occur in rows whose unions of two classes have more than twelve elements''', r'''they can occur only in a row in which two of the three unions of two classes have more than twelve elements (a signing of S′ has two differences of sums other than 0, and Fact E applies to each of the two unions; one count, for the row (12,4,4): part 7)'''))
REF.append(('R-3 (offered)', 'part1.md', r'''(the referee has "exactly if"; I prove and use this direction only)''', r'''(the referee had "exactly if" and takes the other direction back at its second look: it is not proved, and it would need that S′, N′(B), E and III do not overlap; I prove and use this direction only)'''))
REF.append(('R-4 (offered)', 'part2.md', r'''and 26656 + 4512 + 2288 = 33456; under''', r'''and 26656 + 4512 + 2288 = 33456, which occurs (Remark X); under'''))
REF.append(('R-5 (offered)', 'part1.md', r'''in the referee's 7443 multisets on larger moduli''', r'''in the referee's 7443 multisets, on Z_15 and on larger moduli'''))
REF.append(('R-6 (offered)', 'part1.md', r'''the largest |S′ ∪ N′| is 2122 under (4,4,4,4,4) and 2032 under (12,2,2,2,2)''', r'''the largest |S′ ∪ N′| is 2122, under (4,4,4,4,4); outside (4,4,4,4,4) it is 2032, under (12,2,2,2,2)'''))
REF.append(('R-7 (offered)', 'part1.md', r'''its row (10,6,4) has since been lowered by its Lemma P106′''', r'''its row (10,6,4) has since been lowered by its Lemma P106′ and its Remark R4′'''))
REF.append(('R-8 (offered)', 'part1.md', r'''My referee held the two against each other''', r'''My referee held this text against the 34402, at its first look in that referee's report and at its second look in T20's final form'''))
REF.append(('O1 (offered)', 'part1.md', r'''(every signing of S′ in this row is bad only where 5 divides)''', r'''(a signing of S′ in this row is bad at 3^(j_0)·e, 3 ∤ e, only if 5 | e)'''))
REF.append(('O3 (offered)', 'part1.md', r'''*Given: Lemma T; Lemma G (i), (iii); (8.3); the fact on one element; β(4); T16's Lemma S8 as it stands.*''', r'''*Given: Lemma T; Lemma G (i), (iii); (8.3); the fact on one element; β(4); T16's Lemma S8 as it stands; Lemma P88⁺ with its proof (the three kinds of pairs and its list).*'''))
REF.append(('O4 (offered)', 'part0.md', r'''every signing of S′ in this row is bad only at 3^(j_0)·e with 5 | e, so S′ = ∅ if 5 does not divide the modulus''', r'''a signing of S′ in this row is bad at 3^(j_0)·e, 3 ∤ e, only if 5 | e, so S′ = ∅ if 5 does not divide the modulus'''))
for name, f, old, new in REF:
    rep(f, old, new); print('%s: the Old stands exactly once in the frozen text and in %s; replaced word for word' % (name, f))
import json
json.dump([(n, o, w) for n, f, o, w in REF], open('last_repl.refs.json', 'w', encoding='utf-8'), ensure_ascii=False)
UP = eval(open('uptodate.txt', encoding='utf-8').read())   # (part, old, new): the sentences brought up to date
for f, old, new in UP:
    rep(f, old, new, frozen=False); print('brought up to date in %s: %s ...' % (f, old[:60].replace('\n', ' ')))
for f in parts: open(f if f != 'assemble2.sh' else 'assemble3.sh', 'w', encoding='utf-8').write(parts[f])
print('parts written; assemble3.sh written')
