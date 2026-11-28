# second look: every mention of the renumbered items in the text as it stands, before section 10, with context
import re
B = open('/home/agent3/lean/lift-check/even/kodd3/t/result.md').read().split('\n')
pat = re.compile(r'Theorem 7|Theorem 9|Proposition 9|Proposition 10|Proposition 11|Propositions \d+(?:,| and) \d+(?: and \d+)?|Lemma 8|\((?:8|9|10|11)\)|items \(\d+\) to \(\d+\)')
for ln in range(1, 526):
    s = B[ln - 1]
    for m in pat.finditer(s):
        a = max(0, m.start() - 75); b = min(len(s), m.end() + 55)
        print(f"{ln}: …{s[a:m.start()]}⟦{m.group(0)}⟧{s[m.end():b]}…")
