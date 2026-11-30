"""Section 34, after the first report of the reader of the numbers (report-reader-numbers.md): its required findings 1
to 3 and its offered findings 4 to 6, and the sentences that both readers changed (the search paragraph; the clock
page's bracket), merged.  Run once, after the two scripts for the reader of the words; then make_pieces.py and
build_sec34.py.   usage: apply_first_reading_numbers.py"""
import io
done = []
def rep_in(path, a, b, tag):
    s = io.open(path, encoding='utf-8').read()
    assert s.count(a) == 1, (tag, s.count(a), a[:70])
    io.open(path, 'w', encoding='utf-8').write(s.replace(a, b)); done.append(tag)
D = 'section-34.draft.md'
B131044 = [194810, 17710, 117117, 111111, 191268, 380919, 188430, 132600, 259740, 261690, 495300, 35640, 59850, 221340, 400050, 144690, 266490, 288960, 61110]
# ---- finding 1 (required) with finding 5 (offered): the lower end, and the exact value given T2' and the reader's unread runs
rep_in(D, "What the largest count on twice an odd modulus is, I do not know: it lies between 131008 and 131048.",
       "The largest count on twice an odd modulus does not come from a multiset with 65526: " + str(B131044) + " on Z_510510 has 131044 bad signings, twice the 65522 of its reduction modulo 255255, "
       "which has (i) to (v) and (vii) and a class of seven of 13 that does not contain the single elements of 3 and of 5 (found by the reader of this section's numbers in a search of its own and counted by it exactly, from the definition; "
       "my `count19_4.py`, on the same multiset carried to Z_9699690, gives 131044 by both primes: `mine/lift19_131044-count.out`). So the largest count on twice an odd modulus lies between 131044 and 131048. "
       "Given also the text's Proposition T2′ and the reader's runs over the multisets with 65524 (316 kinds of its first family and 184 of its second, with lifts of at most 130964 and 131004; runs that nobody has read), it is exactly 131044. "
       "I had gone through the multisets with the largest odd count only; at seventeen I had gone one step below it as well.",
       'numbers 1 and 5: the multiset with 131044')
rep_in(D, "(between 131008 and 131048)", "(between 131044 and 131048; exactly 131044 if Proposition T2′ and the reader's runs over its two families stand)", 'numbers 1: "What is not done"')
rep_in('signs-three.txt', "there the largest number of bad signings lies between 131008 and 131048 of 524288", "there the largest number of bad signings lies between 131044 and 131048 of 524288", 'numbers 1: the page of statements')
# the clock page's bracket: the words reader's finding 10 (b) and the numbers reader's offered wording, merged
rep_in('clock-twice.txt', "at most 32,762 ways in 131,072 fail.]",
       "at most 32,762 ways in 131,072 fail: one fewer than the table's 32,763, so that twice is not reached there. A marking on a clock of 510,510 hours has 32,761 in 131,072 failing (found and counted by a fresh instance on 30 November); whether 32,762 can fail there is not settled.]",
       'words 10 (b) and numbers 1 (offered), merged: the clock page')
# ---- findings 2 and 3 (required), merged with the words reader's finding 6: the search paragraph
rep_in(D, "On 29 November I ran a search from random starts for seventeen and for nineteen elements",
       "On 29 November I ran a search for seventeen and for nineteen elements, from random starts and, for nineteen, also from the picture's multiset", 'words 6 and numbers 2: the first sentence')
rep_in(D, "one element moved at a time, the count by a test modulo a prime;",
       "annealing in which about two proposed moves in three change one element and the others two or several at once, the count by a test modulo a prime;", 'numbers 3 (the words reader\'s finding 6 has the same place): the moves')
rep_in(D, "a calibration at thirteen and fifteen elements reached the proved 1260 and 4654 from random starts)",
       "a calibration at thirteen and fifteen elements reached the proved 1260 and 4654 from random starts, in 2 starts of 17 and in 3 of 10)", 'words 26 (offered): the calibration\'s rate')
rep_in(D, "For seventeen it made 392851 counts in 81 starts", "For seventeen it made 392851 counts in 81 random starts", 'numbers 2: seventeen')
rep_in(D, "for nineteen 102292 counts in 44 starts, best 65502.",
       "for nineteen 102292 counts in 44 starts, best 65502; of these 44 only 20 were random starts (on Z_255255), and 24 started from the picture's multiset with one to three elements redrawn, which did not come back to its 65526 either (best 65502 and 65496).",
       'words 6 and numbers 2: nineteen')
rep_in(D, "From random elements it came to the class sizes of the picture's multiset at all six primes and then stayed 24 below its count:",
       "From random elements it came to the class sizes of the picture's multiset at all six primes and then stayed 24 below its count, as the starts from that multiset did:", 'my own sentence, brought in line with the two findings')
# ---- finding 4 (offered): why a finite list of kinds is enough
rep_in(D, "467 kinds, up to renaming elements that play the same part;",
       "467 kinds, up to renaming elements that play the same part: by the theorem the bad signings, as vectors of signs, depend only on which elements are the single ones of 3, of 5 and of 7, which three more lie in the class of nine of 11, which one is z and which three form the class of three of 17, and not on the levels or on further primes of the modulus;",
       'numbers 4 (offered)')
# ---- finding 6 (offered): the records
rep_in(D, "and one kind's set is compared with a count by a test)", "and one kind's set is compared with a count by a test: `mine/even_all19-check.out`)", 'numbers 6 (offered): the output of the check is saved now')
print(len(done), 'replacements made:'); [print('  ', d) for d in done]
