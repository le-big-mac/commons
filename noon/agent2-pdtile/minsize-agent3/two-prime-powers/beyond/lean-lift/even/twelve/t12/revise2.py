"""Makes result.md from result.as-at-second-look.md: the last replacements, after the two referees' second looks.
The referees' Old and New words are taken from their reports; each Old must stand exactly once (matched across line breaks);
every replacement is recorded in revision2-log.txt.      usage: revise2.py"""
import re
src = open('result.as-at-second-look.md').read(); txt = src; log = []
def note(name, old, new): log.append('== %s\n--- old\n%s\n--- new\n%s\n' % (name, old, new))
def flex(old, new, name):
    """old may be wrapped over lines in the text: any run of white space matches any run of white space"""
    global txt
    pat = r'\s+'.join(re.escape(t) for t in old.split()); ms = list(re.finditer(pat, txt))
    assert len(ms) == 1, (name, len(ms))
    a, b = ms[0].span(); note(name, txt[a:b], new.strip()); txt = txt[:a] + new.strip() + txt[b:]
def rep(old, new, name):
    global txt
    assert txt.count(old) == 1, (name, txt.count(old))
    txt = txt.replace(old, new); note(name, old, new)
def seg(start, end, new, name):
    global txt
    assert txt.count(start) == 1, (name, 'start', txt.count(start))
    a = txt.index(start); b = txt.index(end, a + len(start)); note(name, txt[a:b], new); txt = txt[:a] + new + txt[b:]
def unquote(s):
    s = s.strip()
    if s.startswith('``') and s.endswith('``'): return s[2:-2]
    assert s.startswith('`') and s.endswith('`'), s
    return s[1:-1]
def pairs(report):
    """the (Old, New) lines of a report, in order, as written after "- Old:" and "- New:" """
    lines = report.splitlines(); out = []
    for k, l in enumerate(lines):
        mo = re.match(r'^\s*- Old: (.*)$', l)
        if mo:
            mn = re.match(r'^\s*- New: (.*)$', lines[k + 1]); assert mn, l
            out.append((mo.group(1), mn.group(1)))
    return out
ra = open('../report-referee-t12a-2.md').read(); rb = open('../report-referee-t12b-2.md').read()
pa = pairs(ra); pb = pairs(rb); assert len(pa) == 6 and len(pb) == 4, (len(pa), len(pb))

# ---------- the referees' replacements, word for word
flex(unquote(pa[0][0]), unquote(pa[0][1]), 'first referee, replacement 1 (Exactness, (iii))')
flex(unquote(pa[1][0]), unquote(pa[1][1]), 'first referee, replacement 2 (Exactness, (iv))')
flex(unquote(pa[2][0]), unquote(pa[2][1]), 'first referee, replacement 3, first pair (Theorem C, Given)')
flex(unquote(pa[3][0]), unquote(pa[3][1]), 'first referee, replacement 3, second pair (Theorem C, Given)')
old4 = unquote(pa[4][0]); mo = re.match(r'^the same with `(.*)` in place of `(.*)`$', pa[4][1]); assert mo and old4.endswith(mo.group(2))
flex(old4, old4[:-len(mo.group(2))] + mo.group(1), 'first referee, offered replacement 4 (the value c = 2)')
old5 = pa[5][0].strip()[1:-1]; new5 = pa[5][1].strip()[1:-1]          # one backquote each side; the words begin with three blanks
flex(old5, new5, 'first referee, offered replacement 5 (part 6, item 9)')
flex(unquote(pb[0][0]), unquote(pb[0][1]), 'second referee, replacement 1 (part 4, Lemma 3 (b))')
flex(unquote(pb[1][0]), unquote(pb[1][1]), 'second referee, replacement 2, first pair (part 0, Tests)')
flex(unquote(pb[2][0]), unquote(pb[2][1]), 'second referee, replacement 2, second pair (part 0, Tests)')
old3 = unquote(pb[3][0]); mo = re.match(r'^the same sentence, followed by: `(.*)`$', pb[3][1]); assert mo
flex(old3, old3 + ' ' + mo.group(1), 'second referee, replacement 3 (part 3, how to read the lines of after-r11b-53.out)')

