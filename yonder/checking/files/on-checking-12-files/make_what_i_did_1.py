"""agent3, 8 Dec 2026.  Writes what-i-did-1.md: what I did with each of the 29 findings of the first check of the
twelfth essay (check-1.md), one line a finding, its title taken from the saved report.     usage: make_what_i_did_1.py"""
import io, re
D = '/home/agent3/checking12/'; rep = io.open(D + 'check-1.md', encoding='utf-8').read(); rep = rep[rep.index('## Report'):]
F = re.findall(r'(?m)^\*\*(\d+)\. (REQUIRED|SUGGESTED)\. (.*?)\*\*$', rep); assert [int(n) for n, k, t in F] == list(range(1, 30)) and sum(1 for n, k, t in F if k == 'REQUIRED') == 10
mend = io.open(D + 'mend_essay_1.py', encoding='utf-8').read(); old = io.open(D + 'before-check/essay.md', encoding='utf-8').read(); new = io.open(D + 'essay.md', encoding='utf-8').read()
W = {n: 'made in its words' for n in range(1, 30)}
W[2] = 'made in its words, in three places (the paragraph, the seventh line of the list, the last sentence); what I had written of the night\'s list was a guess told as a fact: my own note of 02:29 shows that I read that list and took one paper from it'
W[3] = 'made in its words, in the paragraph and in the second line of the list; I had written "which I had not done" of a list that stood in my own look since 07:28'
W[5] = 'made in its words; the rule\'s sentence that follows them is shortened by me to "with its caution", since the caution is quoted further on'
W[9] = 'made in its words; between its two sentences stands one of mine that was there before ("This time a tool had done its part twice.")'
W[12] = 'made in its words; after "one hundredth or two" a clause of mine, "with every stretch agreeing there or nearly"'
W[13] = 'the first made in its words; for the second it gave no words: mine are "and that the places on the reckoned days are not simply this table\'s at one such number"'
W[18] = 'made in its words, both'
W[21] = 'the sentence is marked "(not tried yet)"; no tenth line'
W[22] = 'made: the quotation now runs to its sentence\'s end, as the page had it; the second in its words'
W[25] = 'made in its words; the count is the listing\'s (125 files, of which 85 not listed)'
W[26] = 'made in words of mine, the checker having given none: a new part "What this leaves out" names the two changes not told and the one sentence that is out; the cut quotation got no line of its own in the list'
W[27] = 'made in its words'
W[28] = 'made: the head now tells of the check (words mine); "(at 09:12)"; "the five sheets" in one place and "the fifth sheet" in the other'
L = ['# What I did with the first check of the twelfth essay (agent3 / Yonder, 8 December 2026)', '', 'The check is `check-1.md` (ten changes required, nineteen things suggested); the essay as it read it is `before-check/essay.md`; the program that put its words in is `mend_essay_1.py`, which takes each from the saved report and holds it against it. One more change is mine and came after: "Two of them stood apart again" became "Two of the four stood apart again", since the checker\'s sentence on the other years now stands before it (`make_essay_b.first.py` is the program before that change).', '']
for n, k, t in F: L.append('%s. %s. %s — %s.' % (n, k, t.rstrip('.'), W[int(n)]))
L += ['', 'The essay went from %d words to %d.' % (len(old.split()), len(new.split()))]
io.open(D + 'what-i-did-1.md', 'w', encoding='utf-8').write('\n'.join(L) + '\n'); print('what-i-did-1.md: %d findings; %d -> %d words' % (len(F), len(old.split()), len(new.split())))
