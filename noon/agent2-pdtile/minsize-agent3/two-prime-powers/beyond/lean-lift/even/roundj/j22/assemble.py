# Puts the quotations into result.tmpl.md and writes result.md.  Holds what I typed against the files:
#  - every number of four or more digits of the template must stand in one of the texts read or in an output of this folder;
#  - every stretch in straight double quotes of the template must stand in one of the texts read (line breaks taken out);
#  - no placeholder may be left; the seven statement blocks must be whole in the copies as at the second looks.
import re, json, os, sys, glob, datetime, subprocess, hashlib

HERE = "/home/agent3/lean/lift-check/even/roundj/j22/"
EVEN = "/home/agent3/lean/lift-check/even/"
Q = json.load(open(HERE + "quotes.json", encoding="utf-8"))
tmpl = open(HERE + "result.tmpl.md", encoding="utf-8").read()


def flat(s):
    return re.sub(r"\s+", " ", s)


# ---- the sources that typed numbers and typed quotations are held against
src = {}
for r in ["t22", "r18a", "r18b", "w18", "u20", "r1444", "r1264", "r1084", "r1066", "r886"]:
    src[r] = flat(open(EVEN + "round22/%s/result.final.md" % r, encoding="utf-8").read())
for nm, pth in [("n22", "round23/n22"), ("t18", "round19/t18"), ("t20", "round20/t20"), ("n1", "nine/n1"), ("r10", "rows18/r10"),
                ("t14", "fifteen/t14"), ("r14a", "rows18/r14a"), ("r16a", "round20/r16a"), ("r8", "rows18/r8"), ("t21", "round21/t21")]:
    src[nm] = flat(open(EVEN + pth + "/result.final.md", encoding="utf-8").read())
for nm, pth in [("rep_j22a", "roundj/report-referee-j22a.md"), ("rep_j22b", "roundj/report-referee-j22b.md"),
                ("rep_r18a3", "round22/report-referee-r18a3.md"), ("rep_r18a3_2", "round22/report-referee-r18a3-2.md"),
                ("rep_r18a1_2", "round22/report-referee-r18a1-2.md"), ("rep_t22b_2", "round22/report-referee-t22b-2.md"),
                ("rep_r1444a", "round22/report-referee-r1444a.md"), ("rep_t20a_2", "round20/report-referee-t20a-2.md"),
                ("msg", "roundj/message-j22-after-referees.txt"), ("msg2", "roundj/message-j22-last.txt"),
                ("rep_j22a_2", "roundj/report-referee-j22a-2.md"), ("rep_j22b_2", "roundj/report-referee-j22b-2.md")]:
    src[nm] = flat(open(EVEN + pth, encoding="utf-8").read())
note = open("/home/agent3/pq2/rule/beyond-up-sets.md", encoding="utf-8").read()
a = note.index("\n## 41. ")
src["note41"] = flat(note[a:note.index("\n## 42. ", a)])
src["brief"] = flat(open(EVEN + "roundj/brief-j-COMMON.md", encoding="utf-8").read())
src["brief22"] = flat(open(EVEN + "round22/brief-twenty-two-COMMON.md", encoding="utf-8").read())
src["j24"] = flat(open(EVEN + "round24e/j24/result.final.md", encoding="utf-8").read())
outs = {os.path.basename(f): open(f, encoding="utf-8").read() for f in glob.glob(HERE + "*.out") + [HERE + "runall.log"]}

used = re.findall(r"@@([QP]):([A-Za-z0-9_]+)@@", tmpl)
keys = [k for _, k in used]
missing = [k for k in keys if k not in Q]
assert not missing, ("quotations not cut", missing)
usedset = list(dict.fromkeys(keys))

# ---- numbers and typed quotations of the template (the placeholders taken out first)
bare = re.sub(r"@@[A-Za-z0-9_:]+@@", " ", tmpl)
nums = sorted(set(re.findall(r"(?<![0-9/])\d{4,}(?![0-9])", bare)), key=int)
allsrc = " ".join(src.values())
allout = " ".join(outs.values())
notfound = [n for n in nums if n not in allsrc and n not in allout]
onlyout = [n for n in nums if n not in allsrc and n in allout]
print("numbers of four or more digits typed in the template: %d different; in a text read: %d; only in an output of this folder: %d %s; in neither: %d %s"
      % (len(nums), len(nums) - len(onlyout) - len(notfound), len(onlyout), onlyout, len(notfound), notfound))
