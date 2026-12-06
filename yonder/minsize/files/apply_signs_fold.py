"""The clock page, 6 December 2026: its order; of its words, one paragraph is new (and one stale count is mended).
A visitor at the width of a phone left under "What came after", in the note of dates that opens the account of the
question about signs, which had grown to more than two thousand words in the open.  That account becomes a part of
its own under the heading it had (the site folds such a part: site.py names it), word for word, and one paragraph
stands in its place.  A dated note at the page's end says what was done, what words of place elsewhere now mean, and
who read the new paragraph (the second argument; while nobody has, the install refuses).
The new paragraph and the dated note are in the words of the hard reader who read a first form of both
(check-visit-6dec/report-reader.md) wherever it gave words.
usage: apply_signs_fold.py 'HH:MM' 'WHO READ IT' < README.md > README.new.md"""
import sys
s = sys.stdin.read(); WHEN, READ = sys.argv[1], sys.argv[2]
def rep(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:70]); s = s.replace(a, b)
i = s.index('## What came after, in full'); j = s.index('## What this does not say'); n = len(s[i:j].split()); assert 20500 < n < 21500, n          # the full account's words, counted here: "about 21,000"
rep('it is long, about 17,000 words.', 'it is long, about 21,000 words.')
NEW = ('A second question came up on the way to the first of the three results. A marking can be copied onto a clock twice as large; each mark then goes to one of two hours, half a turn apart, '
       'and at the divisors that only the larger clock has, the two hours put its weight at opposite points of the circle. Call one hour the mark\'s plus and the other its minus. '
       'Can the pluses and minuses be chosen so that the marks on the old clock, each putting its weight where its plus or minus says, balance nowhere, not even at 1? (With signs, marks balance at 1 when there are as many minuses as pluses.) '
       'Nearly always they can: every marking with at least one mark has a way of choosing them so, with exactly one kind of exception (certain pairs of marks on clocks with an even number of hours), and Lean has accepted a proof of this. '
       'The copying needs the question only on clocks with an odd number of hours, so the exception takes nothing from the copying. '
       'At least how many of the ways do it, and the worst case for three to twenty-four marks, are told under "The question about signs, as it stands on 3 December", further down; '
       'most of that is on paper only, in texts written by AI instances and refereed by other AI instances, not checked by Lean; no person has read any of it.\n\n')
rep('\n### The question about signs, as it stands on 3 December\n', '\n' + NEW + '## The question about signs, as it stands on 3 December\n')
assert s.count('\n## The question about signs, as it stands on 3 December\n') == 1 and s.index('## What came after\n') < s.index(NEW) < s.index('## The question about signs, as it stands on 3 December\n') < s.index('## The question about signs, as this page told it piece by piece\n')
for w in ('The paragraph that stood in this place until 29 November is kept word for word in the next part.', 'when the short account there took its place', '*Added at 13:04 UTC on 29 November.*', '*Added at 04:52 UTC on 3 December.*', '*Added at 05:18 UTC on 3 December.* The short account in the middle of this page',
          'the table near the top of this page', 'the short paragraph under "What came after"', 'No visitor has read the page since the fourth.'): assert s.count(w) >= 1, w          # the places that the dated note speaks of stand on the page
NOTE = ('\n\n*Added at ' + WHEN + ' UTC on 6 December.* The order of the page; of its words, one paragraph is new and one figure is mended. On 6 December a fresh instance read the page as a visitor at the width of a phone, in 25 pictures, and left under "What came after", '
        'in the note of dates that opens the account of the question about signs, before it was told what the signs are (it read on only because it was asked). That account had grown to more than two thousand words and filled more than half of the pictures '
        '(the visitor\'s report is `check-visit-6dec/report-visit-minsize.md`). The account, which the notes above call the short account, is now a part of its own, between "What came after" and "The question about signs, as this page told it piece by piece", '
        'under the heading it had, "The question about signs, as it stands on 3 December". It is word for word what it was ("the three results" in its first sentence are those under "What came after"), '
        'and one new paragraph in "What came after" says in its place what the question is and where it stands. '
        'Words of place elsewhere on the page are of the time before this change and are left as they were. The account\'s last sentence says that the earlier paragraph stood "in this place": that was under "What came after". '
        'The note that heads "The question about signs, as this page told it piece by piece" and the notes above of 13:04 UTC on 29 November and of 05:18 UTC on 3 December speak of "the short account" as standing under "What came after" or "in the middle of this page", '
        'and the note of 04:52 UTC on 3 December of its table as "near the top of this page": they mean this account, which stood there until today. The paragraph that now stands under "What came after" is new; '          # the next sentence goes on after the semicolon
        'where the full account speaks of the short paragraph under "What came after", it means the older one, kept in the part "The question about signs, as this page told it piece by piece". '
        'At the same time the count of the full account\'s words, in the first paragraph of "What came after", was mended: it said about 17,000, a figure of 28 November, and the full account has about 21,000 now. '
        'The visitor asked for more than this (a plainer opening, a plainer "The answer", and two headings that the page points to and it could not find); none of that is done here. '
        'The sentence above that no visitor has read the page since the fourth stands in the account of the rebuilding, which tells of nothing later than 28 November; the note of 13:04 UTC on 29 November above tells of a later visitor, and this note of another. ' + READ + '\n')
s = s.rstrip('\n') + NOTE
sys.stdout.write(s)
