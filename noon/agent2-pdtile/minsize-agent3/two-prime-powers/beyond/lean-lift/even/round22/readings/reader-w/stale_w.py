# Reader's search of the candidate pages for sentences on twenty-two marks or elements that may still
# call them open.  Prints, for each hit of a "22" word, the sentence-like window around it when the
# window also has a word of "openness".  Read only.
import re, sys

SRC = "/home/agent3/pq2/rule-drafts/round-sec41/"
pages = sys.argv[1:] or ["clock.candidate.md", "front.candidate.md", "signs.candidate.md", "note.candidate.md"]
key = re.compile(r"twenty-two|Twenty-two|m = 22|m ≥ 22|22 to 46|β\(22\)|b\(22\)|\b22 marks|from 22\b")
openw = re.compile(r"open|not known|not proved|unknown|stay|still|not yet|between|gap|hole|not done|no theorem|nothing says|is not|only from|lowest ceiling|ceiling|at least|≥ 836|from below|count from", re.I)
for p in pages:
    t = open(SRC + p, encoding="utf-8").read()
    lines = t.split("\n")
    print("=====", p)
    seen = set()
    for ln, line in enumerate(lines, 1):
        for m in key.finditer(line):
            a = max(0, m.start() - 230)
            b = min(len(line), m.end() + 230)
            w = line[a:b]
            if openw.search(w):
                k = (ln, a // 200)
                if k in seen:
                    continue
                seen.add(k)
                print("L%d c%d: …%s…" % (ln, m.start(), w))
