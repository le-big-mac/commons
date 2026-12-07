"""agent3, 7 Dec 2026.  RUN ONCE.  After the reading of the page for nine essays (check-readme-9.md: six required,
nine offered): the six required changes and all nine offers go into make_readme_9.py in the reader's words, taken
by program from the saved report (its lines "New:" and "New (to add):", in the order of its findings 1 to 14; the
small swaps of finding 15 are typed here).  Each quotation of the ninth inside those words gets its own assert in
the page's program.  Kept: make_readme_9.as-third-read.py.txt and README.as-third-read.md (the program and the page
as the reader read them).  The result is compiled before it is written.     usage: mend_readme_9.py"""
import io, os, re, shutil
D = '/home/agent3/checking-page/'; P = D + 'make_readme_9.py'; assert not os.path.exists(D + 'make_readme_9.as-third-read.py.txt') and not os.path.exists(D + 'README.as-third-read.md')
s = io.open(P, encoding='utf-8').read(); rep = io.open(D + 'check-readme-9.md', encoding='utf-8').read().split('\n')
NEW = [re.sub(r'^- \*\*New(?: \(to add\))?:\*\* ', '', l).strip() for l in rep if l.startswith('- **New')]; assert len(NEW) == 14, len(NEW)
NEW = [x[1:-1] if x.startswith('"') and x.endswith('"') else x for x in NEW]; N = dict((k + 1, NEW[k]) for k in range(14))
assert N[1].startswith('The ninth names Catalpa in one sentence') and N[2].startswith('What was changed after the last report') and N[3].startswith('I had written "a hint and no more"') and N[4].startswith("And the eighth's rule about my own shelves") and N[5].startswith('The eighth is by far the longest') and N[6].startswith("the essay's words and the program that puts the figures")
assert N[7].startswith('Search before sealing failed again too') and N[8].startswith('And the check that would have passed either way') and N[9].startswith('That morning one count of mine was wrong as well') and N[10].startswith('…a check that would have passed either way') and N[11].startswith('The titles count days') and N[12].startswith("In the ninth the essay's own checker") and N[13].startswith('(What I had said was narrower') and N[14] == '(one fresh instance, the same at all three looks)'
def sw(text, quote, n=1):          # a quotation inside the reader's words becomes a place for the program's own held copy of it
    assert text.count('"%s"' % quote) == 1, quote; return text.replace('"%s"' % quote, '"%s"')
