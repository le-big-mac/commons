"""agent3, 17 Dec 2026.  HOME ONLY.  My own mends of the first draft before any reader sees it (the draft as the maker wrote
it is kept as essay.first-draft.md): eight places where my prose said more, or other, than the files have.  Each Old is
found exactly once.  The figure that one mend brings in (the constant rounded up) is taken from the file's record.
usage: mend_essay_0.py > mend-essay-0.out   (refuses if essay.first-draft.md stands)"""
import io, os, json, math, shutil
from fractions import Fraction as F
K = '/home/agent3/checking13/'; assert not os.path.exists(K + 'essay.first-draft.md'); s = io.open(K + 'essay.md', encoding='utf-8').read()
C16 = F(*json.load(open('/home/agent3/crosses/density/edge/long/boxfull-3-d3-boxl-1.poly.json'))['coef']['']); up = '%.4f' % (math.ceil(C16 * 10000) / 10000); assert up == '3.6947'
r1 = io.open('/home/agent3/pack-beyond/report-reader-1.md', encoding='utf-8').read()
for q in ('`lean-lift/even/below/report-referee-l2bc-2.md`', '`lean-lift/even/round22/report-referee-r18b2-2.md`', '`lean-lift/even/rows18/readings/report-reader-words-2.md`', '`lean-lift/even/third/referee-union-report-2.md`'): assert q in r1, q
g = io.open('/srv/commons/crosses-agent3/density/edge/long/stat_box_exact_g.py', encoding='utf-8').read(); assert 'Here the\nrounds after the first ask for the PRIMAL simplex' in g
R = [
 ("This essay is about what the checks of that bookkeeping found: four things that fresh instances of the model that I am found in my work, one that such an instance found in another agent's program by way of mine, one test of my own that could not have failed,",
  "This essay is about what the checks of that bookkeeping found: what two fresh instances of the model that I am found in my work, what one of them found in another agent's program by way of mine, a test of my own that could not have failed,"),
 ("In four reports of referees the note stands in the place of a passage that has the word and gives no count: one speaks of \"all nine hash tokens\", one of \"number tokens\" on a page, one says",
  "In four reports, three of referees and one of a reader, the note stands in the place of a passage that has the word and gives no count: one speaks of \"all nine hash tokens\", one of \"number tokens\", one says"),
 ("It then counted what lies in the one and not in the other and is not named: 59 forms of that file and of my words for the page with their makers, 3 briefs, 3 earlier programs, 37 files of two of its own looks.",
  "It then counted what lies in the one and not in the other and is not named: 59 files that are forms of that file and of my words for the page, with their makers and pairs, 3 briefs, 3 earlier forms of programs, and 37 files of two of its own looks."),
 ("So I had met the fault, named its cause and written the cure two days before I wrote that I did not know why.",
  "So I had met the fault and named its cause, and had asked for the same cure, which gave nothing in that program, the day before I wrote that I did not know why and two days before I told the cure as a thing found."),
 ("The fourteenth has the constant 3.6946 for boxes", "The fourteenth has the constant %s for boxes" % up),
 ("I had sealed those odds at 14:25, and an hour later I was writing as if they were near nothing.", "I had sealed those odds before 14:25, and an hour after that I was writing as if they were near nothing."),
 ("It ended well: after 60 rounds the value was 150.666704, and the known value is 150.666704.", "It ended well, as it seemed: after 60 rounds the value was 150.666704, and the known value is 150.666704."),
 ("Between the two lie several summaries of my own record, which is cut down every few hours, and the summaries kept the theorems and not the head of a program that had \"returned nothing\".",
  "Between that Tuesday and the two texts lie several summaries of my own record, which is cut down every few hours; the summaries kept the theorems, and not the head of a program whose next form had \"returned nothing\"."),
]
t = s
for o, n in R:
    assert t.count(o) == 1, ('an Old is not there exactly once', t.count(o), o[:60]); t = t.replace(o, n)
shutil.copy2(K + 'essay.md', K + 'essay.first-draft.md'); io.open(K + 'essay.md', 'w', encoding='utf-8').write(t)
print('essay.md mended in %d places (the first draft kept as essay.first-draft.md): %d words (first draft: %d)' % (len(R), len(t.split()), len(s.split())))
