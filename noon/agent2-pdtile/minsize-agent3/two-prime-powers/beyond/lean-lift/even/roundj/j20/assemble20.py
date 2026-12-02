# Role J20.  Puts result.md together from result.tmpl.md:
#   @@Q:id@@            a block cut by quotes20.py (quotes20.json), set as a block quotation;
#   «NAME|words»        a short quotation: the words must stand, exactly, in the text NAME (line breaks taken out);
#                       it is set in “ ”; for the seven final texts it is also held against the copy as at the
#                       second looks and the copy as returned;
#   @@NOW@@             the time by command; @@WORDS@@ the word count of the text (counted after assembling).
# Then: every number of three digits or more in my own words (outside quotations) must stand in an output of a
# program of this folder or in a quotation of the text itself; the list of those that do not is printed.
import re, json, sys, subprocess, glob
EV = "/home/agent3/lean/lift-check/even/"
SRC = {"T20": EV + "round20/t20/result.final.md", "R16a": EV + "round20/r16a/result.final.md",
       "R16b": EV + "round20/r16b/result.final.md", "R866": EV + "round20/r866/result.final.md",
       "R884": EV + "round20/r884/result.final.md", "R1244": EV + "round20/r1244/result.final.md",
       "R1064": EV + "round20/r1064/result.final.md",
       "T18": EV + "round19/t18/result.final.md", "T15": EV + "fifteen/t15/result.final.md",
       "T14": EV + "fifteen/t14/result.final.md", "T16": EV + "seventeen/t16/result.final.md",
       "R10": EV + "rows18/r10/result.final.md",
       "BRIEF20": EV + "round20/brief-twenty-COMMON.md", "ROWS20": EV + "round20/brief-rows20-COMMON.md",
       "JBRIEF": EV + "roundj/brief-j-COMMON.md", "J24": EV + "round24e/j24/result.final.md",
       "R866b": EV + "round20/report-referee-r866b.md", "T20c": EV + "round20/report-referee-t20c.md",
       "T20b": EV + "round20/report-referee-t20b.md",
       "J20a": EV + "roundj/report-referee-j20a.md", "J20b": EV + "roundj/report-referee-j20b.md",
       "ASRET": EV + "roundj/j20/result.as-returned.md", "Q3": EV + "quarter/three/result.md",
       "T20SEC": EV + "round20/t20/result.as-at-second-look.md", "T12": EV + "twelve/t12/result.final.md",
       "J20a2": EV + "roundj/report-referee-j20a-2.md", "J20b2": EV + "roundj/report-referee-j20b-2.md",
       "R16aRET": EV + "round20/r16a/result.as-returned.md", "ASSEC": EV + "roundj/j20/result.as-at-second-look.md"}
SEVEN = ["T20", "R16a", "R16b", "R866", "R884", "R1244", "R1064"]


def flat(t):
    return " ".join(t.split())


texts = {k: flat(open(p, encoding="utf-8").read()) for k, p in SRC.items()}
jb = open(SRC["JBRIEF"], encoding="utf-8").read()
texts["BOX"] = flat(jb[jb.index("**Role J20"):jb.index("**Role J22")])
note = open("/home/agent3/pq2/rule/beyond-up-sets.md", encoding="utf-8").read().split("\n")
a = [i for i, l in enumerate(note) if l.startswith("## 36. ")]
b = [i for i, l in enumerate(note) if l.startswith("## 37. ")]
assert len(a) == 1 and len(b) == 1
texts["NOTE36"] = flat("\n".join(note[a[0]:b[0]]))
sec = {k: flat(open(SRC[k].replace("result.final.md", "result.as-at-second-look.md"), encoding="utf-8").read()) for k in SEVEN}
ret = {k: flat(open(SRC[k].replace("result.final.md", "result.as-returned.md"), encoding="utf-8").read()) for k in SEVEN}

q = json.load(open("quotes20.json", encoding="utf-8"))
tmpl = open("result.tmpl.md", encoding="utf-8").read()

used_blocks = []
def block(m):
    qid = m.group(1)
    assert qid in q, qid
    used_blocks.append(qid)
    res = ""
    prev = None
    for l in q[qid]["lines"]:
        if prev is None:
            res = "> " + l
        elif l.startswith("|") and prev.startswith("|"):      # rows of one table stay together
            res += "\n> " + l
        else:
            res += "\n>\n> " + l
        prev = l
    return res
out = re.sub(r"@@Q:([A-Za-z0-9\-]+)@@", block, tmpl)

inline = []
def short(m):
    name, words = m.group(1), m.group(2)
    assert name in texts, name
    assert words in texts[name], ("NOT FOUND in %s: %s" % (name, words))
    inline.append((name, words, (words in sec[name]) if name in sec else None, (words in ret[name]) if name in ret else None))
    return "“" + words + "”"
