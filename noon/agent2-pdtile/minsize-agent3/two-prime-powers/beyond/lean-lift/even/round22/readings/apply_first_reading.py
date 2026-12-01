"""Section 41, after the first looks of the two readers: the replacements in section-41.draft.md, pieces41.md,
index-line41.txt and owner-note41.txt, new pieces for places that the words reader found unreached, and their anchors in
build_sec41.py.  The readers' Old and New are taken by program from the parsed reports (W<i>: an index of
findings-words.json; N<i>: of findings-numbers.json); where I made a finding otherwise it is said at its place.
Files are written only at the end.  Run once, in the folder that holds the sources.  usage: apply_first_reading.py"""
import io, json, os
WJ = json.load(open('findings-words.json')); NJ = json.load(open('findings-numbers.json')) if os.path.exists('findings-numbers.json') else []
TXT = {}; done = []
def load(f):
    if f not in TXT: TXT[f] = io.open(f, encoding='utf-8').read()
def rep(f, a, b, tag):
    load(f); assert TXT[f].count(a) == 1, (tag, f, TXT[f].count(a), a[:80]); TXT[f] = TXT[f].replace(a, b); done.append('%s: %s' % (f, tag))
def take(src, i, new=None, f=None):
    pr = (WJ if src == 'W' else NJ)[i]; wh = [w for w in pr['where'] if f is None or w[0] == f]
    assert len(wh) == 1 and wh[0][1] == 1, (src, i, pr['where'])
    rep(wh[0][0], pr['old'], pr['new'] if new is None else new, '%s%d (%s)%s' % (src, i, pr['kind'], '' if new is None else ', made otherwise'))
D, PC, IX, ON, BS = 'section-41.draft.md', 'pieces41.md', 'index-line41.txt', 'owner-note41.txt', 'build_sec41.py'
GIV = "given the earlier texts that the ten texts of section 41 name"
# ================= the words reader (its findings 1 to 22; the parser's kinds are wrong for a few pairs: the report's own are said here)
# ---- places that both readers name: written once
take('W', 0, new="and only on a modulus that 93555 divides (its Remark R22″, the author's, in the text as returned, headed \"written last, less checked\"; it proves a guess of the planner, and its third referee read it; by that referee's Remark R22‴ the row has at most 836928 on every other modulus)")   # words 1, numbers 2
done.append(D + ': N1 (REQUIRED), made in the same place as W0')
assert WJ[1]['new'].count("(its Lemma H22 (c))") == 1
take('W', 1, new=WJ[1]['new'].replace("(its Lemma H22 (c))", "(its Lemma H22 (c), a trade: 4·(X_W − 8432) + |S| ≤ 2048)"))   # words 2, numbers 1 (the trade's formula from the numbers reader)
done.append(D + ': N0 (REQUIRED), made in the same place as W1')
take('W', 2)                                   # 3: what the record's case rests on
take('W', 3, new="at section 37's sentence on twenty-two elements under \"What is not done\", at section 36's two sentences on twenty-two elements (under \"Counts and searches of mine\" and under \"What is not done\"), at the end of section 33's paragraph on the counts from searches for eighteen, twenty and twenty-two elements, at section 18's bracket on what remains of its sentence, at the bracket of section 17 that section 38 added, and at the three places where sections 30, 31 and 32 say of the picture that twenty-two marks stay open: twelve brackets; so have the sentences on the bound 1/√m for even m in sections 18, 21, 30, 31, 32, 33, 35 and 36 (eight more), and the list of files has its entry for this section.")   # words 4 (c), numbers 6
done.append(D + ': N5 (REQUIRED), made in the same place as W3')
take('W', 4, f=D)                              # 5: the cut into roles is the planner's; the reader of the brief
rep(PC, WJ[4]['old'], "the cut of the round into its ten roles is the planner's too, and my brief gave them out, after a fresh reader of its draft had required eight changes in the roles.", 'W4 in the piece signs-whose, shorter, mine')
for i in (5, 6, 7): take('W', i)               # 6: the table text states the first half of the line only
take('W', 8); take('W', 9)                     # 7: what else the referees found wrong
take('W', 10)                                  # 8: the qualifier of "no gap"
for i in (11, 12, 13, 14): take('W', i)        # 8, offered: the same in the short forms
take('W', 15, new="T22's table takes, for the number 1202 of a class of fifteen, a proposition that its \"Given\" marks as \"ADDED AFTER THE REPORTS\" in the fifteen-element text. Of the three other statements of the table (R1444's Theorem R1444 (i), R1084's and R1264's theorems) I make no such claim either way.")   # words 9, numbers 5
done.append(D + ': N4 (REQUIRED), made in the same place as W15')
take('W', 16, new="each known only between a count and a bound, and of 43 of the 46 other first splits (for (22), (21, 1) and (19, 2, 1) the table text's Remark X, its first referee's, has the largest count: 8206 outside \"sum 0\", 713638 in all, given section 38's Lemma N22).")   # words 10, numbers 4
done.append(D + ': N3 (REQUIRED), made in the same place as W16')
for i in (17, 18, 19, 20, 21): take('W', i)   # 11 to 15 (15 is also numbers 9: N8 and N9, made here in the words reader's form)
done.append(D + ': N8, N9 (REQUIRED) and N15 (OFFERED), made in the same places as W21 and W17')
take('W', 22)                                  # 16: "on an odd modulus" in the page of statements
take('W', 23); take('W', 24)                   # 17: "given …" in two brackets (the first required, the second offered)
take('N', 10); take('W', 26)                   # words 18, numbers 10: what the sheet's odds were given to (the section in the numbers reader's words, which name each; the owner's note in the words reader's)
done.append(D + ': W25 (REQUIRED), made in the same place as N10; ' + ON + ': N27 (OFFERED), made in the same place as W26')
for i in (27, 28, 29): take('W', i)            # 19: "the main case", not "the hardest"
take('W', 30)                                  # 20: the tests
for i in range(31, 38): take('W', i)           # 22 (a) to (g), offered
take('N', 22); done.append(PC + ': words 22 (h) (OFFERED), made in the same place as N22')
# 4 (a), (b): nine sentences that still called twenty-two open; new pieces, in the reader's words but for the forms of the places
new = [('sqrt-18', " [Added @@NOW@@ UTC, 1 December: for m = 22 it holds too, " + GIV + ": β(22) = 418465/2097152 < 1/√22 (section 41).]"),
       ('sqrt-21', " [Added @@NOW@@ UTC, 1 December: for m = 22 it is settled too, " + GIV + " (section 41: β(22) = 418465/2097152 < 1/√22); for each given even m ≥ 24 it stays open.]"),
       ('sqrt-30', " [Added @@NOW@@ UTC, 1 December: for m = 22 it is settled too, " + GIV + " (section 41). For each given even m ≥ 24 it is as open as it was.]"),
       ('sqrt-rest', " [Added @@NOW@@ UTC, 1 December: for m = 22 it holds too, " + GIV + ": 418465/2097152 < 1/√22 (section 41); for each given even m ≥ 24 it is as open as it was.]"),
       ('sqrt-36', " [Added @@NOW@@ UTC, 1 December: for m = 22 it holds too, given the earlier texts that the ten texts of section 41 name: 418465/2097152 < 1/√22 (section 41, which also has the upper end of its table text below 1/√22); for each given even m ≥ 24 it is as open as it was.]"),
       ('front-old33', " [added @@NOW@@ UTC, 1 December: for twenty-two a theorem since section 41, given the earlier texts that its ten texts name: the row of the early morning of 1 December]")]