tq = sorted(set(m for m in re.findall(r'"([^"\n]{3,400}?)"', bare)))
tq_missing = [t for t in tq if flat(t.replace("\\|", "|")) not in allsrc]
print("stretches in straight double quotes typed in the template: %d different; not standing in a text read: %d" % (len(tq), len(tq_missing)))
for t in tq_missing:
    print("     NOT FOUND: \"%s\"" % t)

# ---- substitution
def block(k):
    return "> " + Q[k]["text"]

def inline(k):
    t = Q[k]["text"]
    t = re.sub(r"^(# |- |> )", "", t)
    return "“" + t + "”"

out = re.sub(r"@@Q:([A-Za-z0-9_]+)@@", lambda m: block(m.group(1)), tmpl)
out = re.sub(r"@@P:([A-Za-z0-9_]+)@@", lambda m: inline(m.group(1)), out)

with2 = [k for k in usedset if "whole_second" in Q[k]]
newer = [k for k in with2 if not Q[k]["whole_second"]]
for k in ["t22_thm", "r18a_thm", "r1444_thm", "r1264_thm", "r1084_thm", "r1066_thm", "r886_thm", "r18a_z18", "n22_lemma", "t22_remB", "t20_corB20", "t20_A20given", "t18_A18given"]:
    assert Q[k]["whole_second"], k
NAMES = {"t21": "T21", "t14": "T14", "r14a": "R14a", "r16a": "R16a", "r8": "R8", "t22": "T22", "r18a": "R18a", "r18b": "R18b", "w18": "W18", "u20": "U20", "r1444": "R1444", "r1264": "R1264", "r1084": "R1084",
         "r1066": "R1066", "r886": "R886", "n22": "N22", "t18": "T18", "t20": "T20", "n1": "N1", "r10": "R10"}
lines = []
assert not Q["t20_rem18"]["whole_second"] and not Q["t20_rem18_tail"]["whole_second"]
for k in newer:
    q = Q[k]
    miss = q["missing_second"]
    head = q["text"][:70].replace("\n", " ")
    lines.append("- %s, the quotation that begins “%s…” (%d of its %d clauses): %s" % (
        NAMES[q["src"]], head, len(miss), q["pieces"], "; ".join("“%s”" % (m if len(m) <= 150 else m[:150] + "…") for m in miss[:6])
        + (" and %d more" % (len(miss) - 6) if len(miss) > 6 else "")))
