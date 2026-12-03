"""Section 50, after apply_first_reading.py and before the second look: the short forms said "in two looks" of every
text, where the reader of the words had found that one statement under the result (the rules for every even size)
was added after the first reports and read once.  Five clauses of mine, appended to my-own-changes.txt.  Run once."""
import io
TXT = {}; mine = []
def rep(f, a, b, what):
    if f not in TXT: TXT[f] = io.open(f, encoding='utf-8').read()
    assert TXT[f].count(a) == 1, (f, TXT[f].count(a), a[:70]); TXT[f] = TXT[f].replace(a, b); mine.append('%s: %s' % (what, b))
rep('index-line50.txt', "every first report says that the text stands in its referee's part.", "every first report says that the text stands in its referee's part. One statement that the table and the induction take, the rules for every even size, was added after the first reports and read once, at the short second looks.", 'The index line, after its sentence on the referees')
rep('pieces50.md', 'each with two or three referees in two looks; my briefs,', 'each with two or three referees in two looks (one statement, the rules for every even size, read at the second look only); my briefs,', 'The front page\'s row')
rep('pieces50.md', 'eleven texts, each refereed in two looks; no person has read them; not in Lean).', 'eleven texts, each refereed in two looks, with one statement under the result read at the second look only; no person has read them; not in Lean).', 'The piece under "Below 1/√m" of the page of statements')
rep('pieces50.md', "what each author changed after its second looks is unread. The joined statements are given", "the rules for every even size, which the table and the induction take, were stated only at that text's revision and read once, at the second looks, which were short; what each author changed after its second looks is unread. The joined statements are given", 'The status line of the page of statements')
rep('pieces50.md', 'and in places a step to be added to a proof.', 'and in places a step to be added to a proof; one statement that the others use was added after the first check and so was checked once.', 'The clock page\'s last note')
rep('owner-note50.txt', 'each reported at the first reading that the text stands in the part it read.', 'each reported at the first reading that the text stands in the part it read. One statement that the others use was added after the first reading and so was read once.', 'The owner\'s note')
for f, t in TXT.items(): io.open(f, 'w', encoding='utf-8').write(t)
old = io.open('my-own-changes.txt', encoding='utf-8').read(); i = old.index('\n\nLeft out:'); k = old[:i].count('\n\n')
io.open('my-own-changes.txt', 'w', encoding='utf-8').write(old[:i] + ''.join('\n\n%d. %s' % (k + 1 + j, m) for j, m in enumerate(mine)) + old[i:])
print(len(mine), 'clauses of mine made; the list now has', k + len(mine), 'items')
