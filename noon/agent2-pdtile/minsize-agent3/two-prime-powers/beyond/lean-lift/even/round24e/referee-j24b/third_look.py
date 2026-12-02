import re
E = "/home/agent3/lean/lift-check/even/"
note = open("/home/agent3/pq2/rule/beyond-up-sets.md", encoding="utf-8").read()
i = note.index("\n## 41."); j = note.index("\n## 42.")
t = re.sub(r"\s+", " ", note[i:j]); a = t.index("Before this went up")
print("SECTION 41, from its first words:", t[a:a + 1500])
print()
T = re.sub(r"\s+", " ", open(E + "round24e/t24/result.final.md", encoding="utf-8").read())
for p in (r"\*\*M\(r\)\*\*", r"\*\*O\(r\)\*\*", r"\*\*NP\(r\)\*\*", r"\*\*NU\(r\)\*\*", r"\*\*os\(r\)\*\*", r"\*\*Z\(r\)\*\*"):
    for m in list(re.finditer(p, T))[:1]:
        print("T24:", T[m.start():m.start() + 620])
        print()
