import re, collections
E = "/home/agent3/lean/lift-check/even/"
raw = open(E + "round24e/p24/result.final.md", encoding="utf-8").read()
i = raw.index("How the record lies at 25")
print(raw[i:i + 5200])
