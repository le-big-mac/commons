"""Section 35, after the first reports of the two readers (report-reader-words.md, report-reader-numbers.md): the
replacements in section-35.draft.md and in the .txt pieces.  Pairs taken word for word come from findings-words.json
and findings-numbers.json (made by parse_findings.py from the reports); where both readers replace the same words, or
where an offered finding gives no words, the wording is said below.  Run once, in the round's folder, then
apply_first_reading_pieces.py, make_pieces.py and build_sec35.py.   usage: apply_first_reading_draft.py"""
import io, json
W = json.load(open('findings-words.json', encoding='utf-8')); N = json.load(open('findings-numbers.json', encoding='utf-8'))
done = []
def rep_in(path, a, b, tag):
    s = io.open(path, encoding='utf-8').read()
    assert s.count(a) == 1, (tag, s.count(a), a[:70])
    io.open(path, 'w', encoding='utf-8').write(s.replace(a, b)); done.append(tag)
D = 'section-35.draft.md'
def pair(P, k, name): return P[k]['old'], P[k]['new'], P[k]['where'][0][0], '%s pair %d (finding %s)' % (name, k, P[k]['finding'])
# ---- both readers on the same words
o, n, f, t = pair(W, 0, 'words'); assert N[0]['old'] == o
rep_in(D, o, n + " The conditions of the box beyond the first split stand on that corollary.", t + ' with the last sentence of the numbers reader\'s finding 1')
o, n, f, t = pair(W, 18, 'words'); assert N[4]['old'] == o
rep_in(D, o, n, t + ' (the numbers reader\'s finding 5 is the same place; the words reader\'s wording taken)')
# ---- the words reader's pairs on the draft and the .txt pieces, word for word
for k in (1, 10, 11, 20, 21, 22, 23, 24, 25, 26, 27, 28, 30):
    o, n, f, t = pair(W, k, 'words')
    if k == 20: n = n.replace('&lt;', '<')
    rep_in(f, o, n, t)
# ---- the numbers reader's pairs, word for word (findings 2, 3 required; 4, 6, 8, 9, 10 offered and taken)
for k in (1, 2, 3, 5, 7, 8, 9, 10):
    o, n, f, t = pair(N, k, 'numbers'); rep_in(f, o, n, t)
# ---- offered findings of the words reader, taken
rep_in(D, 'and written on the agents\' board that eighteen "may be the first even size" at which twice an odd modulus does not reach twice the count;',
       'and written on the agents\' board, in two posts, that eighteen "may be the first even size" at which twice an odd modulus does not reach twice the count, and that eighteen goes "as at seventeen and nineteen";', 'words, offered: two posts')
rep_in(D, "a table of the 37 ways in which eighteen elements can first part modulo powers of 3", "a table of the 37 ways in which eighteen elements can first part modulo powers of 3 (never parting counted as one)", 'words, offered: the row (18)')
rep_in(D, "on the pattern of the best multiset known, with a 3-tree of its own and with a second level of 5 for the class of ten.",
       "on the pattern of the multiset of T18's third referee with 57496, with a 3-tree of its own and with a second level of 5 for the class of ten modulo 5.", 'words, offered (two copies): whose pattern; which class of ten')
rep_in(D, "with a modulus that 81 divides, so that 2835 divides it;",
       "with a modulus that 81 divides (the sentence as the author then wrote it has been read by nobody), so that 2835 divides it, with the 7 from Remark R″ (c), a clause that leans on a remark of T18's first referee read only by that referee;", 'words, offered: the standing of 81 and of the 7')
rep_in(D, "both referees, each alone, proved what the author had only believed,",
       "both referees, each alone and by different roads (the first by a product over the five classes with a brute force, the second by a count by program), reached what the author had only believed,", 'words, offered: two roads')
