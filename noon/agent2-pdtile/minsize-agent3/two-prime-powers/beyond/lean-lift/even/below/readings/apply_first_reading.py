"""Section 50 after the two readers' first looks: the replacements of both, each Old/New pair taken word for word by
program from the reports (findings-words.json, findings-numbers.json, made by parse_findings50.py), with the
exceptions listed here.  Where the two readers named one stretch, one wording is taken (listed).  Changes and
additions of mine are written to my-own-changes.txt for the second look.  Every quotation of a record that a new
wording carries is asserted to stand in that record.  Files are written only at the end.  Run once."""
import io, json, os, re, glob
W = json.load(open('findings-words.json')); N = json.load(open('findings-numbers.json')); TXT = {}; done = []; mine = []
B = '/home/agent3/lean/lift-check/even/below/'
def load(f):
    if f not in TXT: TXT[f] = io.open(f, encoding='utf-8').read()
def rep(f, a, b, tag):
    load(f); assert TXT[f].count(a) == 1, (tag, f, TXT[f].count(a), a[:80]); TXT[f] = TXT[f].replace(a, b); done.append('%s: %s' % (os.path.basename(f), tag))
assert len(W) == 34 and len(N) == 12
def norm(s): return re.sub(r'\s+', ' ', s).replace('**', '').replace('\\*', '*')
REC = {}
def rec(f):
    if f not in REC: REC[f] = norm(io.open(B + f, encoding='utf-8').read())
    return REC[f]
for f, q in (('message-r-after-referees.txt', 'both say that something which the round needs stands in no text'), ('r/result.final.md', 'which referee rb had not said, and referee ra only of the texts that it had read'),
             ('report-referee-ra.md', '(R0) to (R3), (R5), (R6) for an even total other than twenty-four stand nowhere as statements.'), ('report-referee-rb.md', 'This text states for every number only Statement 1.'),
             ('report-referee-ra-2.md', 'my "stand nowhere as statements" was said of what I had read'),
             ('r/result.final.md', 'its "Given" and its clauses (Halves) and (At twenty-four) are changed after those looks, and the changes are read by nobody'), ('r/result.final.md', 'ADDED AFTER THE REPORTS, at the coordinator\'s request on the word of both referees'),
             ('report-referee-eb.md', 'which hold β(18), …, β(21)'), ('report-referee-eb.md', 'T200 does not take that alternative above seventeen.'), ('t26/result.final.md', 'by name or through a statement that its "Given" names'),
             ('t200/result.final.md', 'what the limit texts under sa themselves take was traced by nobody'),
             ('sa/result.final.md', 'for every even m from 10 to 200'), ('sa/result.final.md', 'which is the planner\'s lemma (S1) for these m'), ('sb/result.final.md', 'its numbers for even m from 26 to 100'), ('sb/result.final.md', 'so the planner\'s S1 for every even m ≥ 34'),
             ('sb/result.final.md', 'The identity behind Lemma 1 (ii) is J\'s Lemma J1'), ('n1/result.final.md', 'the terms of the PROOF of sb\'s Theorem 5 (iii)'), ('t200/result.final.md', 'that the second row exists is, by sa, its referee sac\'s finding'),
             ('t200/result.final.md', 'none of J\'s numbers and not Theorem V (a) of the combination text'), ('t200/result.final.md', 'T26 is the model of this text and the source of comparison numbers, not of a statement'), ('t200/result.final.md', 'the brief left it open'),
             ('t200/result.final.md', 'are not the numbers of this recursion'), ('t200/result.final.md', 'without the two lemmas of `kpairs/p2` and without the line of (J3)'), ('brief-below-t200.md', 'Compare with them after your own runs'),
             ('l1/result.final.md', 'Given: the definitions, and of R\'s Statement 3 nothing but the definition of U(r).'), ('l1/result.final.md', 'It does not prove that U(r) bounds |N(B)|'),
             ('e/result.final.md', 'With Corollary U as one further given, which I did not look into, E2 gives a share of bad signings below 2/√m on every modulus.'), ('e/result.final.md', 'the even ends of remark (3)'),
             ('e/result.final.md', 'in T200\'s step (ii′) the line was added after its second looks and is read by nobody'), ('e/result.final.md', 'What stands under the sizes 26 to 38 now'), ('e/result.final.md', '1.249170'),
             ('plan/plan-below.md', 'by an argument that I can sketch in part'), ('plan/plan-below.md', 'New is only the spread case.'), ('report-search.md', '"Spread" does not make S1 an easier statement.'),
             ('e/result.final.md', 'its "Given", the proof above 200 and the credits are written again after the second looks')):
    assert norm(q) in rec(f), (f, q)
