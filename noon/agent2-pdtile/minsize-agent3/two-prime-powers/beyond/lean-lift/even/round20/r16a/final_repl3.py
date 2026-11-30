"""R16a, fourth short sitting: the first referee's R1 (third look) in the proof of Corollary R20-T, word for word from
the report file, and the sentences on who has read the corollary brought up to date.  Every Old is asserted to stand
exactly once; every quotation of the report is asserted to stand in the report (its own part, not the message it carries)."""
import hashlib, re
P = 'result.md'
s = open(P, encoding='utf-8').read()
frozen = open('result.after-last-replacements.md', encoding='utf-8').read()
assert s == frozen
assert hashlib.sha256(s.encode('utf-8')).hexdigest() == 'da8ebb16d3d80bc4b3fa19a35b4fbe4d5acef5eedcc6aeae5e9aed51772b8a17'
# the check of the seven numbers has to have passed before the replacement is made
out = open('r1check.out', encoding='utf-8').read().rstrip().splitlines()
assert open('r1check.err').read() == ''
assert out[-1].startswith('all assertions passed') and out[-2] == 'the seven numbers: 2048, 1920, 1800, 1792, 1680, 1680, 1584'
assert sum(1 for l in out if 'so each in N_5(B) \\ F_0(B)' in l) == 21 and sum(1 for l in out if l.startswith('formula: ')) == 7
rep_all = open('/home/agent3/lean/lift-check/even/round20/report-referee-r16a1-3.md', encoding='utf-8').read()
assert rep_all.count('## Report (the referee)') == 1
rep = rep_all.split('## Report (the referee)', 1)[1]
def q(t):
    assert rep.count(t) == 1, ('quotation', rep.count(t), t)
    return t
def qb(t):
    assert rep.replace('**', '').count(t) == 1, ('quotation, bold marks aside', t)
    return t
done = []
def rep1(name, old, new):
    global s
    assert s.count(old) == 1, (name, s.count(old), old[:80])
    assert new not in s
    s = s.replace(old, new); done.append(name)
    assert s.count(new) == 1, (name, 'new', s.count(new))

# --- R1, word for word from the report
mo = re.findall(r'^- Old: ``(.*)``$', rep, re.M); mn = re.findall(r'^- New: ``(.*)``$', rep, re.M)
assert len(mo) == 1 and len(mn) == 1
OLD, NEW = mo[0], mn[0]
assert OLD == r'''and a signing with five equal sums ±2 is outside F_0 and bad at 5^i; so i is'''
assert NEW == r'''and a signing with five equal sums ±2 is outside F_0 and bad at 5^i, with level i live, so it lies in N_5(B) \ F_0(B); there are 2·∏ C(s_t, (s_t + 2)/2) such signings, that is 2048, 1920, 1800, 1792, 1680, 1680, 1584 for the seven lists, each more than 1024, so that T20's (b) applies to B, with its number for s; so i is'''
assert frozen.count(OLD) == 1
rep1('R1', OLD, NEW)

V1 = q('Corollary R20-T holds. I ask for one REQUIRED replacement: one line that the proof needs for two lines of its table (ten and twelve). The main statement does not depend on it.')
V2b = q('**Corollary R20-T may stand as it is after replacement R1.**')
V2 = qb('Corollary R20-T may stand as it is after replacement R1.')
P1 = q('They name the same multisets, in both directions, for each of the seven lists; none falls between.')
P2 = q('Nothing is taken from (a) beyond what (b) takes')
P3 = q('"Attained only under (4,4,4,4,4)" is what follows, and the statement says no more.')
P4 = q('After R1 the corollary is no wider than its proof.')
CNT = q('No line is met; these are random deals in one family, not a search.')
NR1 = q("The proofs of the table text's Lemma C20 and Lemma N20 (statements only, as asked), its Remarks R1 and R2 beyond their heads and statements, and the rest of that text.")
NR2 = q("nothing beyond the corollary with its proof, Theorem R20's statement, Lemma N20h's statement, the wording in part 1, and the three places of my own replacements")
ST = q('The standing of the table text is told rightly')
OWN = q('My two offered parentheses stand as I gave them')
WHY = q(r'''The table text's (b) is conditional on |N_5(B) \ F_0(B)| > 1024. For a B that is (10,4,2,2,2) or (12,2,2,2,2) in this text's wording the proof never shows that; without it only (c) applies and the line would be 34404.''')

# --- the head of Corollary R20-T
rep1('head of the corollary',
     r'''read since, as it stands here, by the third referee only, at its second look ("Corollary R20-T: holds."; not an independent reading); neither the first nor the second referee has read it.**''',
     r'''read since by the third referee at its second look ("Corollary R20-T: holds."; not an independent reading) and then, as new, by the first referee at a third, short look, as it stood before the one replacement that this look asked for ("''' + V1 + r'''" and "''' + V2 + r'''"); that replacement is made, word for word, in the proof (part 2) and has been read by no referee as made; the second referee has still not read the corollary. (Until the third look this said: "read since, as it stands here, by the third referee only, at its second look … neither the first nor the second referee has read it".)**''')

