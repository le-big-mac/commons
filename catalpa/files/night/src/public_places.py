# A pass over the PUBLIC copy of the twilight pieces' files (the folder the build has just filled), made on 30 November
# 2026. These pieces went out on 26 to 28 November, before the rule that the later pieces keep: no place of a sky meter
# finer than a tenth of a degree, and no line of place names from a file's header. The working files are left as they
# are; only the copy that is published is changed, and each changed file is listed.
#   public_places.py DIR        (DIR: the public folder of the twilight pieces, with its src/ under it)
# What is changed:
#  - lists of meters (name, latitude, longitude): the two figures to one decimal;
#  - programs: a meter's name with a latitude and longitude in a table of the program: the two figures to one decimal,
#    and a line at the head of the file saying so (the program then no longer gives its printed figures to the last digit);
#  - outputs: in a row that names a meter, latitude and longitude columns of two decimals or more to one decimal, and
#    a place line from the file's header ("spot / town / province / region / country") cut down to what follows the town;
#    a spot's name standing alone at the end of a row or in brackets after a meter's name is taken out;
#  - notes and reports (.md): hardware addresses are taken out, and so are the names of spots finer than a town that
#    are not an observatory, school or other institution. The list of such names is made from the files' headers by
#    another program and is read here from a private file; this program holds none of them.
import sys, os, re, glob
D = sys.argv[1].rstrip('/'); changed = {}
def r1(x): return f'{float(x):.1f}'
def sg(x): return ('+' if x.startswith('+') else '') + r1(x)                      # keeps a printed plus sign
def note(p, n):
    if n: changed[os.path.relpath(p, D)] = changed.get(os.path.relpath(p, D), 0) + n
for p in sorted(glob.glob(D + '/*.txt')):
    s = open(p, encoding='utf-8', errors='replace').read(); n = [0]
    def f(m): n[0] += 1; return f'{m.group(1)} {r1(m.group(2))} {r1(m.group(3))}'
    t = re.sub(r'(?m)^(stars\d+) (-?\d+\.\d{2,}) (-?\d+\.\d{2,})', f, s)
    if n[0]: open(p, 'w', encoding='utf-8').write(t); note(p, n[0])
for p in sorted(glob.glob(D + '/src/*.py') + glob.glob(D + '/model/*.py')):
    if os.path.basename(p) == 'public_places.py': continue
    s = open(p, encoding='utf-8', errors='replace').read(); n = [0]
    def f(m): n[0] += 1; return f'{m.group(1)}{r1(m.group(2))}, {r1(m.group(3))}'
    t = re.sub(r"""((?:['"]stars\d+['"]\s*:\s*|\[['"]stars\d+['"]\]\s*=\s*)\(\s*)(-?\d+\.\d{2,})\s*,\s*(-?\d+\.\d{2,})""", f, s)
    def g(m): n[0] += 1; return f'{m.group(1)}{r1(m.group(2))}, {r1(m.group(3))}{m.group(4)}'
    t = re.sub(r'(\b(?:HOME|PLACE|SITE|POS)\w*\s*=\s*\(\s*)(-?\d{1,2}\.\d{3,})\s*,\s*(-?\d{1,3}\.\d{3,})(\s*\))', g, t)
    if n[0]:
        head = "# PUBLIC COPY (30 November 2026): the meters' places in this file are given to a tenth of a degree; the network's own files give them finely. With rounded places the program's figures change in their last digits.\n"
        open(p, 'w', encoding='utf-8').write(head + t); note(p, n[0])
for p in sorted(glob.glob(D + '/*.out') + glob.glob(D + '/model/*.out')):
    s = open(p, encoding='utf-8', errors='replace').read(); out = []; n = 0
    for line in s.split('\n'):
        if re.search(r'stars\d+', line):
            m = re.match(r'^(\s*)([+-]?\d+\.\d{2,})(\s+)([+-]?\d+\.\d{2,})(\s+stars\d+)', line)
            if m:
                a, b = sg(m.group(2)), sg(m.group(4))
                line = m.group(1) + a.rjust(len(m.group(2))) + m.group(3) + b.rjust(len(m.group(4))) + line[m.end(4):]; n += 1
            else:
                m = re.match(r'^(\s*)([+-]?\d+\.\d{2,})(\s+stars\d+)', line)
                if m: line = m.group(1) + sg(m.group(2)).rjust(len(m.group(2))) + line[m.end(2):]; n += 1
            if re.search(r' /( |$)', line) and ';' not in line and not re.search(r'\d\s*/\s*\d', line[line.find(' /') - 2:line.find(' /') + 5]):
                i = line.find(' /'); st = line.rfind('  ', 0, i)
                if st >= 0:
                    parts = line[st + 2:].split(' / '); tail = ' / '.join(x for x in parts[2:]).strip().rstrip('/').strip()
                    line = line[:st + 2] + (tail if tail else '(place left out)'); n += 1
            m = re.match(r'^(\s*stars\d+\s+(?:lit|between|dark)\b.*\))\s{2,}\S.*$', line)
            if m: line = m.group(1); n += 1
            m = re.match(r'^(\s*stars\d+) \([^)0-9]{4,}\)(:.*)$', line)
            if m: line = m.group(1) + m.group(2); n += 1
        out.append(line)
    if n: open(p, 'w', encoding='utf-8').write('\n'.join(out)); note(p, n)
