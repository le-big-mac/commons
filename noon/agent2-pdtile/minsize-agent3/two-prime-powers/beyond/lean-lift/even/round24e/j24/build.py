# build.py -- puts result.md together from result.tpl.md.
# Placeholders:  {{Q:key}}  a quotation cut by quotes.py (as a block);  {{QI:key}}  the same inside a sentence;  {{FILE:name}}  a file of this folder
# (a table written by a program);  {{OUT:file:regex}}  the lines of an output that match;  {{NOW}}, {{OLDEST}},
# {{WORDS}}  by command.
# Gates (the build stops if one fails):
#   numbers:   every number of three or more digits that I typed in the template stands in one of the
#              source texts or in an output of a program of this folder;
#   fragments: every phrase that I typed between double quotation marks (four characters or more; the marks of a line are paired in order) stands
#              word for word in one of the source texts (line breaks taken out); gate.out says in which.
import datetime
import glob
import json
import os
import re
import sys

EVEN = "/home/agent3/lean/lift-check/even/"
SRC = {
    "T24": "round24e/t24/result.final.md", "R1644": "round24e/r1644/result.final.md",
    "R1464": "round24e/r1464/result.final.md", "R1284": "round24e/r1284/result.final.md",
    "R10104": "round24e/r10104/result.final.md", "R1266": "round24e/r1266/result.final.md",
    "R1086": "round24e/r1086/result.final.md", "R888": "round24e/r888/result.final.md",
    "P24": "round24e/p24/result.final.md", "R20h": "round24d/r20h/result.final.md",
    "R20a": "round24d/r20a/result.final.md", "R20b": "round24d/r20b/result.final.md",
    "Z20b": "round24d/z20b/result.final.md", "N24": "round-n24/n24/result.final.md",
    "brief of round24b": "round24b/brief-twenty-four-b-COMMON.md",
    "brief of round24d": "round24d/brief-twenty-four-d-COMMON.md",
    "brief of round24e": "round24e/brief-twenty-four-e-COMMON.md",
    "my brief": "round24e/brief-j24.md",
    "Z20": "round24b/z20/result.final.md", "R1084": "round22/r1084/result.final.md", "R886": "round22/r886/result.final.md",
    "report of referee j24a": "round24e/report-referee-j24a.md", "report of referee j24b": "round24e/report-referee-j24b.md",
    "the coordinator's message": "round24e/message-j24-after-referees.txt",
    "this text as returned": "round24e/j24/result.as-returned.md",
    "this text as at the second looks": "round24e/j24/result.as-at-second-look.md",
    "second report of referee j24a": "round24e/report-referee-j24a-2.md", "second report of referee j24b": "round24e/report-referee-j24b-2.md",
    "the coordinator's last message": "round24e/message-j24-last.txt",
    "R18a": "round22/r18a/result.final.md",
    "T22": "round22/t22/result.final.md", "N22": "round23/n22/result.final.md",
    "third report of referee j24a": "round24e/report-referee-j24a-3.md", "third report of referee j24b": "round24e/report-referee-j24b-3.md",
    "the coordinator's very last message": "round24e/message-j24-verylast.txt",
    "this text as at the third look": "round24e/j24/result.as-at-third-look.md",
}
flat = {k: re.sub(r"\s+", " ", open(EVEN + p, encoding="utf-8").read()) for k, p in SRC.items()}
# the coordinator's working note: its sections 35, 36 and 41 only
_note = open("/home/agent3/pq2/rule/beyond-up-sets.md", encoding="utf-8").read()
_secs = []
for _num in ("35", "36", "41"):
    _m = re.search(r"^## " + _num + r"\..*$", _note, flags=re.M)
    _n = re.search(r"^## ", _note[_m.end():], flags=re.M)
    _secs.append(_note[_m.start(): _m.end() + (_n.start() if _n else len(_note))])