load(PC); assert TXT[PC].endswith('\n')
for k, v in new:
    assert '=== ' + k + '\n' not in TXT[PC]; TXT[PC] += '=== ' + k + '\n' + v + '\n\n'
done.append(PC + ': six new pieces for nine places (words 4 (a), (b))')
rep(BS, "P = read_pieces(); assert len(P) == 29\n", "P = read_pieces(); assert len(P) == 35\n", 'the count of pieces')
rep(BS, "s = after(s, old38('sec33-22.txt'), P['sec33'])\n",
    "s = after(s, old38('sec33-22.txt'), P['sec33'])\n"
    "s = after(s, \"for m = 20 it holds too, given section 17's third text and texts of sections 30 to 35: β(20) = 109595/524288 < 1/√20 (section 36).]\", P['sqrt-18'])\n"
    "s = after(s, \"(section 36: β(20) = 109595/524288 < 1/√20); for each given even m ≥ 22 it stays open.]\", P['sqrt-21'])\n"
    "s = after(s, \"(section 36). For each given even m ≥ 22 it is as open as it was.]\", P['sqrt-30'])\n"
    "s = after(s, \"109595/524288 < 1/√20 (section 36); for each given even m ≥ 22 it is as open as it was.]\", P['sqrt-rest'], n=4)\n"
    "s = after(s, \"since 220294²·20 = 970588928720 < 1099511627776 = 1048576²); for each given even m ≥ 22 it is as open as it was.\", P['sqrt-36'])\n", 'the anchors of the five new pieces of the note')
rep(BS, "s = after(s, load('../round-sec38/front-old22.txt').rstrip('\\n'), P['front-old22'])\n",
    "s = after(s, load('../round-sec38/front-old22.txt').rstrip('\\n'), P['front-old22'])\ns = after(s, load('../round-sec38/front-old33.txt').rstrip('\\n').replace('@@NOW@@', '21:32'), P['front-old33'])\n", 'the anchor of the new piece of the front page')
# ================= the numbers reader's other findings
take('N', 2)                                   # 3: one required replacement was not made as required
take('N', 6)                                   # 7: whose the counter is
take('N', 7)                                   # 8: three names that read as a dependence
take('N', 11)                                  # 11, offered: which the 24 patterns are
take('N', 12, f=D); take('N', 13)              # 12, offered: 'over all Z_n'
for i in (16, 17, 18): take('N', i)            # 15, 16, offered: what the least share is given; 'given …' on the front page
done.append('N14 (OFFERED), N19, N20, N21 (OFFERED): made in the same places as W35 and W5, W6, W7')
for i in (23, 24, 25, 26): take('N', i)        # 18 (second half), 19, 20, 21, offered
# ---- mine, after the two reports
rep(D, "In the row (14, 4, 4) the theorem has 48 to spare,", "A slip of mine: when I froze the ten texts my program marked twenty required replacements whose new words did not stand as given; I looked at each and took all for places that two referees had named and the author had made once. One was not: the list that T22's second referee required (\"How it was checked\" above), found by this section's reader of the numbers. In the row (14, 4, 4) the theorem has 48 to spare,", 'mine: the slip that the numbers reader found')
for f, t in TXT.items(): io.open(f, 'w', encoding='utf-8').write(t)
print('\n'.join(done)); print(len(done), 'lines;', len(TXT), 'files')
