# Puts the tables of the runs together.  usage: aggr.py run1.out run2.out ...
import sys, re
tot = {}
nB = 0
viol = 0
bysize = {}
bymod = {}
kinds = {}
for fn in sys.argv[1:]:
    lines = open(fn, encoding="utf-8").read().split("\n")
    assert any(l.startswith("VIOLATIONS:") for l in lines), fn
    inkinds = False
    for l in lines:
        if l.startswith("VIOLATIONS:"):
            viol += int(l.split(":")[1])
        if l.startswith("VIOLATION "):
            print(fn, l)
        mo = re.match(r"^family .* multisets (\d+) seconds", l)
        if mo:
            nB += int(mo.group(1))
        if l.startswith("by size:"):
            for a, b in re.findall(r"(\d+): (\d+)", l):
                bysize[int(a)] = bysize.get(int(a), 0) + int(b)
        if l.startswith("by modulus:"):
            for a, b in re.findall(r"(\d+): (\d+)", l):
                bymod[int(a)] = bymod.get(int(a), 0) + int(b)
        if l.startswith("kinds:"):
            inkinds = True
            continue
        if l.startswith("check |"):
            inkinds = False
        if inkinds and l.startswith("    "):
            k, v = l.strip().rsplit(" ", 1)
            kinds[k] = kinds.get(k, 0) + int(v)
        if l.startswith("| "):
            body, v = l.rsplit("| viol ", 1)
            cells = [c.strip() for c in body.strip().strip("|").split(" | ")]
            name = cells[0]
            cases, non, eq = int(cells[1]), int(cells[2]), int(cells[3])
            room = None if cells[4] == "None" else int(cells[4])
            roompos = None if cells[5] == "None" else int(cells[5])
            ex = cells[6]
            t = tot.setdefault(name, dict(cases=0, non=0, eq=0, room=None, roompos=None, ex=None, viol=0))
            t["cases"] += cases; t["non"] += non; t["eq"] += eq; t["viol"] += int(v)
            if room is not None and (t["room"] is None or room < t["room"]): t["room"] = room
            if roompos is not None and (t["roompos"] is None or roompos < t["roompos"]):
                t["roompos"] = roompos; t["ex"] = ex
print("runs:", len(sys.argv) - 1, "; multisets:", nB, "; violations:", viol)
print("by size:", dict(sorted(bysize.items())), "sum", sum(bysize.values()))
print("by modulus:", dict(sorted(bymod.items())), "sum", sum(bymod.values()))
print("kinds and shapes:")
for k in sorted(kinds): print("   ", k, kinds[k])
def dash(x):
    return "-" if x is None else str(x)
for title, sel in (("the rules", lambda k: not (k.startswith("given numbers") or k.startswith("the numbers"))),
                   ("the numbers taken", lambda k: k.startswith("given numbers") or k.startswith("the numbers"))):
    print()
    print("TABLE:", title, "(of", nB, "multisets)")
    print("| check | met the hypothesis | with a signing | met as an equality | least room | least room with a signing | exceeded |")
    print("|---|---|---|---|---|---|---|")
    for k in sorted(tot):
        if not sel(k):
            continue
        t = tot[k]
        if t["room"] is None:      # an inclusion or an equality of sets, not a count against a bound
            print("| %s | %d | (holds or fails) | - | - | - | %d |" % (k.replace("|", "&#124;"), t["cases"], t["viol"]))
        else:
            print("| %s | %d | %d | %d | %s | %s | %d |" % (k.replace("|", "&#124;"), t["cases"], t["non"], t["eq"], dash(t["room"]), dash(t["roompos"]), t["viol"]))
print()
print("examples at the least room with a signing:")
for k in sorted(tot):
    if tot[k]["ex"] and tot[k]["ex"] != "None": print("   ", k, "::", tot[k]["ex"][:230])
