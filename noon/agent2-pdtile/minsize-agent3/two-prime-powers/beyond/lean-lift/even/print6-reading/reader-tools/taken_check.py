# usage: python3 -I taken_check.py report-reader.md draft1 [draft2 ...]
# For every backticked string of 60 characters or more on a line of the report that begins a replacement or an offer,
# say whether it is found word for word in one of the drafts.
import sys, re
rep = open(sys.argv[1], encoding="utf-8").read().split("\n")
drafts = {p: open(p, encoding="utf-8").read() for p in sys.argv[2:]}
head = ""
n = found = 0
for line in rep:
    if line.startswith("### "):
        head = line[4:40]
    if re.match(r"^\s*-?\s*(Replacement|Offered|Replacement for)", line) or line.startswith("` [Added"):
        for s in re.findall(r"`([^`]{60,})`", line):
            n += 1
            where = [p for p, t in drafts.items() if s.strip() in t]
            found += bool(where)
            print(("FOUND in " + ",".join(where)) if where else "NOT FOUND", "|", head, "|", s[:70].replace("\n", " "))
print("strings tested:", n, "| found word for word:", found)
