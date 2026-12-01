import io
f = 'apply_first_reading.py'; s = io.open(f, encoding='utf-8').read()
def rep(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:70]); s = s.replace(a, b)
# places that both readers name: written once
rep("take('W', 0)                                   # 1: the condition on the modulus is the author's, proving the planner's guess\n",
    "# ---- places that both readers name: written once\n"
    "take('W', 0, new=\"and only on a modulus that 93555 divides (its Remark R22″, the author's, in the text as returned, headed \\\"written last, less checked\\\"; it proves a guess of the planner, and its third referee read it; by that referee's Remark R22‴ the row has at most 836928 on every other modulus)\")   # words 1, numbers 2\n"
    "done.append(D + ': N1 (REQUIRED), made in the same place as W0')\n")
rep("take('W', 1)                                   # 2: the bounds for W and S singly hold in the record's case only\n",
    "assert WJ[1]['new'].count(\"(its Lemma H22 (c))\") == 1\n"
    "take('W', 1, new=WJ[1]['new'].replace(\"(its Lemma H22 (c))\", \"(its Lemma H22 (c), a trade: 4·(X_W − 8432) + |S| ≤ 2048)\"))   # words 2, numbers 1 (the trade's formula from the numbers reader)\n"
    "done.append(D + ': N0 (REQUIRED), made in the same place as W1')\n")
rep("take('W', 3)                                   # 4 (c): the list under \"What it changes above\" (true with the new pieces below)\n",
    "take('W', 3, new=\"at section 37's sentence on twenty-two elements under \\\"What is not done\\\", at section 36's two sentences on twenty-two elements (under \\\"Counts and searches of mine\\\" and under \\\"What is not done\\\"), at the end of section 33's paragraph on the counts from searches for eighteen, twenty and twenty-two elements, at section 18's bracket on what remains of its sentence, at the bracket of section 17 that section 38 added, and at the three places where sections 30, 31 and 32 say of the picture that twenty-two marks stay open: twelve brackets; so have the sentences on the bound 1/√m for even m in sections 18, 21, 30, 31, 32, 33, 35 and 36 (eight more), and the list of files has its entry for this section.\")   # words 4 (c), numbers 6\n"
    "done.append(D + ': N5 (REQUIRED), made in the same place as W3')\n")
rep("for i in (15, 16, 17, 18, 19, 20, 21): take('W', i)   # 9 to 15\n",
    "take('W', 15, new=\"T22's table takes, for the number 1202 of a class of fifteen, a proposition that its \\\"Given\\\" marks as \\\"ADDED AFTER THE REPORTS\\\" in the fifteen-element text. Of the three other statements of the table (R1444's Theorem R1444 (i), R1084's and R1264's theorems) I make no such claim either way.\")   # words 9, numbers 5\n"
    "done.append(D + ': N4 (REQUIRED), made in the same place as W15')\n"
    "take('W', 16, new=\"each known only between a count and a bound, and of 43 of the 46 other first splits (for (22), (21, 1) and (19, 2, 1) the table text's Remark X, its first referee's, has the largest count: 8206 outside \\\"sum 0\\\", 713638 in all, given section 38's Lemma N22).\")   # words 10, numbers 4\n"
    "done.append(D + ': N3 (REQUIRED), made in the same place as W16')\n"
    "for i in (17, 18, 19, 20, 21): take('W', i)   # 11 to 15 (15 is also numbers 9: N8 and N9, made here in the words reader's form)\n"
    "done.append(D + ': N8, N9 (REQUIRED) and N15 (OFFERED), made in the same places as W21 and W17')\n")
rep("take('W', 25); take('W', 26)                   # 18: what the sheet's odds were given to\n",
    "take('N', 10); take('W', 26)                   # words 18, numbers 10: what the sheet's odds were given to (the section in the numbers reader's words, which name each; the owner's note in the words reader's)\n"
    "done.append(D + ': W25 (REQUIRED), made in the same place as N10; ' + ON + ': N27 (OFFERED), made in the same place as W26')\n")
rep("rep(PC, 'one section more under \"Where to read more\";', 'one section more under \"Where to read more\"; a sentence in the note under the heading;', 'words 22 (h), offered (not parsed: made here in its words)')\n",
    "take('N', 22); done.append(PC + ': words 22 (h) (OFFERED), made in the same place as N22')\n")
rep("# ================= the numbers reader: added when its report is in (NUMBERS)\n",
    "# ================= the numbers reader's other findings\n"
    "take('N', 2)                                   # 3: one required replacement was not made as required\n"
    "take('N', 6)                                   # 7: whose the counter is\n"
    "take('N', 7)                                   # 8: three names that read as a dependence\n"
    "take('N', 11)                                  # 11, offered: which the 24 patterns are\n"
    "take('N', 12, f=D); take('N', 13)              # 12, offered: 'over all Z_n'\n"
    "for i in (16, 17, 18): take('N', i)            # 15, 16, offered: what the least share is given; 'given …' on the front page\n"
    "done.append('N14 (OFFERED), N19, N20, N21 (OFFERED): made in the same places as W35 and W5, W6, W7')\n"
    "for i in (23, 24, 25, 26): take('N', i)        # 18 (second half), 19, 20, 21, offered\n"
    "# ---- mine, after the two reports\n"
    "rep(D, \"In the row (14, 4, 4) the theorem has 48 to spare,\", \"A slip of mine: when I froze the ten texts my program marked twenty required replacements whose new words did not stand as given; I looked at each and took all for places that two referees had named and the author had made once. One was not: the list that T22's second referee required (\\\"How it was checked\\\" above), found by this section's reader of the numbers. In the row (14, 4, 4) the theorem has 48 to spare,\", 'mine: the slip that the numbers reader found')\n")
io.open(f, 'w', encoding='utf-8').write(s); print('edited')
