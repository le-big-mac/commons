"""Section 38, after the first reports of the two readers, part A: every replacement but those on the even moduli (which
wait for the referee of the argument on even moduli; part B is apply_even.py).  The readers' Old and New are taken by
program from the parsed reports (W<i>: an index of findings-words.json; N<i>: of findings-numbers.json); where a finding
gives its pair in another form, or where I made a finding otherwise, it is written out at its place.  The picture's changes
are in ~/signspicture/v10/v10_patch_c.py.  Files are written only at the end.  Run once.  usage: apply_first_reading.py"""
import io, json, re
WJ = json.load(open('findings-words.json')); NJ = json.load(open('findings-numbers.json'))
TXT = {}; done = []
def load(f):
    if f not in TXT: TXT[f] = io.open(f, encoding='utf-8').read()
def rep(f, a, b, tag):
    load(f); assert TXT[f].count(a) == 1, (tag, f, TXT[f].count(a), a[:80]); TXT[f] = TXT[f].replace(a, b); done.append('%s: %s' % (f, tag))
def take(src, i, new=None):
    pr = (WJ if src == 'W' else NJ)[i]; assert len(pr['where']) == 1 and pr['where'][0][1] == 1, (src, i, pr['where'])
    rep(pr['where'][0][0], pr['old'], pr['new'] if new is None else new, '%s%d (finding %s, %s)%s' % (src, i, pr['finding'], pr['kind'], '' if new is None else ', made otherwise'))
