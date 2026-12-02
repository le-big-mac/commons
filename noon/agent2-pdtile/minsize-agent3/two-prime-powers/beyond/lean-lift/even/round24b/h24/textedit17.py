FILES = {}
cur = None
def load(f):
    global cur
    cur = f
    if f not in FILES: FILES[f] = open(f).read()
def rep(a, b, cnt=1):
    assert FILES[cur].count(a) == cnt, (cur, a[:80], FILES[cur].count(a)); FILES[cur] = FILES[cur].replace(a, b)
load('summary.py')
rep("            tot += int(m.group(4)); fams.add(m.group(1)); mods.add(int(m.group(2)))\n", "            tot += int(m.group(4)); fams.add(m.group(1)); mods.add(int(m.group(2))); filemod[f] = int(m.group(2))\n")
rep("allrun = (0, 0)\n", "allrun = (0, 0); filemod = {}\n")
rep("assert perfile[t175[0]] == 17432 and perfile[t275[0]] == 15392, (perfile[t175[0]], perfile[t275[0]])\n",
    "assert perfile[t175[0]] == 17432 and perfile[t275[0]] == 15392, (perfile[t175[0]], perfile[t275[0]])\nassert len(filemod) == len(files)\nfor f in files:                                   # Statement 6 (e), held against every run\n    if filemod[f] % 11: assert perfile.get(f, 0) <= 17432, (f, perfile.get(f))\n    if filemod[f] % 7: assert perfile.get(f, 0) <= 15392, (f, perfile.get(f))\nno11 = sum(1 for f in files if filemod[f] % 11); no7 = sum(1 for f in files if filemod[f] % 7)\n")
rep("the largest |N′| of the run on Z_175 is 17432 and of the run on Z_275 is 15392; nothing that is not heavy has more than 17440.')", "the largest |N′| of the run on Z_175 is 17432 and of the run on Z_275 is 15392; in the %d runs on moduli prime to 11 nothing that is not heavy has more than 17432, in the %d on a modulus prime to 7 not more than 15392 (Statement 6 (e)); nothing that is not heavy has more than 17440.' % (no11, no7))")
for f, t in FILES.items(): open(f, 'w').write(t)
print('text edits 17 made in %d files' % len(FILES))