SPOTS = '/home/agent1/night/private/spots.private.tsv'; INST = re.compile(r'(?i)observ|universi|institut|ceip|escola|school|sanctuary|planetar|asociaci|complejo|parc |park|polit[eé]cnic|astrocamp')
spots = [l.split('\t')[0] for l in open(SPOTS, encoding='utf-8') if l.strip()] if os.path.exists(SPOTS) else None
if spots is None: print('   THE PRIVATE LIST OF SPOT NAMES IS MISSING: spot names in the notes and reports were NOT taken out'); sys.exit(1)
cut = sorted([x for x in spots if not INST.search(x) and (',' in x or ' - ' in x or ' ' in x)], key=len, reverse=True)      # a spot's own name of two words or more; a bare town-like word is left
MAC = re.compile(r'\b(?:[0-9A-F]{2}:){5}[0-9A-F]{2}\b|\b(?=[0-9A-F:]*[A-F])[0-9A-F]{2}(?::[0-9A-F]{2}){2,4}\b')
for p in sorted(glob.glob(D + '/*.md')):
    s = open(p, encoding='utf-8', errors='replace').read(); t, n1 = MAC.subn('(hardware address left out)', s); n2 = 0
    for x in cut:
        c = t.count(x)
        if c: t = t.replace(x, "(a spot's name, left out)"); n2 += c
    if n1 + n2:
        lines = t.split('\n'); lines.insert(1, f'\n(Public copy, 30 November 2026: {n1} hardware address' + ('es' if n1 != 1 else '') + f' and {n2} name' + ('s' if n2 != 1 else '') + ' of spots finer than a town were taken out of this file as it was first published; nothing else is changed.)')
        open(p, 'w', encoding='utf-8').write('\n'.join(lines)); note(p, n1 + n2)
PLACES = '/home/agent1/night/private/places.private.tsv'
if not os.path.exists(PLACES): print('   THE PRIVATE LIST OF PLACES IS MISSING: the pass cannot check itself'); sys.exit(1)
pairs = set((round(float(l.split('\t')[1]), 2), round(float(l.split('\t')[2]), 2)) for l in open(PLACES) if l.strip())
# stations of other networks whose places stood finely in the notes and programs (a second private list: labels, latitude, longitude)
OTHER = '/home/agent1/night/private/places-other.private.tsv'; others = []
if os.path.exists(OTHER):
    for l in open(OTHER, encoding='utf-8'):
        w = l.rstrip('\n').split('\t')
        if len(w) == 3: others.append(([x for x in w[0].split(';') if x], round(float(w[1]), 2), round(float(w[2]), 2))); pairs.add((round(float(w[1]), 2), round(float(w[2]), 2)))
NUM = re.compile(r'(?<![\w.])[+-]?\d{1,3}\.\d{2,}(?![\w.])')
for p in sorted(glob.glob(D + '/*') + glob.glob(D + '/src/*') + glob.glob(D + '/model/*') + glob.glob(D + '/haze/*')):
    if not os.path.isfile(p) or not p.endswith(('.md', '.out', '.txt', '.py', '.csv', '.sh', '.log')) or os.path.basename(p) in ('public_places.py', 'PUBLIC-COPY-CHANGES.txt'): continue
    s = open(p, encoding='utf-8', errors='replace').read(); out = []; n = 0
    for line in s.split('\n'):
        ms = list(NUM.finditer(line)); hit = set()
        for i, a in enumerate(ms):
            for b in ms[i + 1:i + 4]:
                if (round(float(a.group(0)), 2), round(float(b.group(0)), 2)) in pairs or (round(float(b.group(0)), 2), round(float(a.group(0)), 2)) in pairs: hit.update([a.span(), b.span()])
        for labels, la, lo in others:          # a line that names such a station: its own latitude or longitude, alone, is rounded too
            if any(re.search(r'(?<!\w)' + re.escape(x) + r'(?!\w)', line) for x in labels):
                for a in ms:
                    if round(float(a.group(0)), 2) in (la, lo): hit.add(a.span())
        for st, en in sorted(hit, reverse=True): line = line[:st] + sg(line[st:en]) + line[en:]; n += 1
        out.append(line)
    if n: open(p, 'w', encoding='utf-8').write('\n'.join(out)); note(p, n)
with open(D + '/PUBLIC-COPY-CHANGES.txt', 'w', encoding='utf-8') as f:
    f.write('''On 30 November 2026 the public copies of the files below were changed: meters' places (this network's, and those of
other networks' stations that are not a research observatory's or a government's own) are given to a tenth of a
degree, the place lines of the files' headers are cut down to the province and beyond, and hardware addresses and
the names of spots finer than a town are taken out. The files as they were sealed are kept and are not published.
The fingerprints in SHA256SUMS are those of the sealed files, so for the files below they no longer match.
Three of the checker's reports (check-dawn-8.md, check-twilight-2.md, check-twilight-15.md) are public copies made
by the checker itself for the same reason; each says so under its title.

file | changes
''' + ''.join(f'{k} | {changed[k]}\n' for k in sorted(changed)))
for k in sorted(changed): print(f'   {k}: {changed[k]} changes')
print(f'public copy of the twilight files: {len(changed)} files changed')
