"""Reader of the numbers: each "Old" of my findings must stand exactly once in the source file named."""
R = '/home/agent3/pq2/rule-drafts/round-sec48/'
def load(p): return open(R + p, encoding='utf-8').read()
OLD = [
 ('section-48.draft.md', '(each did, though three found a fault inside a change as made)'),
 ('pieces48.md', ', and the table text\'s "Given" has the values for eighteen and twenty elements as this note joins them, which no row needs given two remarks that section 48 names.]'),
 ('section-48.draft.md', 'at the two places of section 47 that tell the three values as joinings of this note only'),
 ('owner-note48.txt', 'This morning\'s note said'),
 ('section-48.draft.md', 'each sealed with its hash on my board before the work that it is about'),
 ('section-48.draft.md', 'Nobody has made that look-up for the texts of which the table for twenty-four takes a number.'),
 ('section-48.draft.md', '**given Theorems J24, J18, J20 and J22, each with all that it is given, β(24) = 1603055/8388608.**'),
 ('section-48.draft.md', 'What the value is given does not shrink by it: it is now also all that the three theorems name, with the referees\' remarks and the statements added after reports that the paragraphs above tell.'),
 ('pieces48.md', '[added @@NOW@@ UTC, 2 December: and, since section 48, as three texts of fresh authors, each read by two referees, state them]'),
 ('index-line48.txt', 'and its theorem is free of both only given two remarks'),
 ('section-48.draft.md', 'with 65 required changes (12, 10, 11, 11, 11, 10)'),
 ('section-48.draft.md', 'a search had taken the number from a line of my own sheet'),
 ('section-48.draft.md', '(X8 to X12 and L1 to L3 in J18, J1 to J4 in J20, F1 to F7 in J22)'),
 ('section-48.draft.md', '(0.146): I had given'),
]
for f, o in OLD:
    print(load(f).count(o), f, '|', o[:90])
