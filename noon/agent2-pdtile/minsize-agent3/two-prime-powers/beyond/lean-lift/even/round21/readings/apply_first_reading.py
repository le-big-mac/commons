"""Section 37, after the first reports of the two readers: the replacements in section-37.draft.md, make_pieces37.py,
make_small37.py, slips.txt, index-line37.txt and owner-note37.txt.  The readers' Old and New are taken by program from the
parsed reports (W<i>: an index of findings-words.json; N<i>: of findings-numbers.json); where two findings name one
stretch, or where I made a finding otherwise, it is said at its place.  My own held changes (my-own-changes-held.txt) are
made here too.  The picture's changes are in ~/signspicture/v9/v9_patch2.py.  Run once.  usage: apply_first_reading.py"""
import io, json, re
WJ = json.load(open('findings-words.json')); NJ = json.load(open('findings-numbers.json'))
TXT = {}; done = []
def load(f):
    if f not in TXT: TXT[f] = io.open(f, encoding='utf-8').read()
def rep(f, a, b, tag):
    load(f); assert TXT[f].count(a) == 1, (tag, f, TXT[f].count(a), a[:80]); TXT[f] = TXT[f].replace(a, b); done.append('%s: %s' % (f, tag))
def take(f, src, i, new=None):
    pr = (WJ if src == 'W' else NJ)[i]
    rep(f, pr['old'], pr['new'] if new is None else new, '%s%d (finding %s)%s' % (src, i, pr['finding'], '' if new is None else ', made otherwise'))
D, MP, MS, SL, IX, ON = 'section-37.draft.md', 'make_pieces37.py', 'make_small37.py', 'slips.txt', 'index-line37.txt', 'owner-note37.txt'
MSET = "[3731716, 2220206, 8453433, 4375359, 2966952, 4231215, 7526166, 8884776, 7345656, 6497856, 1175916, 3440646, 4788156, 646326, 2446236, 5954496, 1475196, 9474306, 8173146, 2057106, 7140786]"
assert MSET in NJ[4]['new']
# ================= the draft
for i in (0, 1, 30, 31, 32, 55, 57): take(D, 'W', i)
take(D, 'N', 7)
# W33 (finding 15: a lift that my programs did not build) is conditional on the other reader; that reader built and counted
# the lift, and found a better one (N4, offered), which I have counted since; with its finding 5 (the upper end 496916), whose
# one computed step I redid.  One passage, written here:
rep(D, "the best lift of the multiset of the box to Z_9699690 has 496876 (`look21.py`: the least overlap of its bad set with a twist is 48). This computation is mine and no referee has read it.",
    "the best lift of the multiset of the box to Z_9699690 has 496876 (`look21.py`: the least overlap of its bad set with a twist is 48; my programs built no such lift; this section's reader of the numbers built it and counted it from the definition). The first of the two numbers is attained: " + MSET + " on Z_9699690 has 496908 bad signings (a multiset of that reader's: one with 248462 modulo 4849845 in which three of the five and all three of the three further elements are single elements of 7, lifted by a pattern that moves three of the four single elements of 5; counted by the reader from the definition, and since by my test modulo two primes, `count21_2.py`: 248462 modulo 4849845, 496908 on Z_9699690). And the upper end comes down a little by an argument of the same reader, which nobody else has read: given also T21's Proposition T2 (who has 248460) with the text's account of the bad signings, a multiset with 248460 modulo the odd part has at most 496904 on such a modulus, or at most 496868 if it is of the proposition's family with one element against condition (ix) (the eight sets then have an overlap of at least 52 with their twist, in each of 29 types: the reader's count, which I redid with `even_core21a.py`), and every other multiset has at most twice 248458: **at most 496916**. The computation for the 21 types is mine; no referee of the three texts has read it; the reader of the numbers redid it with a program of its own and has the same least overlap type by type.",
    'W33 (finding 15) with N4 and the numbers reader\'s finding 5, made otherwise')