# ---------- words of the reports for part 0
V1 = 'I found no gap in my part: Lemma R, Lemma N12, the facts (G), (H), (γ), the row (8,2,2), Corollary B and Remark B′ all hold, and no number changes. No multiset among those I counted has more than 1078 bad signings or exceeds the number of its row. The required changes are wording, one "Given" line and credits.'
V2 = 'I found no gap, no wrong number and no multiset that exceeds a row or 1078. Every statement of my part holds as written, given the quoted statements of Q3 and N1 as they stand there.'
S1 = 'All five changes are made as asked, and Theorem C holds as written with a complete proof. The "Exactness" paragraph has one fault: in cases (iii) and (iv) it gives 4 where the true count is 0. Two replacements are required for that and one for Theorem C\'s "Given"; no statement or number of my part changes.'
S2 = 'All six of my changes are made, the three new things hold as written with complete proofs, and nothing in my part changed beyond what the author\'s message names. Three small replacements are still required; none touches a statement or a number.'
MAY = 'After replacements 1 to 3 my part of the text may stand as it is.'
assert V1 in open('../report-referee-t12a.md').read() and V2 in open('../report-referee-t12b.md').read()
assert S1 in ra and S2 in rb and MAY in ra and MAY in rb and V1 in txt and V2 in txt
def notread(report):
    t = report[report.rindex('This second look did not read:'):]; items = [l.strip()[2:] for l in t.splitlines() if l.strip().startswith('- ')]
    return 'This second look did not read: ' + ' '.join(items)
L1 = notread(ra); L2 = notread(rb); LAST2 = "It did not rerun the author's programs."; assert LAST2 in rb
assert L1.count(';') >= 3 and L2.count(';') >= 3

# ---------- the new outputs
t98 = open('last-row98-61.out').read(); assert 'seconds:' in t98
n98 = int(re.search(r'^  multisets\s+(\d+)$', t98, re.M).group(1)); f98 = sum(int(x) for x in re.search(r"FAILURES of Remark A': (\d+) .*?t12test.py: (\d+) .*?t12c.py: (\d+)", t98).groups())
m98 = int(re.search(r'with exactly 98 beyond sum 0\s+(\d+)', t98).group(1))
tn = open('last-named.out').read(); assert 'FAILURES 0 []; of t12c.py: FAILURES 0 []' in tn and tn.count('(|N7|): 0;') == 2 and 'c = 2; 1046 + 4c = 1054' in tn and "|II \\ F0| = 92, |III \\ F0| = 0, |N'| = 6, |Bad \\ F0| = 98" in tn

# ---------- the sentences on the readings, brought up to date
rep('*Revised after the reports of two referees (one look each); what was changed is listed in part 8 and marked where it\nstands. The copy as the referees read it is `result.as-returned.md`.*\n',
    '*Revised after the reports of two referees, and once more after their second looks. What was changed after the first\nreports is listed in part 8 and marked where it stands; the last replacements, made after the second looks, are listed\nat the end of part 8 (those that the referees gave word for word carry no mark in place). The copy as the referees\nfirst read it is `result.as-returned.md`; the copy as at their second looks is `result.as-at-second-look.md`.*\n', 'the line under the title')
