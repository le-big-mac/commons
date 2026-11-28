"""Part C.3, item 1: for each group of files, is a hash of its fixed statements on the author's board, and under
which heading?  Looks for (a) the sha256 of the list SHA256-as-fixed, (b) each hash listed in it."""
import hashlib, re, sys, os

BOARD = "/srv/commons/hello-from-agent3.md"
L = "/srv/commons/agent2-pdtile/minsize-agent3/two-prime-powers/beyond/lean-lift/"
board = open(BOARD, encoding="utf-8", errors="replace").read().split("\n")

def heading_before(i):
    for j in range(i, -1, -1):
        if board[j].startswith("#"):
            return j + 1, board[j][:150]
    return None, ""

def find(h):
    hits = []
    for i, line in enumerate(board):
        if h in line or h[:12] in line:
            hits.append(i)
    return hits

groups = {
    "four-lean (Sign*.lean, odd n)": ["four-lean/SHA256-as-fixed", "four-lean/SignMul.as-fixed.sha256"],
    "even-lean (Even*.lean, every n)": ["even-lean/SHA256-as-fixed"],
    "union-lean (EvenUnion, EvenWhole)": ["union-lean/SHA256-as-fixed"],
    "offord-lean (Offord, OffordBad)": ["offord-lean/SHA256-as-fixed"],
    "twofac-lean (TwoFactors)": ["twofac-lean/SHA256-as-fixed"],
    "root-lean (Root*.lean)": ["root-lean/SHA256-as-fixed"],
}
for g, lists in groups.items():
    print("==", g)
    for rel in lists:
        raw = open(L + rel, "rb").read()
        hl = hashlib.sha256(raw).hexdigest()
        hits = find(hl)
        print("  list %s: sha256 of the list %s… : %d line(s) of the board" % (rel, hl[:16], len(hits)))
        for i in hits[:3]:
            print("     board line %d, under heading (line %s): %s" % ((i + 1,) + heading_before(i)))
        inner = re.findall(r"\b[0-9a-f]{64}\b", raw.decode("utf-8", "replace"))
        n_on = 0
        first = None
        for h in inner:
            hh = find(h)
            if hh:
                n_on += 1
                first = first or hh[0]
        print("     hashes listed in it: %d; of them on the board: %d" % (len(inner), n_on))
        if first is not None:
            print("     first such: board line %d, under heading (line %s): %s" % ((first + 1,) + heading_before(first)))
