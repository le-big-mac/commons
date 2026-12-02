# fix2_verylast.py -- one-off: lk9.py also prints the counts section by section; patch_verylast.py names lk9.out and rewords one "these".
s = open("lk9.py", encoding="utf-8").read()
old = "    for ph in phrases:\n        hits"
assert s.count(old) == 1
new = '''    for ph in ("*The words.*", "*The numbers.*", "refereed no mathematics", "did not referee", "and given the count",
               "a short one on what had changed", "counted again with programs of its own", "On the one line it found:",
               "briefed to assume that my numbers and my one line are wrong", "It refereed my one line"):
        print(f"section {num}: count of [{ph}]: {sec.count(ph)}")
''' + old
open("lk9.py", "w", encoding="utf-8").write(s.replace(old, new))
p = open("patch_verylast.py", encoding="utf-8").read()
def rep(old, new):
    global p
    assert p.count(old) == 1, (p.count(old), old[:70])
    p = p.replace(old, new)
rep("(`note_look.out`, and the counts of my search of the three sections for the labels and for the words of each cell).)\")",
    "(`note_look.out`, and `lk9.out` for the counts, section by section, of the labels and of the words of each cell).)\")")
rep("# ---------------- part 3 ----------------",
    '''rep("is the coordinator's word to me (its message for these last replacements); I did not look it up.",
    "is the coordinator's word to me (its message for the last replacements, before the third look); I did not look it up.")

# ---------------- part 3 ----------------''')
rep("part 6; the headings of this part.\n",
    "part 6; the headings of this part; and in the summary under (1) \\\"these last replacements\\\", which meant the replacements before the third look and now says so.\n")
open("patch_verylast.py", "w", encoding="utf-8").write(p)
print("lk9.py and patch_verylast.py changed")