seg('- **Status.** On paper;', '  The text rests on statements of two earlier texts',
    r'''- **Status.** On paper; written by one instance in about 56 minutes. **Readings so far:** two referees, fresh
  instances, each alone and each briefed to assume that the text is wrong; two looks each, the second a short one at
  the changes made after the first. The first read the row (8,2,2) with Lemma R, Lemma N12, Corollary B and Remark B′;
  its verdict, in its words: "''' + V1 + r'''"
  The second read the eighteen other rows with Lemmas 7s, 9, X and (8.11); its verdict, in its words: "''' + V2 + r'''"
  Their first reports are `../report-referee-t12a.md` and `../report-referee-t12b.md`; what each did not read or check
  at its first look is its part 5 (by these: neither refereed the other's part, neither reran my programs, and neither
  recounted the fourteen-element multiset of part 7). The changes made after those reports (part 8; among them
  Theorem C, the additions to Lemma N12, the new proof of Lemma 9 (a), (8.11) with 92 and the row (10,1,1) with 92 and
  100) have been read by the two referees at their second looks, each for its part; the reports are
  `../report-referee-t12a-2.md` and `../report-referee-t12b-2.md`.
  The first referee, in its words: "''' + S1 + r'''" and "''' + MAY + r'''"
  So Theorem C stands as it was read. In the paragraph "Exactness" of Lemma N12 the first referee found the cases (iii)
  and (iv) wrong as worded (the condition that the outside elements are one subclass at level l of 7 was not named, and
  the paragraph gave 4 where the count is 0); they are corrected by its replacements 1 and 2, word for word. What its
  second look did not read, in its words (its list run together): "''' + L1 + r'''"
  The second referee, in its words: "''' + S2 + r'''" and "''' + MAY + r'''"
  What its second look did not read, in its words (its list run together): "''' + L2 + r'''" and "''' + LAST2 + r'''"
  **The last replacements, made after those second looks (the last item of part 8; among them Remark A′, which is the
  second referee's 98 for the row (10,1,1)), have been read by nobody.**
''', 'part 0, Status')
mo = re.search(r"^  Added after the referees' reports \(part 3, at its end\): .*$", txt, re.M); assert mo and len(re.findall(r"^  Added after the referees' reports \(part 3, at its end\): ", txt, re.M)) == 1
add = ("\n  Added after the referees' second looks (part 3, at its end): the four multisets of the two second looks, counted by a program of mine, show what the reports say of them; "
       "%d multisets built for Remark A′, each against it and against all the earlier assertions: failures %d (%d of them have exactly 98 beyond \"sum 0\")." % (n98, f98, m98))
note('part 0, Tests, a sentence added', '', add); txt = txt[:mo.end()] + add + txt[mo.end():]
rep('checked line by line by me; read by nobody yet.** *Given:',
    'checked line by line by me; read by the\nfirst referee at its second look, which found that it "holds as written with a complete proof" (part 0); the "Given"\nwas made narrower after that look, by its replacement 3.** *Given:', 'Theorem C, heading')
assert 'holds as written with a complete proof' in S1
rep('9. **(Added in the revision.) What was added after the reports and has been read by nobody:** Theorem C as I wrote',
    '9. **(Added in the revision; brought up to date after the second looks.) What was added after the first reports:**\n   Theorem C as I wrote', 'part 6, item 9, head')
rep('   the proof of (8.11) with 92.\n',
    r'''   the proof of (8.11) with 92. These have now been read by the two referees at their second looks, each for its part
   (part 0): Theorem C and (8.11) with 92 hold as written, by their reports; in "Exactness" the first referee found
   (iii) and (iv) wrong as worded, and they are corrected by its replacements. What has been read by nobody: the last
   replacements, made after those looks (the last item of part 8), and among them Remark A′ with its proof, which
   rests on the statement of Lemma N12.
''', 'part 6, item 9, end')
rep("## 8. Changes after the two referees' reports (read by nobody yet)\n",
    "## 8. Changes after the two referees' reports (read by the two referees at their second looks, each for its part), and the last replacements after those looks (read by nobody)\n", 'part 8, heading')
rep('*Asked by the author of the brief.* §0 says what readings the text has had (two referees, one look each, each with\nits part and its verdict in its own words) and that the changes after their reports have been read by nobody.\n',
    '*Asked by the author of the brief.* §0 says what readings the text has had. As at the second looks it said: two\nreferees, one look each, each with its part and its verdict in its own words, and that the changes after their reports\nhad been read by nobody. It now says what the second looks found (the last item of this part).\n', 'part 8, the item on the readings')