take(D, 'N', 5, new="(between 496908, the reader's multiset under \"On even moduli\", and 496920, given Theorem 2; at most 496916 given also Proposition T2, by the reader's argument)")
# the words reader's finding 29 (offered, no replacement): K21's proposition says more
rep(D, "every multiset with neither 248462 nor 248460 has at most 248458, which occurs.", "every multiset with neither 248462 nor 248460 has at most 248458, which occurs; K21's proposition also says which multisets of the setting M have exactly 248458.", 'finding 29 of the words reader, mine in its words')
# what the section left out (the words reader, offered): the accounting of section 17's third text
rep(D, "Twenty-three elements: nothing since section 30's table.", "Twenty-three elements: nothing since section 30's table. The accounting of section 17's third text was not run again with the value for twenty-one put in.", 'left out: the accounting')
# ================= make_pieces37.py
for i in (2, 3, 10, 11, 12, 13, 14, 15, 18, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 35, 37, 39, 40, 61, 62, 63): take(MP, 'W', i)
# W36 (finding 16, second replacement) and the numbers reader's N1 name one stretch: the numbers reader's New (it names the program)
take(MP, 'N', 1); take(MP, 'N', 2)
# N0 (the "Given" of the bound on twice an odd modulus), with what the sharper 496916 needs
take(MP, 'N', 0, new=NJ[0]['new'] + " (the sharper 496916 also T21's Proposition T2 and the reader's argument)")
# N3 names the stretch of W22 (finding 8), which is made above with the words reader's New; nothing more to do
# W56 (finding 27, offered): section 35 underneath; its quotation of the table text by program
rep(MP, WJ[56]['old'], "\") and its Lemma A15 (that text's Lemma N20 is in turn given statements of section 35's eighteen-element text, by its part 0: \" + Q('T20', \"From T18: Tool 1, Fact E, Lemma A13 (in Lemma N20)\") + \"; T21 quotes nothing of section 35); the numbers for two to seventeen elements", 'W56 (finding 27), made otherwise: the quotation by program')
rep(MP, "FILES = {'T21': R + 't21/result.final.md',", "FILES = {'T20': 'round20/t20/result.final.md', 'T21': R + 't21/result.final.md',", 'the table text among the sources')
# W58, W59, W60 (finding 31, offered: the table was made five times); the first referee's own words by program, under its name
rep(MP, WJ[58]['old'], "made five times over: by T21's author and by K21's", 'W58 (finding 31)')
rep(MP, "(\" + Q('tb', \"Every number is equal: 994, 944, 272, 258, 20, 18, 6, 4\") + \"; K21's referee: \" + Q('rk', \"written from the definition of F_q(P; v, e); each piece counted by going through its signings\") + \"). \"",
    "(\" + Q('tb', \"Every number is equal: 994, 944, 272, 258, 20, 18, 6, 4\") + \"; K21's referee: \" + Q('rk', \"written from the definition of F_q(P; v, e); each piece counted by going through its signings\") + \"), and, beside its own part, by T21's first referee (\" + Q('ta', \"All equal to the text's.\") + \"). \"", 'W59 (finding 31), made otherwise: each quotation under its speaker')
rep(MP, WJ[60]['old'], WJ[60]['new'], 'W60 (finding 31)')
# finding 36 (offered): the quotation goes on; finding 34: "of this kind"
rep(MP, "Q('T21', \"the first referee found no forerunner of it\")", "Q('T21', \"the first referee found no forerunner of it, by a search for its words\")", 'finding 36: the quotation whole')
rep(MP, "One crossing: the two hand arguments", "One crossing of this kind: the two hand arguments", 'finding 34')
# what the section left out (the words reader, all offered): four new items under "What a reader should also know", and one clause on O21's Remark F
rep(MP, "  + \"- *O21's sharper statements* (its Statements 11 to 16)",
    "  + \"- *The proofs of the quoted statements were not refereed again in this round.* T21's third referee: \" + Q('tc', \"**Proofs of the quoted statements**: none, in T19, T20, N1, T12 to T17, Q3 or Theorem Q. Of T19 I read part 1's setting, Lemmas K and K′ (statements), and the statements and proofs of L7, the two tools, B19, C18, D19, S19.\") + \" They were refereed in their own rounds (sections 17 and 30 to 36).\\n\"\n"
    "  + \"- *The texts' tests are random.* \" + Q('T21', \"The tests are random and small\") + \" (T21); \" + Q('K21', \"The tests are random, not exhaustive\") + \" (K21); \" + Q('O21', \"The tests are random and short\") + \" (O21).\\n\"\n"
    "  + \"- *That the two ranges are all multisets* was read lightly by the referees (O21's referee read of K21 \" + Q('ro', \"only part 0 and Proposition M1's statement\") + \"; K21's referee at its second look: \" + Q('rk2', \"The two ranges are complementary.\") + \"); this section's reader of the numbers then held the two texts' definitions of the setting M against each other clause by clause and on 20000 random multisets, and found each multiset in the range of exactly one.\\n\"\n"
    "  + \"- *Three referees report small breaches of my rules for programs* (T21's first: \" + Q('ta', \"two short Python calls outside the wrapper\") + \"; its second: \" + Q('tb', \"for a moment three Python processes of mine existed\") + \"; K21's: \" + Q('rk', \"One rule broken\") + \"); each says what it was, and no result is said to rest on it.\\n\"\n"
    "  + \"- *In print.* Three quick searches of mine by words found no statement of this kind (`lean-lift/even/round21/searches-in-print.md`; summaries only; worth as little as the searches of sections 30 to 36).\\n\"\n"
    "  + \"- *O21's sharper statements* (its Statements 11 to 16)", 'left out: four items and the searches in print')