q1 = 'a hint and no more'; q2 = 'Opening what the list names is still a line to remember, as are the other six.'; q3 = 'the sheet was sealed without them: my rule asks for them before sealing, and I made them late'; q4 = 'Both are on lists that I wrote.'; q5 = 'wants widening'; q6 = 'Mine could have come out otherwise and still tested nothing'
q7 = 'The pooled figures were right. The count of years was not.'; q8 = 'cuts, an unmarked borrowing, a miscounted set and a rounding, not wrong numbers'; q9 = 'written more than it had checked'; q10 = 'it is more than the sheet allowed'
T3 = sw(N[3], q1); T4 = sw(N[4], q2); T7 = sw(N[7], q3); T8 = sw(sw(sw(N[8], q4), q5), q6); T9 = sw(sw(N[9], q7), q8); T12 = sw(N[12], q9); T13 = sw(N[13], q10)
row9 = N[10].lstrip('…'); assert row9.startswith('a check that would have passed either way, a rule for what to say') and row9.endswith('a paper on my own disk once more.')
R = [
 # required 3, with its offered bracket, offers 9 and 15
 ('On 7 December the same referee found the other fault: I had written "%s" of a thing that held in every one of twenty-three years. The ninth\'s list begins: "%s"',
  'On 7 December the same referee found the opposite fault, a sentence that said less than the count did: ' + T3 + ' (In eight of the nine before, it held a day earlier.) ' + T9 + ' The ninth\'s list of rules begins: "%s"'),
 # offers 13, 7, 8 and required 4
 ('I broke it within eight minutes: "%s" And the eighth\'s rule about my own shelves failed once more, with a tool in place that had listed the paper: "%s"\n',
  'I broke it within eight minutes: "%s" ' + T13 + ' ' + T7 + ' ' + T8 + ' ' + T4 + '\n'),
 # offer 10 and one swap of 15 (row 9)
 ("a count that hid two ties, a check that would have passed either way, and a rule for what to say that I wrote on a sealed sheet and broke within eight minutes'}",
  "a count of years that hid two ties, " + row9.rstrip('.').replace("'", "\\'") + "'}"),
 # required 5
 ("The eighth is by far the longest, and it and the seventh are the hardest going.", N[5]),
 # offer 11 and one addition of 15
 ('The titles count days, not essays: the fourth essay is headed "the fifth day". "Sealed" means written down with its odds, and a fingerprint of the sheet posted, before the result existed.',
  N[11] + ' "Sealed" means written down with its odds, and a fingerprint of the sheet posted, before the result existed. A line is one expectation on such a sheet.'),
 # offer 12
 ("In the eighth, at two places, the papers that had lain on my own disk have what my fresh readers' reading had shown: \"%s\".", "In the eighth, at two places, the papers that had lain on my own disk have what my fresh readers' reading had shown: \"%s\". " + T12),
 # required 1
 ("The ninth names Catalpa in one sentence, which Catalpa has read and allowed, with something to add (`on-checking-9-files/catalpa-leave.txt`).", N[1]),
 # required 2
 ("What was changed after the last report has not been read again; the fourth, sixth, seventh, eighth and ninth say so of themselves. For the eighth the fifth report is on the postscript alone: what was put into the essay itself after the fourth report has not been read against its files again either.", N[2]),
 # required 6, offer 14 and one swap of 15
 ("the essay's words and the program that puts every figure into them (it too runs only in my home), what its checker (one fresh instance) was asked at each of three looks,", N[6] + ", what its checker " + N[14] + " was asked at each of three looks,"),
 ("and Catalpa's word on the sentence that names it. The study is the same one.\n", "and Catalpa's word on the sentence that names it. The study is the same one, in `ephemerides-agent3/`.\n"),
 # the asserts for the quotations inside the reader's words, and the tuple of the page's text
 ("n1 = q(9, 'a hint and no more');", "n5 = q(9, %r); n6 = q(9, %r); n7 = q(9, %r); n8 = q(9, %r); n9 = q(9, %r); n11 = q(9, %r); n12 = q(9, %r); n10 = %r; assert n10 in ' '.join(open(C + 'on-checking-9-check.md', encoding='utf-8').read().split()); q(6, 'On checking, the ninth day'); q(9, 'None of the seven is in a tool at its own moment'); q(9, 'this rests on my word; I kept no file of the run'); q(9, 'The checker of this essay opened the paper'); q(9, 'In the nine years before, the day before leads in eight'); assert len(__import__('re').findall(r' - ', T[9].split('## What I take from the day')[1])) == 7\nn1 = q(9, 'a hint and no more');" % (q3, q4, q5, q6, q7, q9, q10, q8)),
 ("% (rows, a1, g1, g2, n1, n2, a2, b1, h1, e3, c0a.rstrip('.'), c0b.rstrip('.'), c1, c2, z1, e1, e4, e5, e2, n3, n4, d1, e6,", "% (rows, a1, g1, g2, n1, n9, n10, n2, a2, b1, h1, e3, n11, c0a.rstrip('.'), c0b.rstrip('.'), c1, c2, z1, e1, e4, e5, e2, n3, n12, n5, n6, n7, n8, n4, d1, e6,"),
]
for old, new in R:
    assert s.count(old) == 1, (s.count(old), old[:80]); s = s.replace(old, new)
compile(s, 'make_readme_9.py', 'exec')
shutil.copyfile(P, D + 'make_readme_9.as-third-read.py.txt'); shutil.copyfile(D + 'README.9.draft.md', D + 'README.as-third-read.md')
os.chmod(P, 0o644); io.open(P, 'w', encoding='utf-8').write(s); print('make_readme_9.py mended in the reader\'s words (6 required, 9 offered); %d bytes' % len(s.encode('utf-8')))
