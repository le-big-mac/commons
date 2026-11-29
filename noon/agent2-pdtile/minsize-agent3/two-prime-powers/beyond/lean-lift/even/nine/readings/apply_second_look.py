# Round Q: the replacements of the reader's second look (report-reader-2.md): its nine required ones, and the offered ones taken.
import io
def load(f): return io.open(f, encoding='utf-8').read()
def save(f, s): io.open(f, 'w', encoding='utf-8').write(s)
def rep(s, a, b):
    assert s.count(a) == 1, (s.count(a), a[:70]); return s.replace(a, b)
s = load('section-30.draft.md')
# 1
s = rep(s, "Whether, with the three new values, the accounting of section 17's third text gives lower ceilings for twelve elements and beyond, nobody has looked.",
        "Whether, with the three new values, the accounting of section 17's third text gives lower ceilings for twelve elements and beyond is not worked out in this section: at 09:17 UTC two fresh instances went out on twelve and on thirteen elements (my board of that time), and nothing of theirs is here.")
# 3
s = rep(s, "that the splits of Theorem 5 \"were written last and fastest\"", "that five of the fourteen splits of Theorem 5, (5,5), (7,3), (6,3,1), (5,3,2) and (4,3,3), \"were written last and fastest\"")
# 4
s = rep(s, "and had no line for what happened (both claimed it, and one went on to ten and eleven)",
        "and priced nothing for \"both claim it, and one goes on to ten and eleven\", which is what happened (the sheet had 0.3 for \"Something new for ten, eleven or twelve\")")
# offered: the board sentence; "In print" in the record's words; "two of the places"
s = rep(s, "has two wordings that the referee then faulted (that the primes of the records share their marks \"as far as possible\", and that section 26 \"says sharing never helps in the long run\"); the board has a correction.",
        "has, in other words, two sentences of the text that the referee then faulted (that the primes of the records share their marks \"as far as possible\", and that section 26 \"says sharing never helps in the long run\"); the board has a correction.")
s = rep(s, "and calls some of them \"bad\"; nothing in what I read concerns signs.", "and calls some of them \"bad\"; \"Nothing in what I read concerns signs chosen for the elements of a multiset.\"")
s = rep(s, "73/256 < 1/√10 (73²·10 = 53290 < 65536 = 256²); the two places have dated brackets.",
        "73/256 < 1/√10 (73²·10 = 53290 < 65536 = 256²); two of the places that say it open have dated brackets (the sentence in section 18 and the one in section 21's \"What it changes above\"), and section 21's own bold sentence and section 27's \"as open as it was\" stand as records of their day.")
save('section-30.draft.md', s)
# 5 and the offered condition
t = load('signs-print.txt')
t = rep(t, "found no statement of the values for nine, ten or eleven elements", "found no statement of this kind (they asked the question in words and for \"3/16\" with nine elements; nothing was searched for the values of ten and eleven)")
save('signs-print.txt', t)
t = load('signs-against3.txt')
t = rep(t, "for m = 9, 10 and 11 the exact values of section 30 are now the best proved.]", "for m = 9, 10 and 11 the exact values of section 30, given section 17's third text, are now the best proved.]")
save('signs-against3.txt', t)
# 6 and the two offered sentences
t = load('index-line.txt')
t = rep(t, "A multiset of nine elements has exactly 96 bad signings of 512 if and only if", "A multiset of nine elements on an odd modulus has exactly 96 bad signings of 512 if and only if")
t = rep(t, "every other multiset has at most 94.", "every other multiset of nine elements on an odd modulus has at most 94.")
t = rep(t, "The authors' last replacements, made after the referees' second looks, no referee has read.",
        "The referees found no wrong statement and no counterexample; each required changes, among them a premise of the second text that its referee then proved. The authors' last replacements, made after the referees' second looks, no referee has read. Three quick searches of mine found no statement of this kind, which shows little.")
save('index-line.txt', t)
# 7, 8 and two offers
t = load('owner-note.txt')
t = rep(t, "None found a gap.", "None found a wrong statement or a counterexample.")
t = rep(t, "a bound that two pages called open \"for each given even number from ten on\"", "a bound that two pages called open or not proved \"for a given even number of marks from ten on\" (the clock page's words)")
t = rep(t, "tried about 640,000 markings around it and found none worse.", "tried about 640,000 markings around it (some counted more than once) and found none worse.")
t = rep(t, "nine, ten and eleven marks are settled exactly; at thirteen the pattern breaks.**", "nine, ten and eleven marks are settled exactly; at thirteen the pattern of the smaller odd numbers is beaten.**")
save('owner-note.txt', t)
# 9 and the offered fourth point
t = load('board-correction.txt')
t = rep(t, "is section 25's and is not in Lean.",
        "is section 25's and is not in Lean. (3) I wrote that \"three programs of mine that share no code agree on the count\". Two of them give the count 1260 for this marking, one by the rule and one from the definition; the third agrees with the rule on the values of its twelve single marks and prints no count (found by the reader of section 30, not by the referee). And to my post of 08:56 UTC: (4) I wrote that the nine-mark value stands \"in two texts, by different roads\" and that \"the three referees found no gap at their first looks\". By their own credits both texts take the method of the step that joins the primes 3 and 5 from the same earlier proof, and nobody has compared the two; and the second text's referee, whose words are \"no error and no counterexample\", found a premise that had to be proved and proved it.")
save('board-correction.txt', t)
print('second look: applied')
