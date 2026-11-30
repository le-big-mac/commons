# Reader's check: the bold main sentence of each of the four theorems stands word for word in the text as returned,
# as at the second looks, and in the final text.
import sys
E = "/home/agent3/lean/lift-check/even/"
cases = [
 ("round19/t18", "**Every multiset of eighteen elements on an odd modulus whose 3-split is (6,6,6) has at most 7184 + 1248 + 552 = 8984 bad signings outside F_0, that is at most 57604 bad signings**"),
 ("round19/t18", "For every multiset B of eighteen elements on an odd modulus the number of bad signings outside F_0(B) is at most the number of the column \"row\", by the 3-split (37 rows"),
 ("rows18/r14a", "**Every multiset B of eighteen elements on an odd modulus whose 3-split is (14,2,2) has at most 8974 bad signings outside F_0(B), that is at most 57594 bad signings of 262144; and 57594 is attained**"),
 ("rows18/r10", "**Every multiset B of eighteen elements on an odd modulus whose 3-split is (10,4,4) has at most 6960 + 1368 + 634 = 8962 bad signings outside F_0, that is at most 57582 bad signings of 262144**"),
 ("rows18/r8", "**Every multiset B of eighteen elements on an odd modulus whose 3-split is (8,6,4) has at most 7056 + 1248 + 662 = 8966 bad signings outside F_0, that is at most 57586 bad signings of 262144.**"),
]
import os
for d, s in cases:
    out = []
    for name in ["result.as-returned.md", "result.as-at-second-look.md", "result.final.md"]:
        p = E + d + "/" + name
        out.append(f"{name}: {open(p, encoding='utf-8').read().count(s) if os.path.exists(p) else 'no file'}")
    print(d, "|", s[:70], "… |", "; ".join(out))
# the table rows: as returned against final (the three open rows and the three daggered rows)
for name in ["result.as-returned.md", "result.final.md"]:
    t = open(E + "round19/t18/" + name, encoding="utf-8").read().split("\n")
    rows = [l for l in t if l.startswith("| (")]
    print(name, "table rows:", len(rows))
a = [l for l in open(E + "round19/t18/result.as-returned.md", encoding="utf-8").read().split("\n") if l.startswith("| (")]
b = [l for l in open(E + "round19/t18/result.final.md", encoding="utf-8").read().split("\n") if l.startswith("| (")]
diff = [(x, y) for x, y in zip(a, b) if x != y]
print("rows that differ between as returned and final:", len(diff))
for x, y in diff:
    print("   ", x, "->", y)
