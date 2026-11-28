"""Second look: the entries of the new section 9: every 'Old' block must be in the text as returned, every 'New' block in the text as it stands (before section 9)."""
import re
new = open("/home/agent3/lean/lift-check/even/kodd3/s/result.md", encoding="utf-8").read()
old = open("/home/agent3/lean/lift-check/even/kodd3/s/result.as-returned.md", encoding="utf-8").read()
body, s9 = new.split("\n## 9. Changes after the referee's report", 1)
entries = re.split(r"\n(?=\*\*\d+\. )", s9)
print("entries:", len(entries) - 1)
for e in entries[1:]:
    head = e.split("\n", 1)[0]
    m = re.search(r"Old:\n```\n(.*?)\n```\nNew:\n```\n(.*?)\n```", e, re.S)
    if not m: print("  NO Old/New BLOCKS:", head[:100]); continue
    o, n = m.group(1), m.group(2)
    ok_o = o.startswith("(nothing") or o in old
    ok_n = n in body
    print("  %-5s %-5s %s" % ("old:" + ("ok" if ok_o else "NO"), "new:" + ("ok" if ok_n else "NO"), head[:150]))
