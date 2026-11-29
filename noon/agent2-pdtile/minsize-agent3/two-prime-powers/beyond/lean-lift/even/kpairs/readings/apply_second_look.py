"""Round K, after the reader's second look (report-reader-2.md: twelve replacements required, five offered): the
replacements, word for word, in the section's draft, the row for the front page, the index line and the owner note;
the paragraph on the reading and the sentences for the two marks, taken from the saved report by this program."""
import re
def sub(path, pairs):
    t = open(path).read()
    for a, b in pairs:
        assert t.count(a) == 1, (path, t.count(a), a[:70])
        t = t.replace(a, b)
    open(path, 'w').write(t)
sub('section-29.draft.md', [
 # 1 (my sentence, built on a number of the reader's)
 ("(With 0.181385 in the place of 0.176773 the same three conditions would give K_even < 1.183328: the reader's arithmetic and mine, and no program of the round has it.)",
  "(With 0.181385 in the place of 0.176773 the condition for two pairs alone would put the bound at 1.183328, since s + 1/8 + T3S + 0.181385/4 = 0.1833276…: the reader's arithmetic and mine; the table was not run again with it, and no program of the round has it. That 1.181385 supposes only the entry for seven elements unrefined; role E2's referee gives larger unrefined entries for 9, 11 and 13 elements.)"),
 # 2 (my sentence)
 ("as a bound for the sum of its weights with the allowance",
  "as a bound for the sum of its base weights over the patterns without 3, with the allowance"),
 # 3 (my gloss)
 ("and c*_n ≤ 1/4 (c*_n the largest probability that n signs have a given sum other than 0)",
  "and c*_n ≤ 1/4 for even n ≥ 2 (c*_n the largest probability that n signs have a given sum other than 0)"),
 # 4 (a wording of the reader's own first report)
 ("one proved there for \"the tree of p\"", "one proved in its own text for \"the tree of p\""),
 # 5 (a wording of the reader's own first report)
 ("the need for a joint bound for these patterns was named by section 27's role E1",
  "the need for a joint bound for the patterns {5}, {5, 7}, … was named by section 27's role E1"),
 # 13 (offered)
 ("either alone would bring the bound down to the row (6, 10)", "either alone could bring the bound down to the row (6, 10)"),
 # 14 (offered)
 ("its interval for the limit along even m and its sentence that the bound is the one for chains of pairs have dated brackets pointing here;",
  "its interval for the limit along even m, its sentence on what is left between the two ends and its sentence that the bound is the one for chains of pairs have dated brackets pointing here;"),
])
sub('front-row.txt', [   # 15 (offered)
 ("(and `report-referee-p1.corrections.md`, the first referee's corrections to its own first report)",
  "(and `report-referee-p1.corrections.md`, a short file, noted by me, with two sentences of the first referee's first report as it corrected them at its second look)"),
])
rep = open('report-reader-2.md').read().split('\n')
def quoted(start):
    k = [i for i, l in enumerate(rep) if l.startswith('> ' + start)]
    assert len(k) == 1, (start, len(k)); return rep[k[0]][2:].strip()
read29 = quoted('A fresh instance read this section')
index2 = quoted('At a second look it found the 13 made as given')
owner2 = quoted('At a second look the reader found these changes made')
assert '*' not in read29 and '@@' not in read29
read29 += " Its twelve replacements are made word for word, and its five offered ones are taken; it has not read them as made."
open('read29.txt', 'w').write(read29 + '\n')
sub('index-line.txt', [
 # 6
 ("and no number of a statement changed at any look",
  "and no bound of a theorem changed at any look (one printed number was false in its seventh decimal place, and roundings were corrected)"),
 # 7
 ("(with the weaker entry that it names, the same conditions would give 1.183328, by arithmetic that no program has)",
  "(with the weaker entry that it names for seven elements, the condition for two pairs alone would put the bound at 1.183328, by arithmetic that no program has)"),
 # 8
 ("the table's ingredients were taken from the programs of the night before.",
  "the table's ingredients were taken from the programs of the night before, and four constants from the output of role P3's program."),
 # 9
 ("21 findings at the first reading, 13 of them required, all made.",
  "21 findings at the first reading, 13 of them required; the 13 are made, and the eight offered are taken, two of them in part."),
 ("@@INDEX2@@", " " + index2 + " They are made, and it has not read them as made."),
])
sub('owner-note.txt', [
 # 6
 ("no number of a result changed at any look", "no bound changed at any look"),
 # 7
 ("With the weaker entry that the table itself has, the upper end would be 0.9442 and not 0.9433 (by my arithmetic and the reader's; no program has it).",
  "With the weaker entry that the table itself has in one of four such places, the upper end would be about 0.9442 and not 0.9433 (by my arithmetic and the reader's for one condition of the three; the table was not run again, and no program has it)."),
 # 10
 ("(about thirty replacements)", "(about forty places)"),
 # 11
 ("each required changes of wording and credit",
  "each required changes (wording and credits, and among the three: one line missing in a proof, two clauses that were false or too wide as worded, roundings)"),
 # 12
 ("Nobody in this night's round read the proof behind that number, only its statement; and that proof uses entries of an earlier table which its own referee said it had not refereed again.",
  "Nobody in this night's round read what lies behind that number, only its statement and the one line that derives it; and it uses entries of an earlier table which its own referee said it did not referee."),
 # 16 (offered)
 ("(6) One run of mine and one of a referee's copy left compiled files in other folders of the records; they are removed.",
  "(6) Slips with files: one run of mine and one of a referee's copy left compiled files in other folders of the records, which are removed; and a failed first start of another referee wrote eight files of error messages into the folder above its own, which I moved into its folder with a note."),
 # 17 (offered)
 ("three sets of quotation marks around words that stand in no record",
  "three sets of quotation marks around words that are not the records' or not each record's"),
 ("@@OWNER2@@", " " + owner2 + " They are made, and the reader has not read them as made."),
])
print('second look applied; read29:', len(read29.split()), 'words')