rep(MP, "in T21 and K21, that no final file existed. The readings as they ended are told here under \\\"How it was checked\\\".\\n\"", "in T21 and K21, that no final file existed; and T21's part 5 still says \" + Q('T21', \"read by nobody since\") + \" of the referees' additions, against its own part 0. The readings as they ended are told here under \\\"How it was checked\\\".\\n\"", 'left out: a stale sentence of T21')
# the ratios of the lengths, asserted (finding 8 and the numbers reader's finding 3)
rep(MP, "# ---- How it was checked\n", "assert round(F['t21']['final_words'] / F['t21']['returned_words'], 1) == 1.9 and round(F['o21']['final_words'] / F['o21']['returned_words'], 1) == 1.7 and round(F['k21']['final_words'] / F['k21']['returned_words'], 1) == 1.4\n# ---- How it was checked\n", 'the ratios asserted')
# ================= make_small37.py
for i in (4, 5, 6, 38, 44, 45, 64): take(MS, 'W', i)
# the status line of the page of statements (finding 22, first replacement; my parser missed the pair): the reader's New, with what the other reader has since counted
t = io.open('report-reader-words.md', encoding='utf-8').read(); a = t.index("Status line; section 37 has each of these cautions: ``") + len("Status line; section 37 has each of these cautions: ``"); b = t.index("`` → ``", a); c = t.index("``", b + 7)
old, new = t[a:b], t[b + 7:c]
x = "The multiset on Z_19399380 that attains the least share is from a run of mine, counted by a test modulo two primes and not from the definition; that no modulus that is twice an odd number has twice 248462 is a computation of mine from the first text's list, which no referee has read."
assert new.count(x) == 1
new = new.replace(x, "The multiset on Z_19399380 that attains the least share is from a run of mine, counted by my test modulo two primes and, from the definition, by section 37's reader of the numbers; that no modulus that is twice an odd number has twice 248462 is a computation of mine from the first text's list, which no referee of the three texts has read and which that reader redid with a program of its own.")
rep(MS, old, new, 'finding 22 (the status line), made otherwise in one sentence: the other reader counted and redid')
# W46, W47 (finding 23) and W48, W49 (finding 24) are conditional on the other reader, which counted the multiset from the definition
take(MS, 'W', 46, new="attained on Z_19399380 (a multiset from a run of mine, counted by my test modulo two primes and, from the definition, by section 37's reader of the numbers) and, by a computation of mine from the list of the first twenty-one-element text, on no modulus")
take(MS, 'W', 47, new="attained on Z_19399380 (a multiset from a run of mine, counted from the definition by section 37's reader of the numbers) and (by a computation of mine from the first twenty-one-element text's list, which that reader redid) on no modulus")
x = "The marking on the clock of 19,399,380 hours is from a run of my own of 30 November; its count is by a test of mine with large numbers in place of exact arithmetic, not a count from the definition. That no clock whose number of hours is twice an odd number will do for twenty-one marks is a computation of mine from the list of the first proof; no referee of the proofs has read it."
assert WJ[48]['new'].count(x) == 1
take(MS, 'W', 48, new=WJ[48]['new'].replace(x, "The marking on the clock of 19,399,380 hours is from a run of my own of 30 November, counted again by a fresh instance in exact arithmetic. That no clock whose number of hours is twice an odd number will do for twenty-one marks is a computation of mine from the list of the first proof; no referee of the proofs has read it, and the same fresh instance did it again with a program of its own."))
rep(MS, "(a marking from a run of mine of 30 November@@COUNTED@@)", "(a marking from a run of mine of 30 November, counted again by a fresh instance)", 'the mark for the recount, filled')
# W34 / N6 (the lower end on twice an odd modulus): the numbers reader's multiset, counted by both
take(MS, 'N', 6, new="and at least 496908 (a lift of another multiset with 248462, found by section 37's reader of the numbers, counted by it from the definition and by me with my test)")
rep(MS, "twice 248462 is reached on Z_19399380, a modulus divisible by 4@@COUNTEDS@@.]", "twice 248462 is reached on Z_19399380, a modulus divisible by 4.]", 'the mark for the recount, dropped (the clause is in the sentence now)')
# my own, following from the numbers reader's finding 4: the clock page's bracket and the Files entry and the row name what is new
rep(MS, "one fewer than the table's %s, so that twice is not reached there, as for seventeen and nineteen marks.]\" % (c(19399380), c(124230), c(524288), c(124231))",
    "one fewer than the table's %s, so that twice is not reached there, as for seventeen and nineteen marks. A marking on such a clock, of %s hours (twice %s), has %s in %s failing (found and counted by a fresh instance on 30 November, and counted again by a test of mine).]\" % (c(19399380), c(124230), c(524288), c(124231), c(9699690), c(4849845), c(124227), c(524288))", 'mine: the marking with 496908 on the clock page')
