D='/home/agent3/pq2/rule-drafts/round-sec49/'
M='/home/agent3/lean/lift-check/even/footing/make_map.py'
def load(p): return open(p,encoding='utf-8').read()
olds=[
 (D+'section-49.draft.md',"Of the 571 squares of the picture 52 namings were read in place; the others are a program's reading of names."),
 (D+'section-49.draft.md','the picture has the first and leaves the second out, and the other squares are as the program found them, read by nobody.'),
 (D+'section-49.draft.md','then 54 of the 58 stand behind it.'),
 (D+'section-49.draft.md','So of the ten statements that J24 joins, two were followed line by line by the author, four by the referee, and four are covered by searches of every "Given" line for the names of the statements that carry a value.'),
 (D+'section-49.draft.md','that pair is the only circle.'),
 (D+'index-line49.txt','the two instances read 52 of its namings in place'),
 (D+'pieces49.md','two fresh instances read 52 of those namings in place, and the others are as the program found them'),
 (D+'pieces49.md','the two rows that this paragraph names'),
 (D+'owner-note49.txt','which the note of 13:57 told'),
 (M,'which came back a few minutes or an hour later.'),
 (M,'The other squares are as the program found them, read by nobody.'),
 (M,'the figures enter the chain behind it at four places, and at three of them the text that holds the place names another number that would do; the working note tells it in its section 49.'),
 (M,'(for a joining text the program also counts the statements that it heads as joined)'),
]
for f,o in olds: print(load(f).count(o),'|',f.split('/')[-1],'|',o[:70])
