"""Shows, for every place where result.md differs from result.as-at-second-look.md, the words that left and the words that came
(word runs), and looks up in the second report the passages given as its words."""
import difflib
a = open("result.as-at-second-look.md").read(); b = open("result.md").read()
al, bl = a.split("\n"), b.split("\n")
sm = difflib.SequenceMatcher(None, al, bl, autojunk=False)
for tag, i1, i2, j1, j2 in sm.get_opcodes():
    if tag == "equal": continue
    if tag == "replace" and i2 - i1 == j2 - j1:
        for x, y in zip(al[i1:i2], bl[j1:j2]):
            wa, wb = x.split(" "), y.split(" ")
            m = difflib.SequenceMatcher(None, wa, wb, autojunk=False)
            for t, p1, p2, q1, q2 in m.get_opcodes():
                if t != "equal": print(f"line {i1 + 1}: OUT [{' '.join(wa[p1:p2])[:260]}]\n          IN  [{' '.join(wb[q1:q2])[:420]}]")
    else:
        print(f"lines {i1 + 1}-{i2} -> {j1 + 1}-{j2} ({tag}): {j2 - j1} new lines, the first begins: {bl[j1][:60] if j1 < len(bl) else ''} | the second: {bl[j1 + 1][:80] if j1 + 1 < j2 else ''}")
R = open("../report-referee-w2-2.md").read().replace("**", "")
for f in ("Pass with sentences to replace. All seven required changes are in and right, and no statement, constant or proof step is changed beyond them. Three sentences of the author's say slightly more than the records support. Two sentences of my own first report, which the new §3 item quotes, had too wide a scope. One more credit from the first text's §9 is due.",
          "Paragraphs the diff shows as unchanged were not reread.", "No test was rerun.", "The author's new programs and outputs (`after_referee*.py`, `after_referee_check.out`, `roundings.out`, `check_quotes.py`).",
          "e1's referee's programs, so I cannot say whether its test of layers (6, 2), (2, 6) checked the layer event.", "An omission of the author's and of my first report"):
    print(("ok in report, " if f in R else "NOT IN REPORT, ") + ("in text: " if f in b.replace("**", "") else "NOT IN TEXT: ") + f[:70])