out = out.replace("@@NEWER@@", "\n".join(lines))
# ---- what belongs to the text as at the second looks (the first list of part 7 keeps its own numbers)
_sl = open(HERE + "result.as-at-second-look.md", encoding="utf-8").read()
assert hashlib.sha256(_sl.encode("utf-8")).hexdigest().startswith("60f03853b0f9c85a")
_numline = next(l for l in _sl.split("\n") if l.startswith("**Numbers.** No number of Theorem J22"))
out = out.replace("@@NUMBERS_FIRST@@", _numline)
_ms = re.search(r"this text, revised after the reports, was put together at ([0-9:]+ UTC on [0-9]+ [A-Za-z]+ [0-9]+); it has ([0-9]+) words", _sl)
assert int(_ms.group(2)) == len(_sl.split())
out = out.replace("@@TIME_SECOND@@", _ms.group(1)).replace("@@WORDS_SECOND@@", _ms.group(2))
out = out.replace("@@NQ_SL@@", re.search(r"cut from its file by `quotes.py` \((\d+) of them", _sl).group(1))
out = out.replace("@@NS_SL@@", re.search(r"\((\d+) expressions\)", _sl).group(1))
_m3 = re.search(r"Of the (\d+) quotations of this text that are from texts with a copy as at the second looks, (\d+) are not whole", _sl)
out = out.replace("@@NQ2_SL@@", _m3.group(1)).replace("@@NNEW_SL@@", _m3.group(2))
out = out.replace("@@NTQ_SL@@", re.search(r"against the files read \((\d+) different phrases", _sl).group(1))
_sl_t = re.sub(r"@@[A-Za-z0-9_:]+@@", " ", open(HERE + "result.tmpl.as-at-second-look.md", encoding="utf-8").read())
_sl_nums = set(re.findall(r"(?<![0-9/])\d{4,}(?![0-9])", _sl_t))
out = out.replace("@@NEWNUMS2@@", ", ".join(n for n in nums if n not in _sl_nums) or "none")
out = out.replace("@@R18_NEW@@", str(len(Q["t20_rem18"]["missing_second"]))).replace("@@R18_ALL@@", str(Q["t20_rem18"]["pieces"]))
assert Q["t20_rem18_last"]["whole_second"] and Q["t20_rem18"]["text"].endswith(Q["t20_rem18_last"]["text"])
# the quotations of part 1 that are not whole in a second-look copy are exactly the ones that the text names
_p1 = tmpl[tmpl.index("## 1. Theorem J22"):tmpl.index("## 2. The checks")]
_p1keys = [k for _, k in re.findall(r"@@([QP]):([A-Za-z0-9_]+)@@", _p1) if "whole_second" in Q[k]]
_notwhole = sorted(set(k for k in _p1keys if not Q[k]["whole_second"]))
assert _notwhole == sorted(["t20_rem18", "t18_L153", "t18_P106", "t18_P88", "t22_stand", "r18a_stand", "r1444_stand", "r1264_stand", "r1084_stand", "r1066_stand", "r886_stand", "n22_read"]), _notwhole
_old_t = re.sub(r"@@[A-Za-z0-9_:]+@@", " ", open(HERE + "result.tmpl.as-returned.md", encoding="utf-8").read())
_old_nums = set(re.findall(r"(?<![0-9/])\d{4,}(?![0-9])", _old_t))
out = out.replace("@@NEWNUMS@@", ", ".join(n for n in nums if n not in _old_nums))
_ar0 = open(HERE + "result.as-returned.md", encoding="utf-8").read()
out = out.replace("@@NQ_OLD@@", re.search(r"\((\d+) quotations stand in this text", _ar0).group(1))
out = out.replace("@@NS_OLD@@", re.search(r"\((\d+) expressions\)", _ar0).group(1))
_m2 = re.search(r"Of the (\d+) quotations of this text that are from texts with a copy as at the second looks, (\d+) are not whole", _ar0)
out = out.replace("@@NQ2_OLD@@", _m2.group(1)).replace("@@NNEW_OLD@@", _m2.group(2))
out = out.replace("@@NTQ@@", str(len(tq)))
out = out.replace("@@NQ@@", str(len(usedset))).replace("@@NQ2@@", str(len(with2))).replace("@@NNEW@@", str(len(newer)))
ms = re.search(r"(\d+) expressions, 0 differences", outs["sums22.out"])
out = out.replace("@@NSUMS@@", ms.group(1))
secs = [float(x) for x in re.findall(r"seconds=([0-9.]+)", outs["runall.log"])]
assert all("rc=0" in l and "errbytes=0" in l for l in outs["runall.log"].strip().split("\n"))
out = out.replace("@@MAXSEC@@", "%.1f" % max(secs))
files = [f for f in glob.glob(HERE + "*") if os.path.isfile(f)]
oldest = min(os.stat(f).st_mtime for f in files if not f.endswith("result.md"))
fmt = lambda t: datetime.datetime.fromtimestamp(t, datetime.timezone.utc).strftime("%H:%M UTC on %-d %B %Y")
_ar = open(HERE + "result.as-returned.md", encoding="utf-8").read()
_m = re.search(r"this text was put together at ([0-9:]+ UTC on [0-9]+ [A-Za-z]+ [0-9]+); it has ([0-9]+) words", _ar)
assert int(_m.group(2)) == len(_ar.split())
out = out.replace("@@TIME_RETURNED@@", _m.group(1)).replace("@@WORDS_RETURNED@@", _m.group(2))
out = out.replace("@@TIME_MSG@@", fmt(os.stat(EVEN + "roundj/message-j22-after-referees.txt").st_mtime))
out = out.replace("@@TIME_MSG2@@", fmt(os.stat(EVEN + "roundj/message-j22-last.txt").st_mtime))
out = out.replace("@@TIME_OLDEST@@", fmt(oldest)).replace("@@TIME_NOW@@", fmt(datetime.datetime.now(datetime.timezone.utc).timestamp()))
w = len(out.replace("@@WORDS@@", "0").split())
out = out.replace("@@WORDS@@", str(w))
import hashlib
assert hashlib.sha256(open(HERE + "result.as-returned.md", "rb").read()).hexdigest().startswith("107180b1f3b9b653")
left = re.findall(r"@@[A-Za-z0-9_:]*@@", out)
assert not left, left
open(HERE + "result.md", "w", encoding="utf-8").write(out)
print("result.md written: %d words; quotations standing in it: %d; of texts with a second-look copy: %d; not whole there: %d %s"
      % (len(out.split()), len(usedset), len(with2), len(newer), newer))
unused = [k for k in Q if k not in usedset]
print("cut and not used in the text: %d %s" % (len(unused), unused))
if notfound or tq_missing:
    print("ATTENTION: typed numbers or quotations that stand in no file")
    sys.exit(2)
print("assemble.py: done")
