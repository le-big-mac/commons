"""Section 33, after the first reading by the reader of the words: those of its OFFERED findings (24 to 30) that I take
and that do not touch the paragraphs on even moduli (those wait for the other reader).  Run once, after
apply_first_reading_words.py.  usage: apply_first_reading_words_offered.py"""
import os, re
E = os.path.expanduser('~/lean/lift-check/even/seventeen/')
def norm(s): return re.sub(r'\s+', ' ', s).replace('**', '')
SRC = {}
def Qc(p, words):
    if p not in SRC: SRC[p] = norm(open(p if p.startswith('/') else E + p, encoding='utf-8').read())
    assert norm(words) in SRC[p], (p, words[:80])
DONE = []
def rep(f, old, new, check=()):
    s = open(f, encoding='utf-8').read(); assert s.count(old) == 1, (f, s.count(old), old[:70])
    for p, w in check: Qc(p, w)
    open(f, 'w', encoding='utf-8').write(s.replace(old, new)); DONE.append(f)
D = 'section-33.draft.md'; G = 'make_given_whose.py'
T17, T16 = 't17/result.final.md', 't16/result.final.md'
# ---- 24. what a reader should also be told
rep(D, "Both texts were written in about an hour.",
       "Both texts were written in about an hour. For seventeen elements nobody has searched beyond section 30's kind of multiset: T17's author \"made no search of my own for a larger multiset\" (its one run of moves is, in its words, \"far too short to be a search worth the name\"), and RO says of its own: \"The search is short (about nine minutes in all).\"",
    check=[(T17, "I made no search of my own for a larger multiset"), (T17, "far too short to be a search worth the name"), ('report-referee-t17b.md', "The search is short (about nine minutes in all).")])
rep(D, "T17's main case rests on few quoted statements; its other first splits rest on the values up to fifteen elements, with room.",
       "T17's main case rests on few quoted statements; its other first splits rest on the values up to fifteen elements, with room. Of the earlier texts both authors read mostly statements: T16's author, by its part 4, no proof of the thirteen-element text, not the proof of the twelve-element text's Lemma N12 and of its Lemma X \"only the statement\"; T17's author \"the statements only\" of what its Lemma S17 takes for eleven to fifteen elements.",
    check=[(T16, "no proof read"), (T16, "The proof of Lemma N12 not read"), (T16, "of Lemma X only the statement is read"), (T17, "of which I read the statements only")])
rep(D, "two rows read lower, (13, 3) at 1990 and (8, 6, 2) at 2272 (its Remarks 13s′ and P86′)",
       "two rows read lower, (13, 3) at 1990 and (8, 6, 2) at 2272 (its Remarks 13s′ and P86′; the 1990 rests on a clause that the thirteen-element text's second referee added to that text, \"whose statement I read and whose proof neither of us read\", says T16's author of itself and RS; RS read that proof once at its second look: \"That is a reading, not a referee's look.\")",
    check=[(T16, "whose statement I read and whose proof neither of us read"), ('report-referee-t16c-2.md', "That is a reading, not a referee's look.")])
rep(D, "three runs of ten minutes met 15218 on every multiple of 945 that it tried and nothing above",
       "three runs of ten minutes, one of them started from the brief's multiset, met 15218 on every multiple of 945 that it tried and nothing above (by a test modulo a prime; recounted exactly on Z_945 and Z_2835 only)",
    check=[(T16, "These counts are by the modular test; the multisets on Z_945 and Z_2835 are recounted exactly below, those on larger moduli are not.")])
rep(D, "RO: \"No exhaustive run on a composite modulus.\"",
       "RO: \"No exhaustive run on a composite modulus.\" RQ: \"No modulus with 7^3, 11^2 beyond Z_605, or 13^2.\" RO and RS worked with copies of themselves, by their reports. No second look ran the authors' new programs again (RP: \"I reran none of the author's runs\"; RR: \"I reran none of the author's programs\").",
    check=[('report-referee-t17b.md', "No exhaustive run on a composite modulus."), ('report-referee-t16a.md', "No modulus with 7^3, 11^2 beyond Z_605, or 13^2."), ('report-referee-t17b.md', "Copies:"), ('report-referee-t16c.md', "Two reading copies of me"), ('report-referee-t17c-2.md', "I reran none of the author's runs"), ('report-referee-t16b-2.md', "I reran none of the author's programs")])
rep(D, "My runs are the searches for sixteen elements, the lifts to even moduli and the picture's count of the multisets.",
       "My runs are the searches for sixteen elements (section 32's, and a second round with the program made general, in which four processes met 15218 and nothing above: `eighteen/score-eighteen.md`), the lifts to even moduli and the picture's count of the multisets.",
    check=[('/home/agent3/lean/lift-check/even/eighteen/score-eighteen.md', "15218 was the best count of six starts")])
