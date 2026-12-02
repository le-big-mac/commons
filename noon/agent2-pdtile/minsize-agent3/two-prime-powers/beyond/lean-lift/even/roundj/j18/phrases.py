# Every phrase that result.tpl.md has between curly quotation marks, held against the files (role J18):
# is it in a final text, the note's section 35, the brief, or an earlier text named; and, if it is in one of
# the four final texts, is it whole in that text's copy as at the second looks?
import re, json
ROOT = "/home/agent3/lean/lift-check/even/"
def flat(p): return " ".join(open(p, encoding="utf-8").read().split())
FIN = {"T18": "round19/t18/", "R14a": "rows18/r14a/", "R10": "rows18/r10/", "R8": "rows18/r8/"}
fin = {k: flat(ROOT + d + "result.final.md") for k, d in FIN.items()}
sec = {k: flat(ROOT + d + "result.as-at-second-look.md") for k, d in FIN.items()}
oth = {"the note, section 35": flat("note35.txt"), "the brief of round J": flat(ROOT + "roundj/brief-j-COMMON.md"),
       "N1": flat(ROOT + "nine/n1/result.final.md"), "T15": flat(ROOT + "fifteen/t15/result.final.md"),
       "T16": flat(ROOT + "seventeen/t16/result.final.md"), "the brief of round19": flat(ROOT + "round19/brief-nineteen-COMMON.md"),
       "the brief of the round on the rows": flat(ROOT + "rows18/brief-rows18-COMMON.md"),
       "Q3": flat(ROOT + "quarter/three/result.md"), "the first text of section 17": flat(ROOT + "quarter/one/result.md"),
       "T12": flat(ROOT + "twelve/t12/result.final.md"), "T14": flat(ROOT + "fifteen/t14/result.final.md"),
       "T13": flat(ROOT + "twelve/t13/result.final.md"), "T17": flat(ROOT + "seventeen/t17/result.final.md"),
       "T18's second referee's second-look report": flat(ROOT + "round19/report-referee-t18b-2.md"),
       "T18's third referee's first report": flat(ROOT + "round19/report-referee-t18c.md"),
       "the report of referee j18a": flat(ROOT + "roundj/report-referee-j18a.md"),
       "the report of referee j18b": flat(ROOT + "roundj/report-referee-j18b.md"),
       "the second report of referee j18a": flat(ROOT + "roundj/report-referee-j18a-2.md"),
       "the second report of referee j18b": flat(ROOT + "roundj/report-referee-j18b-2.md")}
tpl = flat("result.tpl.md")
ph = []
for mo in re.finditer(r"“([^“”]+)”", tpl):
    p = mo.group(1).strip()
    if p not in ph: ph.append(p)
nowhere = []; newer = []; rows = []
for p in ph:
    where = [k for k in fin if p in fin[k]]
    other = [k for k in oth if p in oth[k]]
    if not where and not other:
        nowhere.append(p); continue
    nw = [k for k in where if p not in sec[k]]
    if where and len(nw) == len(where): newer.append((p, where))
    rows.append((p, where, other, nw))
print("PHRASES between curly quotation marks in my text:", len(ph), "; in none of the files searched:", len(nowhere))
for p in nowhere: print("NOWHERE | “%s”" % p)
print("| phrase that stands in a final text and not in that text's copy as at the second looks | text |")
print("|---|---|")
for p, w in newer: print("| “%s” | %s |" % ((p if len(p) < 160 else p[:120] + " … " + p[-30:]).replace("|", "\\|"), ", ".join(w)))
with open("phrases-full.out", "w", encoding="utf-8") as fh:
    fh.write("every phrase between curly quotation marks in result.tpl.md, with every file of the list in which it stands (final texts first; then the others)\n")
    for p, where, other, nw in rows:
        fh.write("“%s” | %s | not in the second-look copy of: %s\n" % (p, ", ".join(where + other), ", ".join(nw) or "—"))
print("COUNTS | of the %d phrases, %d stand in one of the four final texts (%d of them not whole in its copy as at the second looks) and %d only in another file searched (the note's section 35, the briefs, N1, Q3, the first text of section 17, T12 to T17, two reports on T18, the four reports on this text)" %
      (len(ph), sum(1 for r in rows if r[1]), len(newer), sum(1 for r in rows if not r[1])))
print("RESULT phrases:", "every phrase found" if not nowhere else "%d phrases NOT found" % len(nowhere))
