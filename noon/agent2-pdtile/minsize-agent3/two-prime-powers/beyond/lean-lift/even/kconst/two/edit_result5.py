"""Four sentences brought up to date after the replacements of the referee's second look, and the last sentence of
section 12 extended to say so.  Every old string must occur exactly once; otherwise nothing is written.
usage: edit_result5.py   (run once; the text before it is result.as-after-second-look-replacements.md)"""
p = 'result.md'
s0 = open(p, encoding='utf-8').read()
assert 'edit_result5.py' not in s0, "already applied"
pairs = [
    # 1. section 8(e), end of its first paragraph
    ("This reduction is new in this section; no referee has seen it.",
     "This reduction was new after the referee's first report; the referee read it at its second look (proved, by its second report)."),
    # 2. section 12, item 1
    ("**New in §8e and seen by no referee:**",
     "**New in §8e after the first report, and read by the referee at its second look (the reduction proved and the number right, by its second report):**"),
    # 3. section 12, first paragraph
    ("No theorem, lemma or proof step for K_same is changed.",
     "No theorem, lemma or proof step for K_same is changed, except the wording of the hypothesis of Theorem E (item 4 below), as the referee's second report says."),
    # 4. section 8(e): the "at most"
    ("this number is at most 1382/8192 = 0.1687, the share",
     "this number is at most 1382/8192 = 0.1687 (with equality, by the referee's second report), the share"),
    # the last sentence of section 12, extended
    ("(the Z_405 decoration is not the referee's; the program's outputs are unchanged).",
     "(the Z_405 decoration is not the referee's; the program's outputs are unchanged); and after these replacements four sentences were brought up to date, in my wording (by `edit_result5.py`), which the referee has not read: in §8(e) the last sentence of the first paragraph (the reduction was new after the first report and was read at the second look) and the words \"with equality\" beside 1382/8192; in this section the note in item 1 on what was new, and the exception for the wording of Theorem E's hypothesis in the sentence on what is not changed."),
]
for old, new in pairs:
    assert s0.count(old) == 1, (s0.count(old), old[:70])
s = s0
for old, new in pairs:
    assert s.count(old) == 1, (s.count(old), old[:70])
    s = s.replace(old, new)
assert s.rstrip("\n").endswith("in the sentence on what is not changed.")
open(p, 'w', encoding='utf-8').write(s)
print("replacements made:", len(pairs), " words:", len(s.split()))
