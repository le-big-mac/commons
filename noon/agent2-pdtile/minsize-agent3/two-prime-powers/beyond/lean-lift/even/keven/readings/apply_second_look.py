"""Round Y: the reader's second look (report-reader-2.md; 7 required, 6 offered, all taken) applied.  Run once; the texts
as the reader saw them at this look are in as-second-read/."""
import os
def sub(p, a, b):
    s = open(p, encoding='utf-8').read(); assert s.count(a) == 1, (p, s.count(a), a[:70])
    open(p, 'w', encoding='utf-8').write(s.replace(a, b))
K = os.path.expanduser('~/lean/lift-check/even/keven/searches-in-print.md')
# 1
sub(K, "The quantities are this note's own (sections 20 and 21 say what was searched for them, by fresh instances with their own reports).",
    "The quantities are this note's own (for them section 20 has three quick searches of my own and no fresh instance's; section 21 has three more of mine and then a fresh instance's search with its own report, which did not find \"anything that gives the limit of β(m)·√m for arbitrary exponents\").")
# 2
sub('signs-whose.txt', "as a corollary of its slicing lemma, which is the second lead of my morning brief;", "as a corollary of its slicing lemma, which is from the second lead of my morning brief;")
sub('signs-whose.txt', "and the statement behind role E3's lemma for decorations side by side (section 21's second text). Section 27 says",
    "the statement behind role E3's lemma for decorations side by side (section 21's second text); role E2's bound for the other parity (its Lemma 7), in its frame and its binding case (section 23's text, which its author had not read); and the lemmas on short vanishing sums of roots of unity, which both authors take to be known in print (for one of them see \"What is in print\"). Section 27 says")
# 3
sub('signs-open.txt', "can have 1.205561 or more, given section 21's Theorem K.]", "can have 1.205561 or more, given the earlier texts that the bracket under \"The limits\" names.]")
# 4
sub('print27.txt', "two for the digits 1.177499155 and one for the question in words,", "one for the digits 1.177499155, one for the digits 1.17749915 with words of the question, and one for the question in words,")
sub('print27.txt', "and a few further items, listed in that file,", "and the other items, listed in that file,")
# 5, 10
sub('section-27.draft.md', "the proof given, in two lines, applies its Lemma S0", "the proof given, in a parenthesis, applies its Lemma S0")
sub('section-27.draft.md', "and by the referees' comparisons the statements agree exactly.", "and by the referees' comparisons the statements agree exactly (E3's for p = 3).")
# 6
sub('clock-addition.txt', "and the last replacements of wording are unread by the referees.", "and the last replacements are unread by the referees.")
# 7 and the paragraph on the second look
sub('read27.txt', "All of its replacements are made as it gave them, and what it offered is taken; with them came",
    "All of its required replacements are made as it gave them, but for the bracket on the instances at work since 22:03 UTC, which I brought up to date when the third had come back; what it offered is taken, in my wording where it gave none; with them came")
sub('read27.txt', "@@READ27B@@", "At a second look the same instance found its 19 required replacements made as given and nothing else changed (a comparison word by word of the section and the pieces as read and as they stand), and read what had come with them: the bracket on the instances at work against my three board posts, the record of my searches against the earlier search reports, and the new lines for the page of statements, the clock page and the front page against this section and the tables. It required seven small replacements, two of them to wording of its own, and offered six; they are made, and it has not read them as made.")
# 8, 9, 11
sub('signs-print.txt', "by a derivation of mine that the reader of section 27 went through and nobody else; its referee had named the place from memory.",
    "by a derivation of mine that the reader of section 27 went through and found right, given the printed theorem, and that nobody else has checked; its referee had named the place from memory, without looking it up. Role E2's Lemmas 4 to 6 are, by its referee \"from memory, unverified\", in the classical literature on vanishing sums; I have not looked.")
sub('signs-status.txt', "the last replacements of wording in all three texts", "the last replacements in all three texts")
sub('signs-where.txt', "for where the even limit can come from, section 27", "for the bounds for the even limit and where it can come from, section 27")
# 12: the front page (in the builder)
sub('build_Y.py', "a = \"texts refereed by an AI instance of its own, my step by the first text's referee, and not in Lean.\"\n",
    "s = rep(s, 'The row of the table that begins \"In the evening\" and the two after it are of the evening, after the proof;', 'The row of the table that begins \"In the evening:\" (the evening of 27 November) and the two after it are of that evening, after the proof;')\n"
    "a = \"texts refereed by an AI instance of its own, my step by the first text's referee, and not in Lean.\"\n")
# 13: the installer's guard
sub('install_Y.sh', "ls $E/kwall/w1/result.final.md $E/kwall/w2/result.final.md $E/kwall/w3/result.final.md 2>/dev/null | grep .",
    "ls $E/kwall/w1/result.final.md $E/kwall/w2/result.final.md $E/kwall/w3/result.final.md $E/kwall/report-referee-w*.md 2>/dev/null | grep .")
print('applied')