D, MP, MS, BS, IX, ON = 'section-38.draft.md', 'make_pieces38.py', 'make_small38.py', 'build_sec38.py', 'index-line38.txt', 'owner-note38.txt'
# ================= the words reader: required 1 to 19 (but for the second pair of 10, which part B makes)
for i in list(range(0, 15)) + list(range(16, 26)): take('W', i)
# ---- findings 20 to 25 stand in the report in other forms; 20 is in the picture's patch c; 21 and 22 are on the even
#      moduli (part B); 23, 24, 25 here, in the reader's words
rep(ON, "twenty-three marks are settled exactly; twenty-two are not.", "twenty-three marks are settled exactly on clocks with an odd number of hours; twenty-two are not.", 'words 23 (REQUIRED)')
rep(IX, "at the second no point failed; what changed were", "at the second no point failed, but three places where something that the authors had added after the first reports (statements that the referees drew) said more than was proved got required replacements; what else changed were", 'words 24 (REQUIRED)')
rep(MS, "(a hand argument that the first text's corollary confirms)", "(a hand argument, whose number the first text's corollary confirms)", 'words 25 (REQUIRED)')
# ---- required 26 to 29
for i in range(27, 32): take('W', i)
# ---- offered 30 to 37, 39 (first and third pair), 40, 43: taken
for i in list(range(32, 42)) + [43, 44, 45, 49, 50, 51]: take('W', i)
# ================= the numbers reader: 2 (three items of "Given"), 4 and 5
for i in (16, 17, 18, 20, 21): take('N', i)
# ================= the words reader's findings without a replacement, made in my words
# 44: O23's theorem is given section 17's third text too (the page of statements)
rep(MS, "and another bounds every other multiset by 936492, given statements and values of the texts of sections 30 to 37;", "and another bounds every other multiset by 936492, given facts of section 17's third text and statements and values of the texts of sections 30 to 37;", 'words 44, first item, mine')
# 44: what the front page gets
rep(D, "the front page of the records has a row for the new folder;", "the front page of the records has a row for the new folders, a sentence in its head and a bracket in the row of section 36;", 'words 44, third item, mine')
# 44: the front row names the test of the box's multiset
rep(MS, "for the even moduli `round23/mine/even23.py`, `look23.py`, `count23_4.py`, each with its output;", "my count of the brief's multiset before the round, `round23/mine/least23.py` with `least23-m23.out`; for the even moduli `round23/mine/even23.py`, `look23.py`, `count23_4.py` and the later programs beside them, each with its output;", 'words 44, sixth item, mine')
# 44: whose the 8206 is
rep(MS, "and twenty-two elements at divisors prime to 3 have their number, 8206; the rows are not done.]", "and twenty-two elements at divisors prime to 3 have their number, 8206 (the fourth text of section 38, given the texts named there); the rows are not done.]", 'words 44, seventh item, mine')
# 44: "Against statement 3" on the page of statements
rep(MS, "and for m = 23 the exact value of section 38, %s.]\" % GIVEN", "and for m = 23 the exact value of section 38, %s; so the bounds of statement 4 are the best that is proved for odd m only from 25 on.]\" % GIVEN", 'words 44, fifth item, mine')
# 45: afternoon and evening
rep(D, "Four texts of the evening of 30 November give the value, on two roads;", "Four texts of the late afternoon and evening of 30 November give the value, given the texts of the sections before, on two roads;", 'words 45 and 46, mine')
rep(D, "My brief of the evening of 30 November gave four roles", "My brief of the late afternoon of 30 November (the four were launched a few minutes after section 37 was posted; their texts say \"afternoon\", my short forms \"evening\", for one sitting that ran into the evening) gave four roles", 'words 45, mine')
# item 4: what the section left out
rep(MP, "The value for twenty-three stands on the values and numbers of the eight sections before it, each with its own cautions.\")",
    "The value for twenty-three stands on the values and numbers of the eight sections before it, each with its own cautions. \"\n"
    "             \"*More that the texts say of themselves* (the reader of the words asked for these). The second road does without N22 because of O23's own lemma on twenty-two elements, which O23 names first among what it is least sure of: \" + Q('O23', \"written last and the least read\") + \". The new places were tested on few multisets: T23, \" + Q('T23', \"the multisets of these situations are few and built by me for the very structures that the proof names\") + \"; K23, \" + Q('K23', \"A configuration that no builder reaches would not be seen\") + \". There was no real search at twenty-three: T23 has \" + Q('T23', \"a look only (46 exact counts\") + \", and my search program does not fit the memory limit there. T23's author took two numbers of the nineteen-element text as T21 quotes them, without reading their statements; its third referee looked the numbers for few elements up at their sources. Three authors report small breaches of my brief's rules for running programs (a waiting loop, a third process, commands outside the wrapper), each saying that no count depends on it. By modulus the texts say more than the box: T23's Proposition 3 and K23's Proposition 4 give the largest count for each set of the primes from 11 to 23, and O23's Corollary P23 limits for the moduli prime to 3, to 5 or to 7. Three quick searches in print of my own found no statement of this kind (`lean-lift/even/round23/searches-in-print.md`).\")",
    'what the section left out (the words reader\'s item 4), mine, with quotations by Q')
# the quotations that the readers' New texts bring are held against their files by make_pieces38.py (asserts added)
rep(MP, "for f, t in P.items():\n    assert '@@' not in t and '  ' not in t, f",
    "# quotations that the readers' replacements brought in (first reading), each held against its file\n"
    "for src, w in (('K23', \"I opened no other role's folder\"), ('O23', \"written last and the least read\"), ('T23', \"Lemma B19, Lemma C18: the numbers as T21 quotes them; statements and proofs not read\"),\n"
    "               ('K23', \"I did not hold K21's wording against T19's own text.\"), ('N22', \"the two signings of (2^11) were found independently in this round by T23 and by O23, each as returned\"), ('T23', \"the third is T19's statement for 19 with twenty-three for nineteen\")):\n"
    "    assert norm(w) in SRC[src], (src, w)\n"
    "for f, t in P.items():\n    assert '@@' not in t and '  ' not in t, f", 'asserts for the quotations brought in, mine')
for f, t in TXT.items(): io.open(f, 'w', encoding='utf-8').write(t)
print('\n'.join(done)); print(len(done), 'replacements in', len(TXT), 'files')
