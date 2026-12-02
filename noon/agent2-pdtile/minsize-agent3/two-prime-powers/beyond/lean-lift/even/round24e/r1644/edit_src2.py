"""one-off: two credit sentences on Lemma E7 corrected (R1444's Remark W138 and R1244's Remark W584 do have smaller weights)"""
def sub(path, pairs):
    s = open(path, encoding='utf-8').read()
    for old, new in pairs:
        assert s.count(old) == 1, (path, old[:60], s.count(old))
        s = s.replace(old, new)
    open(path, 'w', encoding='utf-8').write(s)
sub('result.src.1.md', [
 ('(R1444 and R1244 have the weight 6 for these signings; the map has "at most 128 of them, weight at most 6". 512 is met: the best multiset.)',
  '(The map has "at most 128 of them, …; weight at most 6", and R1444\'s Lemma W18 takes 6 for each signing outside Pure_i. R1444\'s Remark W138 (its second referee\'s) and R1244\'s Remark W584 have smaller weights for the like signings of eighteen and of sixteen elements, by other reasons: the position of Y in the structures of a level of 7, and the sum ±14. Here the bound is by signing, from the place of Z modulo 7^l and from "outside N′(B)". 512 is met: the best multiset.)'),
])
sub('result.src.3.md', [
 ('Lemma E7 (at most four signings for one η of the kind 7; 512): mine, as far as I found: R1444 (Lemma S64⁺, Remark W138), R1244 (Remark W584) and the map take weights up to 6 for these signings;',
  'Lemma E7 (at most four signings for one η of the kind 7; 512): mine in this form, as far as I found. The map and R1444\'s Lemma W18 take the weight 6. R1444\'s Remark W138 (its second referee\'s: 138 for eighteen elements, from the position of Y in the structures of a level of 7, listed by a program) and R1244\'s Remark W584 (weight at most 32 for the 8 signings of sum ±14 of sixteen elements) have smaller weights for the like signings; neither uses the place of Z or "outside N′(B)", and I did not find "4 for one η" or 512 for twenty elements in a text;'),
 ('Q3: (F1), (F2), Lemma G (statements, wit', 'Q3: (F1), Lemma G (statements, wit'),
])
print('sources corrected (2)')
