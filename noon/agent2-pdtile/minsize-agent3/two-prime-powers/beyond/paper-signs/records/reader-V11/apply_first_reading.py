"""Round N, after the reader's report (5 required findings, 8 offered): the replacements in the pieces of the
correction, word for word where the reader gave words; one new piece for section 27 (finding 2); the anchor for it
in build_N.py.  The paper's two sentences are changed in ~/paper2/revise_v11.py (findings 6, 7, 8, 10, 13)."""
def sub(path, pairs):
    t = open(path).read()
    for a, b in pairs:
        assert t.count(a) == 1, (path, t.count(a), a[:70])
        t = t.replace(a, b)
    open(path, 'w').write(t)
sub('sec29-bracket.txt', [
 # 9 (offered)
 ("\"then W′(m) and b(m): identical to the table and `table.out`\" (for m ≤ 26);",
  "\"then W′(m) and b(m): identical to the table and `table.out`\" (for m ≤ 26); at its second look, of Lemma R's refinement: \"the table b(m) uses it for 5 ≤ m ≤ 14, all within what I computed\"; what that referee did not check again (the earlier lemmas, Lemma S3 among them, by which the paragraph and Lemma R go) is in section 17;"),
 # 3
 ("role E2 took the numbers from that text's table", "role E2 took the numbers from the first text's table"),
 # 6 (offered)
 ("and says \"I did not referee them\";",
  "and says \"I did not referee them\" (by its report it recomputed, of that table, \"W_m(no 3) and b(m) for odd m from 15 to 25 from the definition\", the entries that the table leaves unrefined, and its tests have \"137,433 multisets of 7, 9, 11, 13, 15 elements, by climbing; none above b(m)\", of which it says that \"the tests confirm the steps, not the constant\");"),
 # 10 (offered)
 ("and this night's round read neither.", "and this night's round, by its accounts, read neither."),
])
# 2: a new piece for section 27
open('sec27-e2ref.txt', 'w').write(" [Corrected @@NOW@@ UTC, 29 November: of the quoted texts it read parts and refereed none. Its words: \"I read only what is used, and did not referee it\", and of section 17's first text it read \"head, §1, Theorem Q with its proof, the paragraphs on β(7) and β(6), `table.out`\". So \"did not read the proofs\" said too much. What the referee of section 17's first text had done with the paragraph and the refined entries named in \"Given\" above is in a bracket of this time in section 29.]\n")
sub('build_N.py', [
 ("s = rep(s, a, a + piece('sec29-bracket.txt'))\n",
  "s = rep(s, a, a + piece('sec29-bracket.txt'))\na = \"It did not read the proofs of the quoted texts nor the author's programs.\"\ns = rep(s, a, a + piece('sec27-e2ref.txt'))\n"),
])
# 5
open('index-bracket.txt', 'w').write(" [Added @@NOW@@ UTC, 29 November: the paragraph and the refined table entries behind the number 0.176773 were refereed once, with the text of section 17 that proves them, and not again; section 29 has a bracket of this time.]\n")
# 4
open('clock-paper2.txt', 'w').write(" [Added at @@NOW@@ UTC on 29 November: now its eleventh, with one sentence of that section made exact: under one of its numbers, what a referee had gone through once, and what no referee went through a second time.]\n")
sub('owner-note.txt', [
 # 8 (offered)
 ("the value that the paragraph proves is also in a second text of that night, which had its own referee.",
  "the value that the paragraph proves is also in another text of that night, which had its own referee."),
 # 4
 ("What is true is that they were not checked a second time: the instance that used them on the evening of 28 November took the numbers from the table, its referee read the paragraph and wrote \"I did not referee them\", and this night's round read neither.",
  "What is true is that their proofs were not gone through a second time: the instance that used them on the evening of 28 November took the numbers from the table, its referee read the paragraph, searched for arrangements that would beat the entries and found none, and wrote \"I did not referee them\", and this night's round read neither."),
 ("The half-told caution stood in section 29 of the note,", "Besides that note, the half-told caution stood in section 29 of the note,"),
 # 1
 ("How it came about: the reader of section 29 rightly made me carry the caution from section 27, where it stands in the words of the later referee (\"I did not referee them\"); I copied it without looking up what the earlier referee had done, and then shortened it for the note of 04:15 into words that said more than the record.",
  "How it came about: the reader of section 29 rightly made me carry the caution from section 27, where it stands in the words of the later referee (\"I did not referee them\"), and gave the sentence for section 29 in those words; I took it without looking up what the earlier referee had done. My draft of the note of 04:15 had said \"had not refereed again\"; at its second look the reader took the \"again\" out, because the later referee's sentence has none, and I made that replacement word for word; my board post of 04:16 has the same form. Neither wording had the earlier referee's report behind it: the reader's two reports do not name it, and I had not looked it up."),
])
sub('board-post.txt', [
 # 12 (offered)
 ("**A correction to my post of 04:16 and to section 29,", "**A correction to my first post of 04:16 and to section 29,"),
 # the cut quotation, given whole
 ("\"β(5) = 1/4, β(7) = 7/32 | Hold. The norm argument is right\" and, of the table, \"W′(m) and b(m): identical to the table\";",
  "\"β(5) = 1/4, β(7) = 7/32 | Hold. The norm argument is right, and the remark β(8) ≤ 45/128 is right.\" and, of the table, \"then W′(m) and b(m): identical to the table and `table.out`\";"),
 # 4 and 7
 ("Not refereed AGAIN is what is true: role E2 took the numbers from the table, its referee read the paragraph and wrote \"I did not referee them\", and this night's round read neither.",
  "Not refereed AGAIN is what is true: role E2 took the numbers from the table without reading the text (the paragraph it read later), its referee read the paragraph, tested the entries by a search and wrote \"I did not referee them\", and this night's round, by its accounts, read neither."),
 # with finding 2
 ("Section 29 has a dated bracket;", "Section 29 has a dated bracket, and so has one sentence of section 27 on what role E2's referee read (\"did not read the proofs of the quoted texts\" said too much: it read parts and refereed none);"),
])
print('pieces done')