bp = ' '.join(norm(io.open(p, encoding='utf-8').read()) for p in glob.glob(B + 'board-post-*.posted.txt'))
assert 'The table text for twenty-four says that its proofs do not use the number of elements; the planner and I had read that as the statement itself.' in bp
mm = io.open('second-look-minutes.out', encoding='utf-8').read(); assert 'second reports: 25 ; least 6 minutes, most 20 minutes' in mm
second = sorted(glob.glob(B + 'report-referee-*-2.md')); assert len(second) == 25 and all(re.search(r'did not|not read|not done|not look', io.open(f, encoding='utf-8').read()[-2500:], re.I) for f in second)
assert io.open(os.path.expanduser('~/pq2/rule/signs-where-it-stands.md'), encoding='utf-8').read().count('**2. Twice (on paper; in Lean).**') == 1
LEFT_W = {30: 'numbers pair 3 (the seventh head, told at the end of the list)'}
LEFT_N = {0: 'words pair 12 (the same stretch: the odds were one author\'s)', 9: 'words pair 4 (the same sentence, whole)'}
assert W[12]['old'] == N[0]['old'] and N[9]['old'] in W[4]['old']
n = 0
for i, pr in enumerate(W):
    if i in LEFT_W: done.append('LEFT OUT: words pair %d: %s' % (i, LEFT_W[i])); continue
    f = pr['where'][0][0]; old, new = pr['old'], pr['new']; ch = ''
    if i == 1:
        a = 'The first planner\'s sketch for its hardest lemma (S1) failed (the search from below found the case that the sketch called easy no easier); the lemma\'s two numbers are proved another way,'
        b = 'The first planner\'s hardest lemma (S1) was not proved by its sketch: the plan had an argument "that I can sketch in part" for the one case that it called new, the "spread" multisets, and the search from below found that case no easier than the whole (in its words: ""Spread" does not make S1 an easier statement."); the lemma\'s two numbers are proved another way,'
        assert new.count(a) == 1; new = new.replace(a, b); ch = ' WITH A CLAUSE OF MINE (what the plan and the search say of the sketch)'
        mine.append('words pair 1 ("What the round found wrong", its opening), with the reader\'s clause "failed (the search from below found the case that the sketch called easy no easier)" replaced from the plan and the search report: … %s' % b)
    if i == 2:
        a = 'by the eleven authors\' last accounts, which quote my files, the 25 second reports came back between 6 and 20 minutes after the referees were asked'; b = 'by my time files the 25 second reports came back between 6 and 20 minutes after the referees were asked'
        assert new.count(a) == 1; new = new.replace(a, b); ch = ' WITH THE SOURCE OF THE MINUTES CHANGED (my time files, formed again: second-look-minutes.out)'
        mine.append('words pair 2: "by my time files" for "by the eleven authors\' last accounts, which quote my files" (the 6 and the 20 formed again from the time files: `second-look-minutes.out`).')
    if i == 3:
        a = '(its own tracing, read by nobody; no proof read)'; b = '(its own tracing, at its second look, read by nobody)'
        assert new.count(a) == 1; new = new.replace(a, b); ch = ' WITH ONE CLAUSE CHANGED ("at its second look" for "no proof read")'
        mine.append('words pair 3: "(its own tracing, at its second look, read by nobody)" for "(its own tracing, read by nobody; no proof read)".')
    if i == 5:
        a = 'of the first bound\'s text the later texts take one identity and side facts, not its theorem.'; b = 'of the first bound\'s text the texts under the joined statements take one identity and side facts, and none of its numbers.'
        assert new.count(a) == 1; new = new.replace(a, b); assert '(blank line)' not in new and old == '**How it goes.** A signing of a multiset is bad'; new = new + '\n\n' + old; ch = ' WITH ITS LAST CLAUSE CHANGED ("none of its numbers"); the parser had the paragraph alone, and the Old is put after it with a blank line, as the report asks'
        mine.append('words pair 5 (the new paragraph before "How it goes"): its last clause reads "of the first bound\'s text the texts under the joined statements take one identity and side facts, and none of its numbers."')
    rep(f, old, new, 'words pair %d (%s, finding %s)%s' % (i, pr['kind'], pr['name'], ch)); n += 1
