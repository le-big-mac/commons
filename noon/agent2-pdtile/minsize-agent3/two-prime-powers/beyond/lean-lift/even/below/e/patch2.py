"""One-off edit of build_e.py: fill the placeholders line by line; inside a table row a bar of a
quotation gets a backslash. And two trims of text_e.src.md."""
p = "build_e.py"; s = open(p, encoding="utf-8").read()
old = '''out = re.sub(r"\\{\\{f:([A-Za-z0-9_:]+)\\|(.+?)\\}\\}", rf, src)
out = re.sub(r"\\{\\{q:([A-Za-z0-9_]+)\\}\\}", rq, out)
out = re.sub(r"\\{\\{n:([A-Za-z0-9_.]+)\\}\\}", rn, out)'''
new = '''def fill(line):
    row = line.startswith("|")
    esc = (lambda v: v.replace("|", "\\\\|")) if row else (lambda v: v)
    line = re.sub(r"\\{\\{f:([A-Za-z0-9_:]+)\\|(.+?)\\}\\}", lambda m: esc(rf(m)), line)
    line = re.sub(r"\\{\\{q:([A-Za-z0-9_]+)\\}\\}", lambda m: esc(rq(m)), line)
    line = re.sub(r"\\{\\{n:([A-Za-z0-9_.]+)\\}\\}", lambda m: esc(rn(m)), line)
    return line
out = "\\n".join(fill(l) for l in src.split("\\n"))'''
assert s.count(old) == 1, s.count(old)
open(p, "w", encoding="utf-8").write(s.replace(old, new))
p = "text_e.src.md"; s = open(p, encoding="utf-8").read()
old = 'T200 (I°) (a) is stated "{{q:t200_Io_a1}}"; Theorem L'
new = 'T200 (I°) (a) is stated for "{{f:t200_Io_a1|every even m with 26 ≤ m ≤ 200}}"; Theorem L'
assert s.count(old) == 1; s = s.replace(old, new)
old = ' T200: "{{q:t200_limit}}" (R3\'s own lemmas are proved in the text of 28 November, which is named to me.)'
new = ' T200\'s sentence on what nobody traced is quoted in part 3 (d). (R3\'s own lemmas are proved in the text of 28 November, which is named to me.)'
assert s.count(old) == 1; s = s.replace(old, new)
old = '`ctx.py` (searches with the line breaks taken out), `add_cuts.txt`. Every `.err` file is empty.'
new = '`ctx.py` (searches with the line breaks taken out), `add_cuts.txt`, `patch1.py`, `patch2.py` (edits of my own programs, kept). Every `.err` file is empty. In the tables a bar inside a quotation is written with a backslash before it; every "[…]" between two quotations is mine and marks a cut.'
assert s.count(old) == 1; s = s.replace(old, new)
open(p, "w", encoding="utf-8").write(s)
print("RESULT patch2 done")