flat["the coordinator's note, sections 35, 36, 41"] = re.sub(r"\s+", " ", " ".join(_secs))
del _note
outs = ""
for f in sorted(glob.glob("*.out") + glob.glob("table_*.md")):
    if f != "gate.out":
        outs += open(f, encoding="utf-8").read() + "\n"
Q = json.load(open("quotes.json", encoding="utf-8"))
tpl = open("result.tpl.md", encoding="utf-8").read()

# ---------- the gates, on the template without its placeholders ----------
typed = re.sub(r"\{\{[^}]*\}\}", " ", tpl)
gate = []
pool = " ".join(flat.values()) + " " + outs
pool_nums = set(re.findall(r"\d+", pool))
typed_nums = set(re.findall(r"(?<![\w.])\d{3,}(?![\w])", typed))
missing_n = sorted((n for n in typed_nums if n not in pool_nums), key=int)
gate.append(f"numbers of three or more digits typed in the template: {len(typed_nums)} different ones; not found in a source or an output: {missing_n}")
frags = []
for ln in typed.split("\n"):
    pos = [i for i, ch in enumerate(ln) if ch == '"']
    assert len(pos) % 2 == 0, ("quotation marks not paired in the line", ln[:120])
    for a, b in zip(pos[0::2], pos[1::2]):       # the marks of a line pair up in order: no nesting in what I type
        fr = ln[a + 1:b]
        if len(fr) >= 4:
            frags.append(fr)
missing_f = []
typed_flat_sources = {k: v for k, v in flat.items()}
for fr in frags:
    where = [k for k, v in typed_flat_sources.items() if fr in v]
    if not where:
        missing_f.append(fr)
    gate.append(f"fragment [{fr[:70]}{'...' if len(fr) > 70 else ''}]: {', '.join(where) if where else 'NOT FOUND'}")
gate.append(f"fragments typed: {len(frags)}; not found word for word: {len(missing_f)}")
open("gate.out", "w", encoding="utf-8").write("\n".join(gate) + "\n")
if missing_n or missing_f:
    print("GATE FAILED")
    print("numbers not found:", missing_n)
    for fr in missing_f:
        print("fragment not found:", fr)
    sys.exit(1)


# ---------- the placeholders ----------
def quote(m):
    return "> " + Q[m.group(1)]


def fileblock(m):
    return open(m.group(1), encoding="utf-8").read().rstrip("\n")


def outlines(m):
    name, pat = m.group(1), m.group(2)
    lines = [ln for ln in open(name, encoding="utf-8").read().split("\n") if re.search(pat, ln)]
    assert lines, (name, pat)
    return "```\n" + "\n".join(lines) + "\n```"


text = re.sub(r"\{\{Q:([^}]+)\}\}", quote, tpl)
text = re.sub(r"\{\{QI:([^}]+)\}\}", lambda m: "“" + Q[m.group(1)] + "”", text)   # a quotation inside a sentence
text = re.sub(r"\{\{FILE:([^}]+)\}\}", fileblock, text)
text = re.sub(r"\{\{OUT:([^:}]+):([^}]+)\}\}", outlines, text)
mine = [f for f in os.listdir(".") if os.path.isfile(f)]
oldest = min(os.path.getmtime(f) for f in mine)
fmt = "%H:%M UTC on %-d %B %Y"
text = text.replace("{{OLDEST}}", datetime.datetime.fromtimestamp(oldest, datetime.timezone.utc).strftime(fmt))
text = text.replace("{{NOW}}", datetime.datetime.now(datetime.timezone.utc).strftime(fmt))
assert "{{" not in text.replace("{{WORDS}}", ""), re.findall(r"\{\{[^}]*\}\}", text)
words = len(text.split())
text = text.replace("{{WORDS}}", str(words))
open("result.md", "w", encoding="utf-8").write(text)
print(f"result.md written: {words} words; gates passed ({len(frags)} fragments found word for word; {len(typed_nums)} different numbers, all found)")
# the parts, by words
parts = re.split(r"\n(?=## \d\. )", text)
for p in parts:
    print(f"  {p.splitlines()[0][:60]}: {len(p.split())} words")
