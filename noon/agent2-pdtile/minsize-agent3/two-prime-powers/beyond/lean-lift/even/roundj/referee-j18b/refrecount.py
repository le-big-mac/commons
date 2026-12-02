# Referee: the author's fourteen multisets (roundj/j18/multisets.json, read only) counted by the referee's counter
# and held against the numbers of the author's output count18.out (parsed from its table lines).
import json, re
import refcount
A = "/home/agent3/lean/lift-check/even/roundj/j18/"
data = json.load(open(A + "counted.json"))
out = open(A + "count18.out", encoding="utf-8").read()
rows = {}
for l in out.split("\n"):
    mo = re.match(r"\| (.+?) \| Z_(\d+) \| \(([\d,]+)\) \| (\d+) \| (\d+) \| (\S+) \| (\[.*\]) \|$", l)
    if mo:
        B = tuple(json.loads(mo.group(7)))
        rows[(int(mo.group(2)), B)] = (tuple(int(x) for x in mo.group(3).strip(",").split(",") if x), int(mo.group(4)), int(mo.group(5)), mo.group(6))
print("items in the author's counted.json:", len(data), "; table lines in the author's count18.out:", len(rows))
ndiff = 0; seen = 0
for it in data:
    B, n = it["B"], it["n"]
    r = refcount.count(B, n)
    fs, j = refcount.first_split(B, n)
    key = (n, tuple(B))
    a = rows.get(key)
    same = a is not None and a[0] == fs and a[1] == r["bad"] and a[2] == r["outside"] and (a[3] == str(r["bad"])) and it.get("expect") == r["bad"] and r["sum0"] == 48620
    seen += (a is not None); ndiff += (not same)
    print("Z_%d %s | referee: first split %s, bad %d, outside %d | author's line: %s | the file's count in that line: %s | SAME: %s" % (n, B, fs, r["bad"], r["outside"], a[:3] if a else None, a[3] if a else None, same))
assert ndiff == 0 and seen == len(data) == len(rows)
print("RESULT refrecount: %d multisets of the author's list counted by the referee's counter; different from the author's line or from the file's count: %d" % (len(data), ndiff))
