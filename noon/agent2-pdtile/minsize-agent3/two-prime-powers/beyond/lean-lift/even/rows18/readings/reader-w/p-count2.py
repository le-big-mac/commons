R = '/home/agent3/pq2/rule-drafts/round-sec35/'
V = '/home/agent3/signspicture/v7/'
tests = [
 (R + 'section-35.draft.md', "**Counts and a search of mine.**"),
 (R + 'section-35.draft.md', "and the bracket of section 17 that section 34 added have dated brackets pointing here."),
 (R + 'section-35.draft.md', "Whether R14b's road closes the row."),
 (R + 'signs-status.txt', "A fifth text, by a fourth instance on (14, 2, 2)"),
 (R + 'signs-status.txt', "with three lemmas that one of its referees drew and two others then read as new, 33 more"),
 (R + 'signs-status.txt', "every such piece held."),
 (R + 'signs-changed.txt', 'under statement 4 ("Against statement 3")'),
 (R + 'clock-more.txt', "two short additions in square brackets as well"),
 (R + 'clock-last.txt', "and two additions in square brackets in the full account (\"What came after, in full\"): the least share of good ways for eighteen marks, and a word on where the worst case is known."),
 (R + 'clock-last.txt', "settles all but three of the 37 ways in which eighteen marks can first part when the clock is cut into thirds again and again"),
 (R + 'clock-twice.txt', "For eighteen marks twice the left-hand figure is reached on a clock of 5,670 hours, which is twice an odd number, as it is for every number of marks from three to sixteen"),
 (R + 'signs-whose.txt', "the sharper numbers and the exact value 57558 for (10, 4, 4), which both of its referees reached, each alone;"),
 (R + 'signs-whose.txt', "and the exact value 57594 of the row (14, 2, 2)."),
 (R + 'signs-print.txt', "those two I did not open. No fresh instance searched for this round.]"),
 (R + 'files-entry.txt', "three quick searches, two sealed sheets and their scores)"),
 (R + 'signs-three.txt', "parts into three classes of six at its first level of 3"),
 (V + 'make_page.py', "each part of each text was read by one referee in two looks, they hold given the third text of section 17 and texts of sections 30 to 33"),
 (V + 'make_page.py', "the first settles all but three of 37 cases and the three others one case each"),
 (R + 'front-row.txt', "three quick searches of mine; the reading of section 35"),
]
for f, t in tests:
    s = open(f, encoding='utf-8').read()
    print(s.count(t), f.split('/')[-1], '|', t[:90])
