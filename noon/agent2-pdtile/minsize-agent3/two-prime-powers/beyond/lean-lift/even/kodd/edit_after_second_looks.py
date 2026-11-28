"""Applies the replacements of the referees' second looks to result.md (the text kept as result.as-at-second-look.md)
and appends the list of them to section 14, from the same strings.  Run once."""
import hashlib, sys
now = sys.argv[1]
p = 'result.md'
s = open(p, encoding='utf-8').read()
ref = open('result.as-at-second-look.md', encoding='utf-8').read()
assert s == ref, "result.md is not the text as at the second look"
log = []   # (place, who, old as the referee quotes it, new as the referee gives it)
def first(old_in_text, new_in_text, n_expected):
    """replace the FIRST occurrence (the one in the body; a later copy inside section 14 stays)"""
    global s
    assert s.count(old_in_text) == n_expected, (old_in_text[:60], s.count(old_in_text))
    i = s.index(old_in_text)
    s = s[:i] + new_in_text + s[i + len(old_in_text):]

# ---- referee B, replacement 1: section 9, "The largest K_other found"
B1_old = "Both referees have since counted the 22 elements of Proposition B's family on Z_1155 by listing all 2^22 signings, each with a program of its own:"
B1_new = "Both referees have since counted the 22 elements of Proposition B's family on Z_1155 by listing signings, each with a program of its own (referee A all 2^22, by its report; referee B the 2^21 signings with the first sign +, the other half following from the symmetry ε ↦ −ε, which maps V_ε to −V_ε and keeps both parities; all of referee B's counts are made so, where its first report says \"every signing\"):"
first("Both referees have since counted the 22 elements of Proposition B's family on Z_1155 by listing\nall 2^22 signings, each with a program of its own:",
      "Both referees have since counted the 22 elements of Proposition B's family on Z_1155 by listing\nsignings, each with a program of its own (referee A all 2^22, by its report; referee B the 2^21 signings with the\nfirst sign +, the other half following from the symmetry ε ↦ −ε, which maps V_ε to −V_ε and keeps both parities; all\nof referee B's counts are made so, where its first report says \"every signing\"):", 2)
log.append(("§9, \"The largest K_other found\"", "referee B, second look, replacement 1", B1_old, B1_new))

# ---- referee B, replacement 2: section 8, the paragraph after the table
B2_old = "and the second has since been counted by listing all 2^22 signings by both referees (§9); the others"
B2_new = "and the second has since been counted by listing signings by both referees (§9: all 2^22 by referee A, half of them and a symmetry by referee B); the others"
first("and the\nsecond has since been counted by listing all 2^22 signings by both referees (§9); the others\n",
      "and the\nsecond has since been counted by listing signings by both referees (§9: all 2^22 by referee A, half of them and a\nsymmetry by referee B); the others\n", 2)
log.append(("§8, the paragraph after the table", "referee B, second look, replacement 2", B2_old, B2_new))

# ---- referee B, replacement 3: section 9, after the table by shape
B3_old = "The referees' numbers are copied from their reports, where the decorations are named."
B3_new = "The referees' numbers are copied from their reports, where the decorations are named or, for referee B's values in (M2), (E0) and (EE), pointed to in its files `referee-B/products.out` and `referee-B/extra.out`."
first("The referees' numbers are copied from their reports, where the decorations are named. Of them I recomputed with my\n",
      "The referees' numbers are copied from their reports, where the decorations are named or, for referee B's values in\n(M2), (E0) and (EE), pointed to in its files `referee-B/products.out` and `referee-B/extra.out`. Of them I recomputed with my\n", 2)
log.append(("§9, after the table by shape", "referee B, second look, replacement 3", B3_old, B3_new))

# ---- referee A's replacement, and the sentence for referee B beside it
A_old = "They are made and listed in §14, and **the referees have not yet read the changes** (written at 14:39 UTC on 28 November 2026)."
A_new = "They are made and listed in §14. Referee A read the changes at a second look (the text kept as `result.as-at-second-look.md`) and, by its second report, passed the text as it then stood: its five required changes are made (the first in referee B's wording), nothing else of its part was changed, and §13 gives its two remarks correctly and nothing leans on them. This sentence it has not read as made."
A_tail = "Referee A read the changes at a second look (the text kept as `result.as-at-second-look.md`) and, by its second report, passed the text as it then stood: its five required changes are made (the first in referee B's wording), nothing else of its part was changed, and §13 gives its two remarks correctly and nothing leans on them. This sentence it has not read as made."
assert A_new == "They are made and listed in §14. " + A_tail
B_sentence = "Referee B read the changes at a second look and, by its second report, passed the text with three replacements, all to sentences about its own counting; they are made word for word, and it has not read them as made. Asked whether Theorem 1 is proved by the text given the statements that it quotes, it answered yes, and said what its yes rests on: its own line-by-line check of seven shapes, of the sums, and at its second look of Lemma T, Lemma X and Proposition S; for Lemma Y and Corollary Y, which it did not check, referee A's report."
def wrap(t, width=118):
    out = []; line = ""
    for w in t.split(" "):
        if line and len(line) + 1 + len(w) > width: out.append(line); line = w
        else: line = (line + " " + w) if line else w
    out.append(line); return "\n".join(out)
# Status (first occurrence; the copy inside the quote of change 13 in section 14 stays)
first("They are made and listed in §14, and **the referees have not yet read the changes** (written at\n14:39 UTC on 28 November 2026). What each did not read or check is in section 5 of its report.\n",
      wrap(A_new + " " + B_sentence + " What each did not read or check is in section 5 of its report.") + "\n", 2)
log.append(("Head, \"Status\"", "referee A, second look (its replacement, word for word)", A_old, A_new))
log.append(("Head, \"Status\", beside it", "the sentence for referee B, as given to me word for word by the author of the brief", "(nothing)", B_sentence))
# head of section 14: add the same after the dated sentence
old14 = "**The referees have not read these changes** (written at 14:39 UTC on 28 November\n2026). The new facts"
assert s.count(old14) == 1
s = s.replace(old14, "**The referees have not read these changes** (written at 14:39 UTC on 28 November\n2026). " + wrap(A_tail + " " + B_sentence) + "\nThe new facts")
log.append(("§14, its head, after \"**The referees have not read these changes** (written at 14:39 UTC on 28 November 2026).\"",
            "referee A, second look (\"add the same after\"), and the sentence for referee B beside it", "(nothing; the dated sentence stays)", A_tail + " " + B_sentence))

tail = f'''
**Changes after the referees' second looks** (made at {now} UTC on 28 November 2026). Both referees read the text as
changed above (`result.as-at-second-look.md`); their second reports are `report-referee-A-2.md` ("passed") and
`report-referee-B-2.md` ("passed with three replacements"). The following was changed, word for word as they give
it, and nothing else. The copies of the earlier wording inside this section (in the "New" of changes 9, 10 and 13
above) are left as they were: they are the record of 14:39.
'''
for n, (place, who, old, new) in enumerate(log, 1):
    tail += f"\n**S{n}. {place}.** From {who}.\nOld:\n```\n{old}\n```\nNew:\n```\n{new}\n```\n"
s = s.rstrip('\n') + '\n' + tail
open(p, 'w', encoding='utf-8').write(s)
print(len(log), "entries;", s.count('\n'), "lines")