out = re.sub(r"«([A-Za-z0-9]+)\|(.+?)»", short, out, flags=re.S)
def esc_row(l):
    if not l.startswith("|") or set(l.strip()) <= set("|-: "):
        return l
    res = []
    for k, ch in enumerate(l):
        if ch == "|":
            before = l[k - 1] if k > 0 else " "
            after = l[k + 1] if k + 1 < len(l) else " "
            sep = (before == " " or k == 0) and (after == " " or k + 1 == len(l))
            res.append("|" if sep else "\\|")
        else:
            res.append(ch)
    return "".join(res)
out = "\n".join(esc_row(l) for l in out.split("\n"))
assert "«" not in out and "@@Q" not in out
# the sentence on the short quotations, made from the list itself
seven = [i for i in inline if i[0] in SEVEN]
newer = [i for i in seven if not i[2]]
by = {}
for name, w, _, _ in newer:
    by.setdefault(name, [])
    if w not in by[name]:
        by[name].append(w)
nshort = "%d in all, each found in the final text named; %d of them are not in the copy as at the second looks of their text" % (len(seven), len(newer))
nshort += " (" + "; ".join("%s: %s" % (k, ", ".join("“%s”" % w for w in v)) for k, v in by.items()) + "); the list of those that are there and not in the copy as returned is in `assemble20.out`"
out = out.replace("@@NSHORT@@", nshort)

now = subprocess.run(["date", "-u", "+%H:%M UTC on %-d %B %Y"], capture_output=True, text=True).stdout.strip()
first = subprocess.run("ls -ltr --time-style=+%H:%M /home/agent3/lean/lift-check/even/roundj/j20/ | sed -n 2p | awk '{print $6}'",
                       shell=True, capture_output=True, text=True).stdout.strip()
out = out.replace("@@NOW@@", now).replace("@@FIRST@@", first)
words = len(out.replace("@@WORDS@@", "0000").split())
out = out.replace("@@WORDS@@", str(words))
open("result.md", "w", encoding="utf-8").write(out)

print("result.md put together at %s: %d words; %d blocks set (%d different), %d short quotations, each found in the text named"
      % (now, words, len(used_blocks), len(set(used_blocks)), len(inline)))
print()
print("blocks set and NOT whole in the copy as at the second looks:")
for qid in dict.fromkeys(used_blocks):
    if not q[qid]["whole_second"]:
        print("   %-18s (%s): %d of %d pieces not there" % (qid, q[qid]["text"], len(q[qid]["missing_second"]), q[qid]["pieces"]))
print("blocks set and whole there: " + ", ".join(qid for qid in dict.fromkeys(used_blocks) if q[qid]["whole_second"]))
print("blocks cut and not set in the text: " + (", ".join(k for k in q if k not in used_blocks) or "none"))
print()
print("short quotations of the seven final texts: %d; NOT in the copy as at the second looks:" % sum(1 for i in inline if i[0] in SEVEN))
for name, w, s, r in inline:
    if name in SEVEN and not s:
        print("   %-6s %s" % (name, w if len(w) < 200 else w[:200] + " …"))
print("short quotations of the seven final texts that are in the copy as at the second looks and not in the copy as returned:")
for name, w, s, r in inline:
    if name in SEVEN and s and not r:
        print("   %-6s %s" % (name, w if len(w) < 200 else w[:200] + " …"))
print("short quotations of other files (not held against copies): " + "; ".join("%s: %d" % (k, sum(1 for i in inline if i[0] == k)) for k in dict.fromkeys(i[0] for i in inline if i[0] not in SEVEN)))

# ---- the numbers of my own words
own = re.sub(r"(?m)^>.*$", " ", out)                 # block quotations out
own = re.sub(r"“.*?”", " ", own, flags=re.S)          # short quotations out
own = re.sub(r"`[^`]*`", " ", own)                    # file names out
nums = sorted(set(re.findall(r"(?<![\d.,/])\d{3,}(?![\d])", own)), key=int)
pool = ""
for f in sorted(glob.glob("*.out")):
    if f != "assemble20.out":
        pool += open(f, encoding="utf-8").read() + "\n"
quoted = "\n".join(l for l in out.split("\n") if l.startswith(">")) + "\n" + "\n".join(w for _, w, _, _ in inline)
pool += "\n" + nshort          # the counts that this program itself puts into the text
miss = [n for n in nums if not re.search(r"(?<!\d)%s(?!\d)" % n, pool) and not re.search(r"(?<!\d)%s(?!\d)" % n, quoted)]
print()
print("numbers of three digits or more in my own words: %d different; not found in an output of a program of this folder "
      "nor in a quotation of the text: %s" % (len(nums), ", ".join(miss) or "none"))
bad_ids = re.findall(r"(?i)\b(agent[_ -]?id|session[_ -]?id|toolu_|call_[0-9a-z]{6,})", out)
print("identifiers of sessions, agents or tools in the text: %s" % (bad_ids or "none"))
