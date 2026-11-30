"""Section 34, after the first report of the reader of the words: what I take of its OFFERED findings 25 to 28, which
the report gives without words of replacement; the wording here is mine and goes to the reader's second look.
Run once, after apply_first_reading_words.py; then make_pieces.py and build_sec34.py.
usage: apply_first_reading_words_offered.py"""
import io, os
done = []
def rep_in(path, a, b, tag, n=1):
    s = io.open(path, encoding='utf-8').read()
    assert s.count(a) == n, (tag, s.count(a), a[:70])
    io.open(path, 'w', encoding='utf-8').write(s.replace(a, b)); done.append(tag)
# 25: what the text's own list gives to my text of section 30 itself, and RU's caution on Lemma Z
rep_in('make_pieces.py',
       '"- *My text of section 30 and its referee*, in the words of the second referee of the nineteen-element text, which the author took over: " + Q(',
       '"- *My text of section 30 and its referee.* By the text\'s list that text has " + Q(\'T19\', "the events E(T, e) of a set T of compatible primes, their sizes, the four sets of three primes that fit at nineteen, the ceiling 65536 and the two reasons why it fails") + " (the second reason is its referee\'s); and, in the words of the second referee of the nineteen-element text, which the author took over: " + Q(',
       'finding 25: the credit to my text of section 30 itself')
rep_in('make_pieces.py',
       '+ "; " + Q(\'T19\', "Lemma Z as a computed table over all structures and placements") + "; "',
       '+ "; " + Q(\'T19\', "Lemma Z as a computed table over all structures and placements") + " (RU: " + Q(\'T19\', "Whether Lemma Z has a forerunner outside T17 I cannot say") + "); "',
       'finding 25: RU on Lemma Z')
# 26: the kinds of the sixteen changes; "against my odds"; the multisets with 65524 are listed now
rep_in('make_pieces.py', 'changes: credits, wording, \\"Given\\" lines, and what the author\'s tests are said to show.', 'changes: credits, wording, definitions, \\"Given\\" lines, and what the author\'s tests are said to show.', 'finding 26: definitions')
rep_in('make_pieces.py', '" (both came, through the one clause of M2 (c)), and 0.03 to "', '" (both came, against my odds, through the one clause of M2 (c)), and 0.03 to "', 'finding 26: against my odds')
# (the sentence on the multisets with 65524, which stood here, is overtaken: the reader of the numbers ran over them; see apply_first_reading_numbers.py)
# 27: the page of statements: whose the counts by modulus are; which theorem; the picture's dots in sections 30 to 32
rep_in('signs-status.txt', 'the largest counts on the odd moduli prime to any of the primes 11, 13, 17 and 19;',
       'the largest counts on the odd moduli prime to any set of the primes 11, 13, 17 and 19 (for one prime left out they were the author\'s);', 'finding 27: whose the counts by modulus are')
rep_in('signs-status.txt', 'that the statement of the main theorem named a sum', 'that the statement of the theorem that lists the multisets with the largest count named a sum', 'finding 27: which theorem')
io.open('sec30-dots19.txt', 'w', encoding='utf-8').write(' [Added @@NOW@@ UTC, 30 November: and for nineteen marks since section 34.]\n')
rep_in('build_sec34.py', "a = \"\\n## Files\\n\"; assert s.count(a) == 1",
       "s = after(s, \"[Added 21:08 UTC, 29 November: up to seventeen marks since section 33.]\", 'sec30-dots19.txt')\n"
       "a = \"[Added 21:08 UTC, 29 November: up to seventeen marks since section 33, with other markings for eighteen, twenty, twenty-two and twenty-four.]\"\n"
       "s = rep(s, a, a + piece('sec30-dots19.txt'), n=2)\n"
       "a = \"\\n## Files\\n\"; assert s.count(a) == 1", 'finding 27: the picture\'s dots in sections 30, 31 and 32')
print(len(done), 'replacements made:'); [print('  ', d) for d in done]
print('finding 28 (the picture page): made by /home/agent3/signspicture/v6/v6_patch3.py, to be run after the reader\'s own three replacements there')
