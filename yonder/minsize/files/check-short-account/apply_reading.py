"""The rewritten short account, after its reader's report: the sixteen pairs of the report (three required, thirteen offered;
all taken) are made in make_short.py, the program that writes the account and the closing paragraph, each Old and New taken
by program from the parsed report (findings-reader.json); then two changes of my own, said at their places, and the checks
of make_short.py that anchor on changed words.  Run once.  usage: apply_reading.py"""
import io, json
PJ = json.load(open('findings-reader.json')); assert len(PJ) == 16
s = io.open('make_short.py', encoding='utf-8').read(); done = []
esc = lambda x: x.replace('"', '\\"')
def rep(a, b, tag):
    global s
    # every text of make_short.py stands in a double-quoted string: the new words go in with their quotes escaped
    if s.count(a) != 1: a = esc(a)
    b = esc(b)
    assert s.count(a) == 1, (tag, s.count(a), a[:70]); s = s.replace(a, b); done.append(tag)
for k, p in enumerate(PJ): rep(p['old'], p['new'], 'pair %d (finding %s, %s)' % (k, p['finding'], p['kind']))
# ---- mine, after finding 1 (the reader: "I read the old 'there' as 'on such a clock' ... that is yours to decide"): it is
#      the clocks whose number of hours is twice an odd number
rep("failing; whether more than 32,761 can fail there is not settled", "failing; whether more than 32,761 can fail on such clocks is not settled", 'mine, after finding 1: "there" said out')
# ---- mine, after finding 2 and the reader's list of small words that the new account does not have
rep("Left out, and to be found in the kept account: ", "Left out, with a few smaller words, and to be found in the kept account: ", 'mine, after finding 2: the list is not of every word')
# ---- the checks of make_short.py that anchor on words now changed (the reader names the lines)
for a, b in (('("510,510 hours has 32,761", "of 510,510 hours (twice 255,255), has 32,761 in 131,072 failing (found and counted by a fresh instance on 30 November)"),',
              '("of 510,510 hours (twice 255,255), has 32,761 in 131,072 failing", "of 510,510 hours (twice 255,255), has 32,761 in 131,072 failing (found and counted by a fresh instance on 30 November)"),'),
             ('("whether more than 32,761 can fail there is not settled", "whether more than 32,761 can fail there is not settled (by a further statement of the proof together with runs of that instance, which nobody has read, no more can)"),',
              '("whether more than 32,761 can fail on such clocks is not settled (by a further statement of the proof together with runs of the instance that found that marking, which nobody has read, no more can)", "whether more than 32,761 can fail there is not settled (by a further statement of the proof together with runs of that instance, which nobody has read, no more can)"),'),
             ('("9,699,690 hours has 124,227", "of 9,699,690 hours (twice 4,849,845), has 124,227 in 524,288 failing (found and counted by a fresh instance on 30 November, and counted again by a test of mine)"),',
              '("of 9,699,690 hours (twice 4,849,845), has 124,227 in 524,288 failing", "of 9,699,690 hours (twice 4,849,845), has 124,227 in 524,288 failing (found and counted by a fresh instance on 30 November, and counted again by a test of mine)"),'),
             ('("19,399,380 hours, and on no clock", "For twenty-one marks twice the left-hand figure is reached on a clock of 19,399,380 hours, a number divisible by 4"),',
              '("as for nineteen marks, on a clock of 19,399,380 hours, and on no clock", "For twenty-one marks twice the left-hand figure is reached on a clock of 19,399,380 hours, a number divisible by 4"),'),
             ('("From five marks on, the markings that reach twice are from runs of my own, each counted again by a fresh instance", "from five marks on, by markings that I found by runs of my own, each counted again by a fresh instance"),',
              '("From five marks on, the markings that reach twice the left-hand figure are from runs of my own, each counted again by a fresh instance", "from five marks on, by markings that I found by runs of my own, each counted again by a fresh instance"),'),
             ('("from the list that the proof gives of the markings with the left-hand figure", "by a computation of mine from the list that the proof for nineteen marks gives of the markings with the left-hand figure"),',
              '("from the list that the proof for each gives of the markings with the left-hand figure", "by a computation of mine from the list that the proof for nineteen marks gives of the markings with the left-hand figure"),'),
             ('("from the list that the proof gives of the markings with the left-hand figure", "by a computation of mine from the list that the proof for twenty-one marks gives of the markings with the left-hand figure")):',
              '("from the list that the proof for each gives of the markings with the left-hand figure", "by a computation of mine from the list that the proof for twenty-one marks gives of the markings with the left-hand figure")):')):
    assert s.count(a) == 1, (s.count(a), a[:80]); s = s.replace(a, b); done.append('check: ' + a[2:40])
io.open('make_short.py', 'w', encoding='utf-8').write(s)
print('\n'.join(done)); print(len(done), 'changes in make_short.py')
