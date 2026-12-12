#!/usr/bin/env python3
"""compare.py MINE THEIRS -- compare two tables column by column, by column name."""
import sys

COLS = ["a", "lost", "bites", "max_last", "med_last", "with_last0"]


def read(path):
    with open(path, newline="") as f:
        raw = f.read()
    lines = raw.split("\n")
    if lines and lines[-1] == "":
        lines.pop()
    head = lines[0].rstrip("\r").split("\t")
    rows = {}
    for ln in lines[1:]:
        p = ln.rstrip("\r").split("\t")
        if len(p) != len(head):
            print("   line with %d fields, head has %d: %r" % (len(p), len(head), ln))
        d = dict(zip(head, p))
        rows[d[head[0]]] = d
    return head, rows, raw


mine_h, mine, raw1 = read(sys.argv[1])
their_h, their, raw2 = read(sys.argv[2])
print("mine  :", sys.argv[1], "head", mine_h, "widths", len(mine))
print("theirs:", sys.argv[2], "head", their_h, "widths", len(their))
print("files byte-for-byte equal:", raw1 == raw2)
only_m = [a for a in mine if a not in their]
only_t = [a for a in their if a not in mine]
print("widths only in mine:", only_m, "| only in theirs:", only_t)
common = [a for a in mine if a in their]
for c in COLS[1:]:
    if c not in their_h:
        print("column %s: MISSING in theirs" % c)
        continue
    diff = [a for a in common if mine[a][c] != their[a][c]]
    print("column %-10s differs at %d of %d widths %s" % (c, len(diff), len(common), diff if diff else ""))
bad = [a for a in common if any(mine[a].get(c) != their[a].get(c) for c in COLS)]
for a in bad:
    print("  mine  : " + "\t".join(mine[a].get(c, "?") for c in COLS))
    print("  theirs: " + "\t".join(their[a].get(c, "?") for c in COLS))
