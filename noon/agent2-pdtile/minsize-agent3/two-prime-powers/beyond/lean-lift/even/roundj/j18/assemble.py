# Puts result.md together from result.tpl.md (role J18): the quotations from quotes.json, lines and blocks
# of the outputs of the programs, the time by command.  Nothing of the quotations or tables is typed.
import json, re, sys, os, time, glob
q = json.load(open("quotes.json"))
tpl = open("result.tpl.md", encoding="utf-8").read()
def Q(m):
    key = m.group(1); assert key in q, key
    return "> " + q[key]["block"]
def LINES(m):
    f, pat = m.group(1), m.group(2)
    L = [l for l in open(f, encoding="utf-8").read().split("\n") if re.search(pat, l)]
    assert L, (f, pat)
    # consecutive lines that begin with "|" are a table (a separator line is put in if the output has none);
    # the other lines go into a code block, as printed
    groups = []
    for l in (x.strip() for x in L):
        kind = "t" if l.startswith("|") else "c"
        if groups and groups[-1][0] == kind: groups[-1][1].append(l)
        else: groups.append((kind, [l]))
    parts = []
    for kind, ls in groups:
        if kind == "t":
            if len(ls) < 2 or not ls[1].startswith("|---"):
                ls = [ls[0], "|" + "---|" * (ls[0].count("|") - 1)] + ls[1:]
            parts.append("\n".join(ls))
        else:
            parts.append("```\n" + "\n".join(ls) + "\n```")
    return "\n\n".join(parts)
def BLOCK(m):
    f = m.group(1)
    return "```\n" + open(f, encoding="utf-8").read().rstrip() + "\n```"
def HEAD(m):
    f, k = m.group(1), int(m.group(2))
    return "```\n" + "\n".join(open(f, encoding="utf-8").read().split("\n")[:k]) + "\n```"
def NOW(m): return time.strftime("%H:%M UTC on %-d %B %Y", time.gmtime())
def OLDEST(m):
    t = min(os.path.getmtime(f) for f in glob.glob("*") if os.path.isfile(f))
    t0 = os.path.getmtime("count18.py")
    return time.strftime("%H:%M UTC on %-d %B %Y", time.gmtime(min(t, t0)))
placed = re.findall(r"\{\{Q:([^}]+)\}\}", tpl)
tpl = tpl.replace("{{NQ}}", str(len(set(placed)))).replace("{{NCUT}}", str(len(q)))
out = re.sub(r"\{\{Q:([^}]+)\}\}", Q, tpl)
out = re.sub(r"\{\{LINES:([^:}]+):([^}]+)\}\}", LINES, out)
out = re.sub(r"\{\{BLOCK:([^}]+)\}\}", BLOCK, out)
out = re.sub(r"\{\{HEAD:([^:}]+):(\d+)\}\}", HEAD, out)
out = re.sub(r"\{\{NOW\}\}", NOW, out)
out = re.sub(r"\{\{OLDEST\}\}", OLDEST, out)
left = re.findall(r"\{\{[^}]*\}\}", out.replace("{{WORDS}}", ""))
assert not left, left
words = len(out.replace("{{WORDS}}", "00000").split())
out = out.replace("{{WORDS}}", str(words))
open("result.md", "w", encoding="utf-8").write(out)
print("RESULT assemble: result.md written,", len(out.split()), "words")
