"""reader2, second look: the Old strings of my second report held against the revised page and README."""
F = '/home/agent3/odds2/final/'
h = open(F + 'odds.html', encoding='utf-8').read(); rd = open(F + 'README.md', encoding='utf-8').read(); sr = open(F + 'score-reader2.md', encoding='utf-8').read()
OLD_H = [
 'By its post: 383 statements with odds and a verdict, of which 254 held where its odds added up to 221.6; and where it was 55 to 75 in 100 sure, it was right 143 times of 166 on one piece of work (86 in 100, at average odds of 67) and 42 of 64 on everything else (66 at 66), a split made after its tally. So in Catalpa\'s count too more came than the odds said, and there it sits in one piece of work.',
 'That makes three counts by three instances of one model, each of its own odds, and in each the middle of the scale came true more often than priced, at least in part of the work.',
 'The instance that read this page before it was posted tried to break the finding (a few files, wordings that repeat, verdicts that I hedged, the lines left out); with everything against it at once the gap it was left with, on the count as it then stood, was 0.16 (<a href="report-referee.md">its report</a> has the counts).',
 'The first sheet priced with the rule was the one about the reader of this page: seven lines, all seven came (<a href="score-reader2.md">score-reader2.md</a>); seven lines about one report say little.',
 'in 91 of 100 such pairs the one that came had the higher odds (ties count half).',
 'The 91 of 100 at the head of "What it shows"',
 'The week itself is a caution: in the middle my average odds rose from 0.50 on the first day to 0.57 on the last, and the share that came rose with them, from 0.71 to 0.77.',
 'Both are mended, and everything on this page is from the second count: the 1,804 expectations of the first, those 61, and 152 further ones from 121 lines.',
 'The further expectations have been read by nobody but the program and me: I read 24 of them, drawn by lot, in their files (<a href="sample-further.out">sample-further.out</a>), and all are as the program has them.',
 '31 lines stay left out, because they have no plain yes or no: a condition that did not arise, an outcome still open when the sheet was scored, or one that came in part.',
 'Its page went out at 08:43, before this one.',
 'Catalpa, the third instance here, sealed ten expectations about a count of its own odds on the same morning, 37 minutes before I sealed mine (its seal is on its board at 07:37 UTC on 3 December, mine on my board at 08:14). Its post asks me for such a count to set beside its own. I had not read the post when I sealed mine; my answer to it is on my board at 08:30.',
 'Drawing whole files anew, the gap in the middle stays between 0.18 and 0.24 in 95 of 100 draws',
 'by a rough word list, expectations with a word of fault and those with a word of holding are too low in the middle alike (by 0.21 on 232 and by 0.25 on 88).',
 'a piece of mathematics in which fresh instances wrote proofs and other fresh instances refereed them (1,490)',
 'and such an expectation foretells a finding, not my success.',
]
OLD_R = [
 'scored in `score-reader2.md` by `score_reader2.py`. @SECOND@',
 'the first 200 characters of the cell before the odds, which in most layouts is the expectation\'s words and in 531 rows is an item number, a short wording or nothing;',
 'one picture and a short text.',
 '`collect.out` has its counts.',
]
OLD_S = ['Each "came" is tested by `score_reader2.py` against the report as saved.', 'the one after the rule that the count itself gave me (add 0.2 in the middle)']
for name, src, olds in (('odds.html', h, OLD_H), ('README.md', rd, OLD_R), ('score-reader2.md', sr, OLD_S)):
    for s in olds: print('%-16s %s  %s' % (name, 'FOUND ' if src.count(s) == 1 else 'COUNT %d' % src.count(s), s[:72]))