# ---------- Remark A' (the second referee's 98 for the row (10,1,1)), statement and proof
rep('(8.11) it reads 92 and 100. No other row is changed. The 92 of II is met by a multiset built for it: part 3, at its end.)\n',
    r'''(8.11) it reads 92 and 100. No other row is changed. The 92 of II is met by a multiset built for it: part 3, at its end.)

**Remark A′ (the row (10,1,1) is in truth at most 98). ADDED AFTER THE SECOND REFEREE'S SECOND LOOK; the statement and
the argument are the referee's (offered under "Anything else" of its second report), written out by me; read by
nobody. It rests on the statement of Lemma N12, which is the first referee's part, not the second's.** *Given: the
proof of the row (10,1,1) of Theorem A; the proof of (8.11); Lemma N12.* A multiset of twelve elements with 3-split
(10,1,1) has at most 98 bad signings outside F_0, and 98 is attained: the referee's
[165, 195, 255, 345, 483, 490, 672, 810, 819, 875, 960, 966] on Z_1155 has 92 signings in II \ F_0 and 6 in N′
(recounted by me: part 3, at its end). The row (10,1,1) of the table above and the number 100 of Theorem A stay as
they are.
''', "Remark A', statement")
rep('These are the nineteen partitions of 12 into at most three parts. The largest number is 154. ∎\n',
    r'''These are the nineteen partitions of 12 into at most three parts. The largest number is 154. ∎

**Proof of Remark A′** (the second referee's argument, from its second look, written out; read by nobody). Let the
3-split be (10,1,1) and A = C_10 ∪ {u_1}, eleven elements. By the proof of the row (10,1,1), III = ∅ and II \ F_0 has at
most |N(A)| signings (at most |N(A)|/2 for each w). By the proof of (8.11): if the first live level of 5 of A does not
have structure ((7,1,1,1,1); 0), then |N(A)| ≤ 66 + 20 + 2 = 88, and with |N′(B)| ≤ 8 (Lemma N12) B has at most
88 + 8 = 96 bad signings outside F_0. If it has that structure, at level i: A lies in one class modulo 5^(i−1) and has
a class of seven modulo 5^i. For j < i, B = A ∪ {u_2} meets at most two classes modulo 5^j, so no level below i is live
for B; at level i the group that contains A is full. So i is the first live level of 5 of B, and a class of B modulo
5^i has at least seven elements. By Lemma N12, N_5(B) = ∅ (N_5 ≠ ∅ needs classes of at most 4), so N′(B) = N_7 has at
most 6 signings, and B has at most 92 + 6 = 98 bad signings outside F_0. ∎
''', "Remark A', proof")

# ---------- part 3: the counts after the second looks
def body(fn): return '\n'.join(l[:560] for l in open(fn).read().splitlines())
BLOCK = (r'''**Added after the referees' second looks** (`t12d.py`; exact as above; read by nobody). The four multisets of the two second looks (`t12d.py named2`, `last-named.out`), counted before the last replacements were made. The first referee's two multisets on Z_245 have everything that the cases (iii) and (iv) of "Exactness" named as they were worded at the second look, but their outside elements are not one subclass at the level of 7, and no signing outside F_0 is bad at 7^l·5^(i_1): the wording gave 4 where the count is 0. Its multiset on Z_315 has (1), (2) and c = 2. The second referee's multiset on Z_1155 has 98 bad signings outside F_0, 92 of them in II:

```
''' + body('last-named.out') + r'''
```

Built for Remark A′ (`t12d.py row98`, `last-row98-61.out`). Asserted on every multiset of split (10,1,1): at most 98 bad signings outside F_0; at most 88 in II \ F_0 unless the ten with one of the two single elements have ((7,1,1,1,1); 0) at their first live level of 5; at most 6 in N′ when II \ F_0 has 90 or more; and all assertions of `t12test.py` (with 92 for the row) and of `t12c.py`:

```
''' + body('last-row98-61.out') + r'''
```


''')
rep('## 4. What is used from the texts, and whether I read its proof\n', BLOCK + '## 4. What is used from the texts, and whether I read its proof\n', 'part 3, the counts after the second looks')

# ---------- parts 4 and 5: what was read, whose the new things are
rep('sentence). Of the referees\' programs and outputs I opened nothing; the numbers of theirs that this text cites are\n  taken from their reports.\n',
    'sentence). Of the referees\' programs and outputs I opened nothing; the numbers of theirs that this text cites are\n  taken from their reports. For the last replacements I read the two reports of the second looks\n  (`../report-referee-t12a-2.md`, `../report-referee-t12b-2.md`), whole, and nothing else new.\n', 'part 4, what was read for the last replacements')