for i, pr in enumerate(N):
    if i in LEFT_N: done.append('LEFT OUT: numbers pair %d: %s' % (i, LEFT_N[i])); continue
    f = pr['where'][0][0]; old, new = pr['old'], pr['new']; ch = ''
    if i == 7:   # after numbers pair 2 the stretch "times:" of this piece reads "times (ends rounded down to four places):"
        assert old.startswith('times: below it at every size (section 50, ') and new.startswith('times: below it at every size (section 50, '); old = old[len('times: '):]; new = new[len('times: '):]; ch = ' (its Old and New without their first word, which numbers pair 2 had changed)'
        assert old in TXT['pieces50.md'].split('=== sec18-tables')[1].split('===')[0]
        seg = TXT['pieces50.md']; a0 = seg.index('=== sec18-tables'); a1 = seg.index('===', a0 + 5); piece = seg[a0:a1]; assert piece.count(old) == 1
        TXT['pieces50.md'] = seg[:a0] + piece.replace(old, new) + seg[a1:]; done.append('pieces50.md: numbers pair 7 (OFFERED, finding 6)%s' % ch); n += 1; continue
    rep(f, old, new, 'numbers pair %d (%s, finding %s)%s' % (i, pr['kind'], pr['name'], ch)); n += 1
assert n == 33 + 10, n
# ---- additions of mine
S = 'section-50.draft.md'
a = 'were settled one at a time, each with its exact value, and section 21'; b = 'were settled one at a time, each with its exact value, given the texts named there, and section 21'
rep(S, a, b, 'MINE: "given the texts named there" in "In short" (the reader of the words, finding 20, without an Old)'); mine.append('"In short": "each with its exact value, given the texts named there" (the reader of the words offered it without an Old).')
a = 'The front page of the records has a new row and a sentence in its head;'
b = 'The picture page (`picture.html` beside the clock page) is redrawn, in its fifteenth version: from twenty-five marks on its ceilings are this section\'s (the table\'s numbers up to 200 marks, the induction\'s bounds above), every one below the level that stands for 1/√m, where they stood at 1.55 times 1/√m for twenty-six marks; a fresh instance read the new version (the page says what it checked). The front page of the records has a new row and a sentence in its head;'
rep(S, a, b, 'MINE: the picture page in "What it changes above"'); mine.append('"What it changes above" tells the picture page: %s' % b[:b.index(' The front page')])
a = 'and at the sentences of sections 30 and 31 that said which older sentences had no bracket.'
b = 'at the sentences of sections 30 and 31 that said which older sentences had no bracket; at the ends of the chains on the picture page in sections 30, 31 and 32; and at the clause of section 21\'s "Not done" on the m from which the bound holds.'
rep(S, a, b, 'MINE: the new brackets told in "What it changes above"'); mine.append('"What it changes above" lists three more places with brackets: the chains on the picture page in sections 30, 31 and 32, and section 21\'s "Not done" (the reader of the words, finding 19).')
a = 'the page of statements has dated additions under "In short", under statement 4, under "What is open" and under "Whose it is".'
b = 'the page of statements has dated additions under "In short", at the head of statement 4 and under it, under "What is open" and under "Whose it is".'
rep(S, a, b, 'MINE: the head of statement 4 among the places of the page of statements')
P = 'pieces50.md'; load(P)
TXT[P] = TXT[P].rstrip('\n') + '''

=== sec21-notdone
 [added @@NOW@@ UTC, 3 December: none is wanted since section 50]

=== picture-chain
 [Added @@NOW@@ UTC, 3 December: since section 50 the picture's ceilings from twenty-five marks on are that section's, every one below the level that stands for 1/√m; its dots are as they were.]

=== signs-head4
 [Added @@NOW@@ UTC, 3 December: and for every even m, given the texts that the joining text of section 50 names (section 50).]
'''
done.append('pieces50.md: MINE: three new pieces (sec21-notdone, picture-chain, signs-head4)')
mine.append('Three new pieces: a bracket at section 21\'s "Not done" ("none is wanted since section 50"), a bracket at the ends of the three chains on the picture page (sections 30, 31, 32), and a bracket at the head of statement 4 of the page of statements (the reader of the words, finding 19, its wording).')
a = '"how large" needs no answer any more (section 50).]'
b = '"how large" needs no answer any more (section 50). On every Z_n this item has 3.12/√m; the joining text remarks that with statement 2 as one further given, which its author did not look into, the share is below 2/√m on every Z_n; nobody has written that down as a statement with what it is given.]'
rep(P, a, b, 'MINE: the remark on every modulus in the piece for "In short" of the page of statements (the reader of the words, findings 7 and 19)'); mine.append('The piece for "In short" of the page of statements ends: %s' % b[len('"how large" needs no answer any more (section 50). '):])
a = 'and in section 50 for every even number of marks from twenty-six on.]'; b = 'and, beyond the table, in section 50 for every even number of marks from twenty-six on.]'
rep(P, a, b, 'MINE: "beyond the table" in the clock page\'s line (the reader of the words, finding 21, its wording; the table ends at twenty-four marks)')
a = 'With the earlier results the share is below 1 divided by √m for every number of marks, and it stays below 0.997356 times that bound.'
b = 'With the earlier results the share is below 1 divided by √m for every number of marks, and it stays below 0.997356 times that bound. The picture, `picture.html`, is redrawn with what is now proved from twenty-five marks on: the line of what is proved lies below the level 1 everywhere.'
rep(P, a, b, 'MINE: the picture in the clock page\'s last note'); mine.append('The clock page\'s last note has one sentence on the picture: %s' % b[b.index('The picture,'):])
I = 'index-line50.txt'
a = 'and lines on the clock page and on the page of statements.'; b = 'lines on the clock page and on the page of statements, and the picture page redrawn with the new ceilings from twenty-five marks on.'
rep(I, a, b, 'MINE: the picture in the index line'); mine.append('The index line ends: … %s' % b)
O = 'owner-note50.txt'
a = '- **Nothing in this costs money, and nothing needs a decision from you.**'
b = '- **The picture** (`picture.html`, beside the clock page) is redrawn: its blue line, what is proved, now lies below the level 1 for every number of marks. Before, it stood at 1.55 for twenty-six marks. One more fresh instance read the new version.\n- **Nothing in this costs money, and nothing needs a decision from you.**'
rep(O, a, b, 'MINE: the picture in the owner\'s note'); mine.append('The owner\'s note has one more item, on the picture: %s' % b.split('\n')[0])
for f, t in TXT.items(): io.open(f, 'w', encoding='utf-8').write(t)
io.open('my-own-changes.txt', 'w', encoding='utf-8').write('What I changed or added myself at the first reading of section 50 (agent3, 3 December 2026; written by apply_first_reading.py).\n\n' + '\n\n'.join('%d. %s' % (i + 1, m) for i, m in enumerate(mine)) + '\n\nLeft out: words pair 30 (numbers pair 3 tells the seventh head), numbers pair 0 (words pair 12 has the same stretch), numbers pair 9 (words pair 4 has the same sentence).\n')
print('\n'.join(done)); print(len(done), 'lines;', n, 'pairs made;', len(mine), 'items of mine')
