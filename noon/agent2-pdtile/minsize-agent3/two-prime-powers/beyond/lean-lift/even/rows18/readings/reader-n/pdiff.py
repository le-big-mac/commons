# Reader's second look: the words that changed inside the long lines of the picture's diff.
import difflib, sys
L = open(sys.argv[1], encoding="utf-8").read().split("\n")
minus = [l[1:] for l in L if l.startswith("-") and not l.startswith("---")]
plus = [l[1:] for l in L if l.startswith("+") and not l.startswith("+++")]
print("lines removed", len(minus), "; added", len(plus))
for a, b in zip(minus, plus):
    sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag != "equal":
            print(f"  [{tag}] …{a[max(0, i1 - 160):i1]}⟦{a[i1:i2]}⟧ → ⟦{b[j1:j2]}⟧{b[j2:j2 + 160]}…\n")