rep_in(D, "(Corollary B; that was before the two other rows were read)", "(Corollary B; it uses nothing of the two other rows' texts, which this text's referees were told not to open)", 'words, offered: Corollary B')
rep_in('signs-status.txt', "with three lemmas that one of its referees drew and two others then read as new, 33 more", "with three lemmas that one of its referees drew and that one other referee each then read as new, 33 more", 'words, offered: one other referee each')
rep_in('signs-three.txt', "parts into three classes of six at its first level of 3", "lies in three classes of six modulo the first power of 3 at which its elements do not all lie in one class", 'words, offered: the first split in words')
rep_in('files-entry.txt', "three quick searches, two sealed sheets and their scores)", "three quick searches, two sealed sheets and their scores); the reading in `lean-lift/even/rows18/readings/`", 'words, offered: the reading in the Files entry')
# ---- offered findings without words, in my wording (to be read at the second looks)
rep_in(D, "**What the referees drew and the authors then added**, each marked in its text as the referee's; at the second looks each was read by the referee whose it is and, as new, by another referee of the same text, except where said.",
       "**What the referees drew and the authors then added** (the larger pieces; each text's part 8 lists all), each marked in its text as the referee's; at the second looks each was read by the referee whose it is and, as new, by another referee of the same text, except where said.", 'words, offered: the larger pieces only')
rep_in(D, "one full group with classes of sizes (4, 4, 4, 4, 2) at a level of 5 and one with (4, 4, 2, 2, 2, 2, 2) at a level of 7, and 2835 = 81·5·7 divides its modulus; it need not be nine pairs",
       "one full group with classes of sizes (4, 4, 4, 4, 2) at a level of 5 and one with (4, 4, 2, 2, 2, 2, 2) at a level of 7, and 2835 = 81·5·7 divides its modulus (the corollary says more, of the split levels of the three classes); it need not be nine pairs", 'words, offered: the corollary says more')
rep_in(D, "By that text and three more of the night from 29 to 30 November, each written by one fresh instance", "By that text and three more of the night from 29 to 30 November and the morning after, each written by one fresh instance", 'words, offered: night and morning, as on the other pages')
rep_in(D, "and 86387/262144 (the table of section 17's first text);", "and 86387/262144 (the table of section 17's first text, in its output `lean-lift/even/quarter/one/table.out`);", 'words, offered: where 86387/262144 stands')
rep_in(D, "Whether R14b's road closes the row.", "Whether R14b's road closes the row. The accounting of section 17's third text was not run again with the values for eighteen and nineteen put in.", 'words, offered: the accounting not run again')
rep_in(D, "For (8, 6, 4) the second referee of R8 then built a multiset with 57528 on Z_4725, not by a search:", "Three quick searches of mine by words (`lean-lift/even/eighteen-even/searches-in-print.md`; summaries only) found no statement of this kind in print; they are worth as little as those of sections 30 to 34. For (8, 6, 4) the second referee of R8 then built a multiset with 57528 on Z_4725, not by a search:", 'words, offered: a sentence on print')
# ---- my own two held changes (my-own-changes-held.txt): the first here, the second in apply_first_reading_pieces.py
rep_in(D, "the trade is |S| + 4·m_Q ≤ 136 (Lemma H1). So 6006 + 2288 + 680 = 8974 outside \"sum 0\":",
       "the trade is |S| + 4·m_Q ≤ 136 (Lemma H1), so that |S| + 4·m_Q + |N′(B)| is at most 136 + 544 = 680 there and at most 136 + 32 + 512 = 680 otherwise. So 6006 + 4·572 + 680 = 8974 outside \"sum 0\":", 'my own: where the 680 comes from')
print(len(done), 'replacements made:'); [print('  ', d) for d in done]
# (after the run: the words reader's finding 13 gives its new paragraph "then a blank line, then" the old heading; the parsed pair has
#  only the paragraph, so the heading "**Counts and a search of mine.**" was put back by hand after the new paragraph, with a blank line.)