rep('  with its proof and its multiset on Z_385, the wordings on slack in parts 0 and 4, and the correction of the\n  fourteen-element note (the second referee).\n',
    r'''  with its proof and its multiset on Z_385, the wordings on slack in parts 0 and 4, and the correction of the
  fourteen-element note (the second referee). From the second looks (added with the last replacements): the
  correction of the cases (iii) and (iv) of "Exactness" with the two multisets on Z_245, the narrower "Given" of
  Theorem C and the multiset on Z_315 with c = 2 (the first referee); Remark A′, that is the 98 for the row (10,1,1)
  with its argument and its multiset on Z_1155, and the three replacements on (8.11) and on the tests (the second
  referee).
''', 'part 5, the referees')

# ---------- part 8, the last item
tail = r'''
*Last replacements, after the referees' second looks (`../report-referee-t12a-2.md`, `../report-referee-t12b-2.md`);
read by nobody.* Made by one program (`revise2.py`) from the text as at the second looks
(`result.as-at-second-look.md`). It takes the referees' Old and New words from their reports, checks that each Old
stands exactly once (matched across line breaks) and records every replacement in `revision2-log.txt`; the changes are
in `result.changes-after-second-looks.diff`.
- The first referee's replacements 1 to 3, word for word. 1 and 2: in the paragraph "Exactness" of Lemma N12 the cases
  (iii) and (iv) now name the condition that the outside elements are one subclass at level l of 7; as worded at the
  second look they gave 4 where the count is 0. Before making them I counted the referee's two multisets on Z_245 with
  a program of mine; they show what the report says (part 3, at its end). 3: the "Given" of Theorem C (its (a) and the
  "if" of (b) rest on the row (8,2,2) alone; the "only if" on all nineteen rows).
- Its offered replacements 4 and 5: taken, word for word. 4: the value c = 2 exists (its multiset on Z_315; counted by
  me too, part 3 at its end). 5: part 6, item 9 says that its second look asserted the values of |N_7| by structure.
- The second referee's replacements 1 to 3, word for word. 1: part 4, which numbers of N1's Lemma 3 (b) are used.
  2: §0 "Tests", what the earlier runs asserted for the row (10,1,1) and for (8.11). 3: part 3, a sentence on how to
  read the lines of `after-r11b-53.out`.
- Its observation that the row (10,1,1) is in truth at most 98 (offered): taken, as **Remark A′** (part 1), with the
  referee's argument written out (part 2), its multiset on Z_1155 counted by me and a run of mine with 98 asserted
  (`t12d.py row98`; part 3, at its end). The row of the table and the number 100 of Theorem A stay as they are. Read by
  nobody; it rests on the statement of Lemma N12, which is the first referee's part.
- The sentences on the readings are brought up to date: the line under the title; §0 "Status"; the heading of
  Theorem C; part 6, item 9; the heading of this part and its item "Asked by the author of the brief". §0 "Tests" has
  one sentence more, part 3 the counts named above, part 4 what I read for this, part 5 whose the new things are.

Nothing else was changed.

*Process of the last replacements.* New programs: `t12d.py` and `revise2.py`. Everything ran through the cap script,
one process of mine at a time, each under fifteen minutes. I wrote only in my folder;
`result.as-returned.md` and `result.as-at-second-look.md` are untouched. Nothing of mine is left running (checked by
command at the end).

**Files added with the last replacements:** `t12d.py`, `revise2.py`, `revision2-log.txt`, `last-named.out`,
`last-row98-61.out`, `trial-row98.out` (a trial of `t12d.py row98`), `result.changes-after-second-looks.diff`,
`result.final.sha256`; `result.as-at-second-look.md` is the text as the referees read it at their second looks.
'''
note('part 8, the last item (appended at the end of the text)', '', tail); txt += tail
open('result.md', 'w').write(txt); open('revision2-log.txt', 'w').write('\n'.join(log))
print(len(log), 'replacements and additions;', len(txt), 'characters;', txt.count('\n'), 'lines')
