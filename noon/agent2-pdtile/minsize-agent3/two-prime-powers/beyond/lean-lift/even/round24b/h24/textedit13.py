FILES = {}
cur = None
def load(f):
    global cur
    cur = f
    if f not in FILES: FILES[f] = open(f).read()
def rep(a, b, cnt=1):
    assert FILES[cur].count(a) == cnt, (cur, a[:80], FILES[cur].count(a)); FILES[cur] = FILES[cur].replace(a, b)
load('summary.py')
rep("        m = re.match(r\"   exception (.*): the largest \\|T''\\| met (\\d+) \", line)\n",
    "        m = re.match(r\"   family all: (\\d+) of the (\\d+) structures of the table that are not heavy were built\", line)\n        if m: allrun = (allrun[0] + int(m.group(1)), allrun[1] + int(m.group(2)))\n        m = re.match(r\"   exception (.*): the largest \\|T''\\| met (\\d+) \", line)\n")
rep("mix = defaultdict(int); met = {}; perfile = {}; fams = set(); mods = set()\n", "mix = defaultdict(int); met = {}; perfile = {}; fams = set(); mods = set(); allrun = (0, 0)\n")
rep("assert sum(bycase.values()) == tot\n", "assert sum(bycase.values()) == tot\nassert allrun[0] == allrun[1] == 661 - 13, allrun          # the family `all` reached every structure that is not heavy\n")
rep("print('The largest |N′| met, by case:", "print('The family `all` built each of the %d structures of the table that are not heavy once (661 less the 13 heavy lists), and for each the program asserted that the level built is the lowest level with a pure signing, that the structure found is the one built with its case, and all clauses of that case.' % allrun[0])\nprint()\nprint('The largest |N′| met, by case:")
for f, t in FILES.items(): open(f, 'w').write(t)
print('text edits 13 made in %d files' % len(FILES))