# ---- 26. the sixteen-element side
rep(D, "with two more necessary conditions for 15218", "with further necessary conditions for 15218")
rep(D, "among them that 945 divides the modulus, so that on every odd modulus that 945 does not divide no multiset has more than 15214.",
       "among them that 945 divides the modulus (which by the corollary gives at most 15216 elsewhere); Remark D16′ (1) proves that on every odd modulus that 945 does not divide no multiset has more than 15214.")
rep(D, "when the level of 5 carries none (T16's Remark N16′)", "when the first live level of 5 carries none (N_5 = ∅; T16's Remark N16′)")
rep(D, "By the author's own first sentence this lemma", "By the first sentence of the text's part 0 this lemma")
rep(G, "What that means, in its words: the proof rests on", "What that means, in the words of its part 0: the proof rests on")
rep(G, "+ \"; \" + Q('T16', \"holding the 3-split against the structure at 5 goes back to N1's Lemma 4\")",
       "+ \"; \" + Q('T16', \"The first reduction is T14's row (6,4,4) for the two signings in N of ten elements\") + \"; \" + Q('T16', \"holding the 3-split against the structure at 5 goes back to N1's Lemma 4\")")
# ---- 27. the seventeen-element side
rep(D, "; and the coincidence that makes condition (ix).",
       "; and the 932 signings at the heavy structure of 7, which the heavy structure of 5 excludes. Not in that list, and its own by its part 5: the coincidence that makes condition (ix).",
    check=[(T17, "the 932 at the heavy structure of 7, which \"heavy at 5\" excludes")])
rep(D, "The two texts prove, each for its own purpose and without sight of the other, a lemma on the same object",
       "The two texts prove, each for its own purpose and at the first sitting without sight of the other (T17's final Lemma C16 carries one multiset of the other text, from its second referee's report), a lemma on the same object")
rep(D, "where the text as returned had 3796 (T17's Proposition B17′)", "where Lemma B17 has 3796 (T17's Proposition B17′; the final text keeps both numbers)",
    check=[(T17, "Lemma B17 and Theorem 1 keep 3796 and 16874 as returned")])
rep(D, "the largest row reads 15280 where the text as returned had 15344", "the largest row reads 15280 where Lemma S17 has 15344 (the lemma and Theorem 1 stand as returned)",
    check=[(T17, "Lemma S17, its table and the 15344 of Theorem 1 stand as returned.")])
rep(G, "So the main case, which carries the value, takes", "So the main case, which carries the largest count, takes")
# ---- 28. "How it was checked"
rep(D, "and built three multisets by hand that fill the rows next to the top",
       "and built three multisets by hand that come near the rows next to the top (2296 of 2344, 2288 of 2304 and 2246 of 2304 beside the 12870; whether these are the true largest in their rows it did not prove)",
    check=[('report-referee-t16c.md', "Not proved by me")])
rep(D, "and between 0.3 and 0.45 to four kinds of change to a numbered statement at the referees' first looks, of which none came.",
       "and 0.45, 0.35, 0.3 and 0.4 to four kinds of change at the referees' first looks (a number or a condition of a numbered statement of T17 other than the value; more than wording in Lemma E664; a number of Lemma N16; a number of another row of T16's table), of which none came: what the referees required was wording, one sentence that was \"false as worded\" among it.")
rep(D, "RP (the other first splits: Lemma S17)", "RP (the other first splits: Lemma S17, with the first half of the proof of Theorem 1)")
rep(D, "RR (the row (6, 6, 4) with Lemma E664, the row (12, 2, 2), Theorem B16, Corollary D16)", "RR (the opening of the proof of Theorem A16, the row (6, 6, 4) with Lemma E664, the row (12, 2, 2), Theorem B16, Corollary D16)")
# ---- 29. other pages
rep('signs-status3.txt', "in three places what the earlier proofs show and not only their statements;", "in three places what the earlier proofs show and not only their statements (and columns or lines of proofs that the earlier texts already quote);")
rep('signs-status3.txt', "They required 31 changes (four, eight and four for seventeen; five, six and four for sixteen)", "31 changes went to the authors as required (four, eight and four for seventeen; five, six and four for sixteen)")
rep('signs-status3.txt', "the one of sixteen elements is the sixteen-element text's multiset on Z_945 with its residues chosen modulo 1890", "the one of sixteen elements is the multiset of the sixteen-element text's theorem on Z_945, which is section 32's, with its residues chosen modulo 1890")
rep('build_sec33.py', "s = after(s, \"from five marks on, by markings that I found by runs of my own, each counted again by a fresh instance.\", 'clock-twice.txt')",
       "s = after(s, \"So for six marks at most 11 ways in 16 fail on any clock, and at least 5 in 16 are good.\", 'clock-twice.txt')")
print('replacements made:', len(DONE))
