# Copy C: the blocks "The named multisets", "A second count" and the Z_1155 block of the revised text against the files
import re
U = "/home/agent3/lean/lift-check/even/round24b/u22/"
T = open(U + "result.as-at-second-look.md").read().split("\n")
def block_after(start_prefix):
    i = next(i for i, l in enumerate(T) if l.startswith(start_prefix))
    j = next(j for j in range(i, len(T)) if T[j].startswith("```"))
    k = next(k for k in range(j + 1, len(T)) if T[k].startswith("```"))
    return T[j + 1:k]
strip = lambda l: re.sub(r": A = \[[^\]]*\] on Z_\d+:", ":", l)
named_text = block_after("**The named multisets**")
named_file = [l for l in open(U + "named-100.out").read().split("\n") if "|N'| = " in l and "list at 5:" in l]
print("named block: lines in the text %d; count lines in named-100.out %d" % (len(named_text), len(named_file)))
eq_whole = sum(1 for a, b in zip(named_text, named_file) if a == b)
eq_stripped = sum(1 for a, b in zip(named_text, named_file) if a != b and strip(a) == strip(b) and ": A = [" not in a)
other = [(a, b) for a, b in zip(named_text, named_file) if a != b and not (strip(a) == strip(b) and ": A = [" not in a)]
print("  equal whole: %d; equal after the multiset is cut out of the file's line (the text prints none there): %d; different: %d" % (eq_whole, eq_stripped, len(other)))
for a, b in other: print("  TEXT: " + a[:200]); print("  FILE: " + b[:200])
rec_text = block_after("**A second count**")
rec_file = [l for l in open(U + "recount.out").read().split("\n") if l.strip()]
tail = rec_file[-len(rec_text):]
print("second count: lines in the text %d; equal to the last lines of recount.out: %d (after stripping trailing spaces: %d)" % (len(rec_text), sum(1 for a, b in zip(rec_text, tail) if a == b), sum(1 for a, b in zip(rec_text, tail) if a.rstrip() == b.rstrip())))
print("  lines of recount.out in all: %d" % len(rec_file))
th_text = block_after("**The referee's multiset on Z_1155**")
th_file = [l for l in open(U + "three22.out").read().split("\n") if l.strip()]
print("Z_1155 block: lines %d; equal to three22.out: %d of %d" % (len(th_text), sum(1 for a, b in zip(th_text, th_file) if a == b), len(th_file)))