rep(MS, "assert round(100 * 124231 / 1048576) == 12 and round(100 * 124231 / 524288) == 24", "assert round(100 * 124231 / 1048576) == 12 and round(100 * 124231 / 524288) == 24 and Fr(496908, 2097152) == Fr(124227, 524288) and 2 * 4849845 == 9699690", 'mine: asserted')
rep(MS, "for the even moduli `round21/mine/even_core21.py`, `look21.py`, `count21_4.py`, each with its output;", "for the even moduli `round21/mine/even_core21.py`, `look21.py`, `count21_4.py` and, after the reading, `count21_2.py` and `even_core21a.py`, each with its output;", 'mine: the two new programs in the row')
# ================= slips.txt, the index line, the note to the owner
take(SL, 'W', 17); take(SL, 'W', 41)
take(IX, 'W', 7); take(IX, 'W', 53); take(IX, 'W', 54)
rep(IX, "for the multisets with the single structure at 3, at 5 and at 7 alone;", "for the multisets with the single structure at 3, at 5 and at 7 and for no others;", 'finding 36')
rep(IX, "(a test of mine modulo two primes@@COUNTED@@)", "(a test of mine modulo two primes; counted again from the definition by this section's reader of the numbers)", 'the mark for the recount, filled')
rep(IX, "(at most 496920 there)", "(at most 496920 there; 496908 occurs, by a multiset of the same reader)", 'mine: the lower end')
take(ON, 'W', 8); take(ON, 'W', 16); take(ON, 'W', 19); take(ON, 'W', 51); take(ON, 'W', 52)
take(ON, 'W', 50, new="and it is reached on a clock of 19,399,380 hours, a number divisible by 4 (a marking from a run of mine, counted again in exact arithmetic by the fresh instance that read my account for its numbers; the 400,057 in 524,288 above rests on it).")
rep(ON, "where it was true for a few minutes.", "where it was true for a few minutes; and a file of mine recorded the time at which I wrote a message as the time at which I sent it (corrected before anything was posted with it).", 'finding 36: the fifth slip')
for f, s in TXT.items(): io.open(f, 'w', encoding='utf-8').write(s)
print(len(done), 'replacements made'); open('apply_first_reading.out', 'w').write('\n'.join(done) + '\n')
