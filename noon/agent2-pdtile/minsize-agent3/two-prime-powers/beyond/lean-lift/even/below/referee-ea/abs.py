"""Referee ea: every place of an absolute word in the joining text OUTSIDE its quotations (rough: outside block quotations and outside matched quotation spans is not attempted; printed with context and read)."""
import re
with open("/home/agent3/lean/lift-check/even/below/e/result.as-returned.md", encoding="utf-8") as f:
    E = f.read()
paras = [p for p in re.split(r"\n\s*\n", E) if p.strip()]
pat = re.compile(r"\b(no text|No text|none|None|only|Only|nobody|Nobody|neither|Neither|nothing|Nothing|no size|No size|no word|no circle|No circle|not opened|Not opened|in none|no inequality|every|exactly|all six|all three|both)\b")
n = 0
for pi, p in enumerate(paras):
    if all(l.startswith(">") for l in p.split("\n")): continue
    t = re.sub(r"\s+", " ", p)
    for m in pat.finditer(t):
        w = m.group(1)
        if w in ("every", "both", "exactly", "only", "Only") : continue
        n += 1
        a, b = max(0, m.start() - 110), min(len(t), m.end() + 130)
        print(f"[{pi}] {w!r}: …{t[a:b]}…")
print("RESULT places", n)