# --- part 0: who has read the corollary
rep1('part 0, the corollary',
     r'''**NOT read as new by another referee:** Corollary R20-T (drawn by the third referee, written out by me) has been read, as it stands in this text, by the third referee only ("**Corollary R20-T: holds.**"; not an independent reading); neither the first nor the second read it. What it takes from the table text was read from that text's side:''',
     r'''**Read as new by another referee only at a third, short look, after the second looks:** Corollary R20-T (drawn by the third referee, written out by me), by the first referee (`round20/report-referee-r16a1-3.md`), as it stood after the last replacements: "''' + V1 + r'''" and "''' + V2b + r'''" Its four points, in its words: of the two wordings, "''' + P1 + r'''"; of Hypothesis H from the table text's (b), (c), "''' + P2 + r'''"; of the table, "''' + P3 + r'''"; of the width, "''' + P4 + r'''" Of its own counts of multisets of the row against the lines of the table: "''' + CNT + r'''" What that look did not read is the last section of its report: "''' + NR1 + r'''", and in this text "''' + NR2 + r'''". Its replacement R1 is made (one line of the proof; part 8, at its end); as made it has been read by no referee and is to be held against the report by the coordinator's program. Before that look the corollary had been read by the third referee only, at its second look ("**Corollary R20-T: holds.**"; not an independent reading). **The second referee has still not read it.** (Until the third look this sentence began "**NOT read as new by another referee:**" and said of the corollary "by the third referee only" and "neither the first nor the second read it".) What it takes from the table text was read from that text's side:''')

rep1('part 0, the last replacements',
     r'''**The last replacements, which I made after the second looks (part 8, its last section), have been read by no referee as made**; they are to be held against the reports by the coordinator's program, and Corollary R20-T is to have one more short look by a referee who has not read it.''',
     r'''**The last replacements, which I made after the second looks (part 8, its last section), have been read by no referee as made**, but for what the first referee's third look took in: Corollary R20-T as it stood after them ("''' + ST + r'''") and the three places of that referee's own replacements ("''' + OWN + r'''"); they are to be held against the reports by the coordinator's program. Corollary R20-T has had its one more short look, by a referee who had not read it: the first referee's third look, above. (Until that look this sentence ended "and Corollary R20-T is to have one more short look by a referee who has not read it.")''')

# --- part 0: the head of the additions
rep1('part 0, head of the additions',
     r'''each but Corollary R20-T also by a referee other than the one who drew it (above; at the second looks this said "read so far by nobody"):**''',
     r'''each but Corollary R20-T also by a referee other than the one who drew it, and Corollary R20-T by such a referee, the first, at a third, short look after them, though still not by the second (above; at the second looks this said "read so far by nobody"; until the third look it had no clause on that look):**''')

# --- part 0: least sure
rep1('part 0, least sure',
     r'''*Least sure now:* the last replacements, which no referee has read as made, and Corollary R20-T, which only the referee who drew it has read (what it is given now stands in a final text); then Fact E20''',
     r'''*Least sure now:* the last replacements, which no referee has read as made (but for what the first referee's third look took in, above), among them now the one line that the first referee's R1 put into the proof of Corollary R20-T; the corollary itself has since been read as new by the first referee at a third, short look ("''' + V2b + r'''"), still not by the second (what it is given stands in a final text); then Fact E20''')
rep1('part 0, least sure, what it said',
     r'''Corollary R20-T's "Given" (a text that is not final)".)''',
     r'''Corollary R20-T's "Given" (a text that is not final)". Until the first referee's third look: "the last replacements, which no referee has read as made, and Corollary R20-T, which only the referee who drew it has read".)''')

# --- the head of the added statements
rep1('head of the added statements',
     r'''and each but Corollary R20-T also, as new, by another referee (part 0 says who, in whose words). At the second looks this said "Nobody has read them as they stand here."**)''',
     r'''and each but Corollary R20-T also, as new, by another referee; Corollary R20-T, as new, by the first referee at a third, short look after them, and still not by the second (part 0 says who, in whose words). At the second looks this said "Nobody has read them as they stand here."; until the third look it had no clause on that look.**)''')

