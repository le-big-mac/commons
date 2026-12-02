"""after the third look (referee n24a's third report, changes 1 to 6): wording only; each replacement asserted to match exactly once"""
W6 = "read as written by referee n24a at its third look: holds as written, line by line; referee n24a supplied six of its steps at its second look, so this is a reading by one of the two who derived it"
def rep(name, pairs):
    s = open(name).read()
    for old, new in pairs:
        assert s.count(old) == 1, (name, old[:80], s.count(old)); s = s.replace(old, new)
    open(name, 'w').write(s)
rep('part4.md', [
 # change 1 (word for word; the last sentence deleted)
 (" (A24′ enters Proposition P24 (iii), which changes no number). The last case of referee n24b's Step 3 is unread by me.", " (A24′ enters Proposition P24 (iii), in its case (8,6,2^5): 27616 and 26984 rest on it too)."),
 # change 3
 ("The largest |A(B)| for (10,4,2^5) and (12,2^6) at 7 (2016 is proved;", "The largest |A(B)| for (10,4,2^5) and (12,2^6) at 7 (2008 and 1912 are proved: Proposition P24 (iii), (S0);"),
 # change 6, part 6 item 0
 ("nobody has read it as I wrote it;", W6 + ";"),
])
rep('part1b.md', [
 # change 2
 ("### Statements added after the reports (read by nobody as written here)", "### Statements added after the reports (read at the second looks: each head says by whom)"),
 # change 6, the head of Proposition P24
 ("as I write it here, nobody has read it.**", "as I write it here it has been " + W6 + ".**"),
])
rep('part2c.md', [
 # change 2
 ("### Proofs of the statements added after the reports (read by nobody as written here)", "### Proofs of the statements added after the reports (read at the second looks: each head says by whom)"),
 # change 5, first
 ("which have slice 0: by (1) seven or eleven elements.", "which have slice 0: by (1) seven or eleven elements (U has at most nine elements, as G′ has at least five)."),
 # change 5, second
 ("have slice 0 at y of order m on each of their classes U modulo 7^b;", "have slice 0 at y of order m on each of their classes U modulo 7^b, so that the signing on U is bad at m (Lemma G (iii));"),
 ("and a class modulo 7^l is a union of classes modulo 7^b.", "and a class modulo 7^l is a union of classes modulo 7^b (filling 2)."),
 # change 6, the head of the proof
 ("as written here, read by nobody.)", "as written here, " + W6 + ".)"),
])
rep('part8.md', [
 # change 2
 ("## 8. Changes after the two referees' reports (read by nobody as made)", "## 8. Changes after the two referees' reports (read by both referees at their second looks; the second list below at the third look)"),
 # change 4
 ("for (14,4,2,2,2) and (16,2,2,2,2) the numbers are 27808 and 27240, bounds.", "for (14,4,2,2,2) and (16,2,2,2,2) the numbers are 27808 and 27240, bounds (the state after the first reports; since the second looks 27616 and 26984: the second list)."),
 # change 5, third
 ("**Sentences altered outside these changes:** the accounts of the readings (part 0, the heads of the six added statements, part 6 item 0);", "**Sentences altered outside these changes:** the accounts of the readings (part 0, the heads of the six added statements, part 6 item 0); Lemma N24's \"Given\", the sentence under the table of (b), and the sentence that introduces the table in the proof of (b);"),
 # change 6, the heading of the second list
 ("### After the second looks (read by nobody as made)", "### After the second looks (Proposition P24 (iii): " + W6 + ")"),
])
rep('part0.md', [
 ("*Revised after the reports of two referees, and again after their second looks.", "*Revised after the reports of two referees, again after their second looks, and in wording after a third look of one of them."),
 ("the differences are in `result.changes-after-referees.diff` and `result.changes-after-second-looks.diff`.*", "the copy at the third look `result.as-at-third-look.md`; the differences are in `result.changes-after-referees.diff`, `result.changes-after-second-looks.diff` and `result.changes-after-third-look.diff`.*"),
 ("**What I changed after the second looks (part 8, its second list) has been read by nobody**: above all Proposition P24 (iii) as it stands now, which is referee n24b's Step 3 written out by me from its second report with referee n24a's fillings, and on which 27616 and 26984 rest.",
  "*Third look:* referee n24a read Proposition P24 (iii) with its proof as I wrote it after the second looks (referee n24b's Step 3, written out by me from its second report with referee n24a's fillings; 27616 and 26984 rest on it): \"Proposition P24 (iii) holds as written, line by line; 27616 and 26984 stand.\" (`../report-referee-n24a-3.md`). **What I changed after the third look (part 8, its third list: wording only, no number and nothing in the mathematics) has been read by nobody.**"),
 ("**27616 and 26984 by Proposition P24 (iii), taken in after the second looks and read by nobody as I wrote it**", "**27616 and 26984 by Proposition P24 (iii), taken in after the second looks and " + W6 + "**"),
 ("@@OLDTIMES2@@ Revised after the second looks on the same day between @@R2START@@ UTC (my first file of this revision) and @@END@@ UTC (by command, when the text was put together).", "@@OLDTIMES3@@ Revised in wording after the third look on the same day between @@R3START@@ UTC (my first file of this revision) and @@END@@ UTC (by command, when the text was put together)."),
])
open('part8.md', 'a').write("""
### After the third look (read by nobody as made)

Referee n24a's third report (`../report-referee-n24a-3.md`, changes 1 to 6), read whole before any change. Wording only: no number and nothing in the mathematics changed. The text as read at that look is `result.as-at-third-look.md`; the differences are in `result.changes-after-third-look.diff`.

1. *Part 6 item 0, its last two sentences:* **made word for word** (the clause on Proposition A24′ replaced; the sentence on Step 3 deleted).
2. *Three headings that claimed less reading than there was:* **made word for word** (the heading of the added statements, that of their proofs, the heading of this part).
3. *Part 7, the largest |A(B)| for (10,4,2^5) and (12,2^6) at 7:* **made word for word** ("2008 and 1912 are proved: Proposition P24 (iii), (S0)").
4. *Part 8, first list, referee n24b's item 2:* **made word for word** (the added parenthesis).
5. *Three small things:* **made**: "(U has at most nine elements, as G′ has at least five)" in the proof of Proposition T24 (a), word for word; (S4) marked "(filling 2)" and Lemma G (iii) named for the slices 0; the three places added to the second list's sentence on what was altered.
6. *Who has read Proposition P24 (iii):* **made with the report's words** in part 0, in the head of Proposition P24, in part 6 item 0 and in the heading of the second list of this part; the same words stand at the head of the proof of (iii), which said "read by nobody" too.

**Sentences altered outside these six:** in part 0, the head note (a third look named), the sentence on what has been read by nobody (now on these changes, with the third look's verdict before it) and the line of times; this list.
""")
s = open('assemble24.py').read()
old = "    if key == 'OLDTIMES2':"
new = "    if key == 'OLDTIMES3':\n        l = [x for x in open('result.as-at-third-look.md').read().split('\\n') if x.startswith('Written, searched and tested')]; assert len(l) == 1; return l[0]\n    if key == 'R3START': return time.strftime('%H:%M', time.gmtime(os.stat('fix_t1.py').st_mtime))\n    if key == 'OLDTIMES2':"
assert s.count(old) == 1; open('assemble24.py', 'w').write(s.replace(old, new))
print('ok')
