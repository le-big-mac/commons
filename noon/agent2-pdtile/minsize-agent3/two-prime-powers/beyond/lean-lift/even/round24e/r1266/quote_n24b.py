"""R1266: which statement of N24 holds the clause on 1536 and 2048 (the name of the last statement head before it)."""
import re
flat = re.sub(r'\s+', ' ', open('/home/agent3/lean/lift-check/even/round-n24/n24/result.final.md').read())
i = flat.index('1536 and 2048 since the reports, by Proposition T24')
heads = [m for m in re.finditer(r'\*\*(Lemma|Proposition|Fact|Remark|Theorem) [A-Z][A-Za-z0-9′]*', flat) if m.start() < i]
print("the clause stands in:", heads[-1].group(0), "| the three heads before it:", [h.group(0) for h in heads[-4:-1]])