# --- part 6, item 1
rep1('part 6, item 1',
     r'''1. **What was written last and no referee has read as made:** the last replacements after the second looks (part 8, its last section), among them the first referee's two offered parentheses (32 in Remark H20′ (γ); seventeen elements in Remark X), Remark B (5), and what Corollary R20-T now says of the final table text. And **Corollary R20-T**, which only the referee who drew it has read. Before them (as at the second looks this item was''',
     r'''1. **What was written last and no referee has read as made:** the one line that the first referee's R1 put into the proof of Corollary R20-T after its third look (part 8, at its end; its numbers asserted by a program of mine; to be held against the report by the coordinator's program); and the last replacements after the second looks (part 8, its last section), among them the first referee's two offered parentheses (32 in Remark H20′ (γ); seventeen elements in Remark X), which only their giver has seen as made ("''' + OWN + r'''"), and Remark B (5). What Corollary R20-T says of the final table text, and **Corollary R20-T** itself, have since been read as new by the first referee at a third, short look ("''' + ST + r'''"; "''' + V2b + r'''"; part 0); the second referee has still not read the corollary. (Until that look this item listed "what Corollary R20-T now says of the final table text" among what no referee had read as made, and went on: "And **Corollary R20-T**, which only the referee who drew it has read.") Before them (as at the second looks this item was''')

# --- part 8: one line at the end of its last section
assert s.endswith('all assertions passed\n```\n')
LINE = (r'''**One more replacement, after a third, short look of the first referee** (report `round20/report-referee-r16a1-3.md`, which I read whole; made in a fourth, short sitting by `final_repl3.py`, which asserts that each Old stands exactly once; as made it has been read by no referee and is to be held against the report by the coordinator's program). That look read Corollary R20-T as new, as it stood after the last replacements ("''' + V2b + r'''"), and asked for one replacement, required: its **R1, made word for word**, in the proof of Corollary R20-T ("The two wordings"), where after "a signing with five equal sums ±2 is outside F_0 and bad at 5^i" the proof now has ", with level i live, so it lies in N_5(B) \ F_0(B); there are 2·∏ C(s_t, (s_t + 2)/2) such signings, that is 2048, 1920, 1800, 1792, 1680, 1680, 1584 for the seven lists, each more than 1024, so that T20's (b) applies to B, with its number for s". Why, in the report's words: "''' + WHY + r'''" Before I made it a program of mine (`r1check.py`; output `r1check.out`) ASSERTED: the seven numbers by the formula; that T20's final text has, once, the definition "N_q(A) (q ≥ 5 prime) = the signings of A bad at some e > 1 prime to 3 all of whose levels are live for A and whose largest prime is q"; and, for each of the seven lists, for a B that is one full group with these sizes at level 1 of 5 on Z_5, at level 2 on Z_25 and at level 2 on Z_125, over every one of the 1048576 signings: the signings with five equal sums ±2 number 2048, 1920, 1800, 1792, 1680, 1680, 1584; each has sum ±10, so is outside F_0(B); each is bad at 5^i (the whole vector, by T18's library and by the brief's `recount16.reduced`, which agree on every signing); level i of 5 is live for B (its one group is full) and no level below it is; so each lies in N_5(B) \ F_0(B) as that text defines the set. (The signings outside F_0(B) that are bad at 5^i number 2050, 1920, 1800, 1792, 1680, 1680, 1584, the numbers of the parenthesis of T20's Lemma C20 (5): two more under (4,4,4,4,4), with five sums ±4.) No number of a statement changed. *Brought up to date with it, and nothing else:* the head of Corollary R20-T; in part 0 the sentences on who has read the corollary and on the last replacements, the head of the additions and "Least sure now"; the head of the added statements; part 6, item 1; each with what it said before. The title, the first paragraph of part 0 ("two looks each"), the heading of this part and the head of this section are as they were after the second looks and do not tell of the third look.''')
assert LINE not in s and '\n' not in LINE
s = s + '\n' + LINE + '\n'; done.append('part 8, one line')

# after: R1's New stands once, its Old no more; nothing but the named places changed
assert s.count(NEW) == 1 and s.count(OLD) == 0      # the New once, in the proof (the line of part 8 quotes only the words put in)
INS = NEW[len('and a signing with five equal sums ±2 is outside F_0 and bad at 5^i'):-len('; so i is')]
assert NEW == OLD[:-len('; so i is')] + INS + '; so i is' and s.count(INS) == 2 and INS in LINE
a = frozen.split('\n'); b = s.split('\n')
assert b[:len(a) - 1] != a[:len(a) - 1] and len(b) == len(a) + 2
changed = [k + 1 for k in range(len(a) - 1) if a[k] != b[k]]
print('lines of the frozen copy that changed:', changed, '; lines added at the end:', len(b) - len(a))
open(P, 'w', encoding='utf-8').write(s)
print('%d replacements made, each Old standing exactly once: %s' % (len(done), '; '.join(done)))
print('sha256 of result.md now:', hashlib.sha256(s.encode('utf-8')).hexdigest())
