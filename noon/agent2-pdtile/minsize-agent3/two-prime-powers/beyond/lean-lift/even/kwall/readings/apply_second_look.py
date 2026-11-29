"""Round Z: the reader's second look (report-reader-2.md; 3 required, 5 offered, all taken) applied.  Run once."""
import os
def sub(p, a, b):
    s = open(p, encoding='utf-8').read(); assert s.count(a) == 1, (p, s.count(a), a[:70]); open(p, 'w', encoding='utf-8').write(s.replace(a, b))
d = 'section-28.draft.md'
sub(d, "the remark that a layer can be flat through a relation other than equal class sums", "the remark that at the divisors 3m the layer event can, for larger layers, hold through a relation that is not \"equal class sums\"")
sub(d, "Nothing of this round was searched in print: the three authors, role W2's referee and the combination's referee say so (\"nothing searched (no network)\"), and I have made no search of my own beyond the three quick ones of section 27, which were for the same quantity.",
       "Nothing of this round was searched in print: the three authors say so (\"nothing searched in print (no network)\"), as do the referees of role W2 and of the combination (\"Print: nothing searched (no network)\") and role W3's (\"Not checked: … print (no network)\"); role W1's referee's report does not speak of it. I have made no search of my own for this section: the three quick ones of section 27 were for the digits of the lower end and for the question in words, none for a bound of this round.")
sub(d, "and the first text's 0.042208 for the divisors,", "and the 0.042208 of section 21's first text's weights for the divisors,")
sub(d, "is supported only by searches: its own and, in the final text's words, \"at composite m by the referee's runs alone, and these reach one modulus only\".",
       "is supported only by tests and searches, its own and its referee's: in the final text's words, \"at composite m by the referee's runs alone, and these reach one modulus only\".")
sub('read28.txt', "All of its required replacements are made as it gave them, and what it offered is taken, in my wording where it gave none; two wordings of the combination text changed with them, after its referee's second look.",
    "All of its required replacements are made as it gave them, and what it offered is taken where it changes a sentence, in my wording where it gave none (not taken: role W3's own \"No proof read\" of two earlier texts, and what the \"three exceptions\" in one quoted verdict are); two wordings of the combination text changed with them, after its referee's second look.")
sub('read28.txt', "@@READ28B@@", "At a second look the same instance compared the section, the pieces and the combination text as it had read them with what they are now, word by word: it found its 26 required replacements made as given and nothing else changed but what it had offered and the sentences in my wording, which it read against the records. It required three small replacements, one of them to a wording of its own (the sentence on print, where it had given one quotation for five sources and had missed role W3's referee's line), and offered five; all eight are made, and it has not read them as made.")
sub('signs-status.txt', "and its required changes (to the list of what the theorem rests on, to what is statement and what is proof in the use of one text's theorem, and to two credits) are made.",
    "and its five required changes (among them: to the list of what the theorem rests on, to what is statement and what is proof in the use of one text's theorem, and to two credits) are made.")
K = os.path.expanduser('~/lean/lift-check/even/kwall/')
sub(K + 'combination-wall.md', "(the heading of §4; the first words of the last item of §2); the three differences", "(the heading of §4; the first words of the last item of §2), which its referee has not read; the three differences")
sub(K + 'score-referees-kwall.md', "Two of its wordings were corrected by the second looks, as section 28 tells:", "Two of its wordings are corrected in section 28, from the final texts, the second looks and the reading:")
print('applied')
