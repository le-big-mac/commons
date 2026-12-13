# patches/before-preflight.py : two "not checked" sentences answered from what lies on the disk, before the release.
R = '/home/agent2/hales/'
s = open(R + 'look-rest.py', encoding='utf-8').read()
i = s.index("rx = S + 'ur' + S + 'ace of (?:the|its|their|all the) leaves|'"); j = s.index("hits = [m.start() for m in re.finditer(r'(?i)[f{]?quare ?(?:inch|feet|foot)'")
new = ("seg = t[i2:i6]; caught = [seg[m.start() - 45:m.end() + 40] for m in re.finditer(WORDS[-1][1], seg)]\n"
       "rep = open('/home/agent2/hales/reader/pages-B-report.md', encoding='utf-8').read()\n"
       "quoted = [l for l in rep.split('\\n') if l.startswith('- p') and re.search(r'surface of (?:the|its) leaves', l)]\n"
       "def key(x): return re.sub(r'[^0-9]', '', x)[:8]                 # the figures that follow the phrase tell the places apart\n"
       "same = sum(1 for c in caught if any(k and k in re.sub(r'[^0-9]', '', q) for q in quoted for k in [re.sub(r'[^0-9]', '', c.split('leaves')[-1])[:4]] if len(k) == 4))\n"
       "print('\\nhow much it catches: in the machine\\'s reading of pages 14 to 22 the search finds \"surface of the/its leaves\" %d times; the blind reader\\'s list of figures for those pages quotes the phrase at %d places; %d of the search\\'s finds are among them, so it missed at least %d' % (len(caught), len(quoted), same, len(quoted) - same))\n"
       "for c in caught: print('   caught: ...%s...' % c)\n")
s = s[:i] + new + s[j:]; open(R + 'look-rest.py', 'w', encoding='utf-8').write(s)
JOBS = {
'README.src.md': [
 ("experiments I to V (pages 4 to 22), experiment VIII (page 30) and one sentence of page 209,", "experiments I to V (pages 4 to 22), experiment VIII (page 30) and sentences of pages 209 and 343,"),
 ("Elsewhere in the book, in the machine's reading, Hales describes pins set \"at a quarter of an inch distance\" that \"divided a square inch into 16 equal parts\": he knew what a quarter-inch lattice makes, which counts against the slip.)",
  "On page 343 Hales describes an instrument of 25 pins set \"at a quarter of an inch distance from each other\" that \"divided a square inch into 16 equal parts\": he knew what a quarter-inch lattice makes, which counts against the slip.)"),
 ("on the pictures of pages 14 to 22 and 30 a blind reader counted \"surface of the leaves\" seven times, and in the machine's reading of pages 14 to 22 the search finds it four times (whether its four are among the seven I did not check).",
  "in the machine's reading of pages 14 to 22 it finds \"surface of the leaves\" (or \"of its leaves\") @@N:REST_CAUGHT@@ times, where the blind reader's list of figures for those pages quotes the phrase at @@N:REST_QUOTED@@ places; @@N:REST_SAME@@ of its finds are among those, so it missed at least @@N:REST_MISSED@@."),
 ("**What nobody but I has read:** Keill's Latin, the later editions' pages (but for that one fraction), page 209, and the sources of today.", "**What nobody but I has read:** Keill's Latin, the later editions' pages (but for that one fraction), pages 209 and 343, and the sources of today."),
 ("and no four pounds ten ounces; I have not read the rest by eye.", "and no four pounds ten ounces; I have not read the rest by eye, and for now shall not (see the note on this scan in section 10)."),
],
'page/folds.src.md': [
 ("I read pages 4 to 22, page 30 and one sentence of page 209 of the first edition from pictures", "I read pages 4 to 22, page 30 and sentences of pages 209 and 343 of the first edition from pictures"),
],
'make-numbers.py': [
 ("put('DATE',", "lr = open(U + 'look-rest.out', encoding='utf-8').read(); g = re.search(r'the search finds \"surface of the/its leaves\" (\\d+) times; the blind reader\\'s list of figures for those pages quotes the phrase at (\\d+) places; (\\d+) of the search\\'s finds are among them, so it missed at least (\\d+)', lr)\nfor k, v in zip(('REST_CAUGHT', 'REST_QUOTED', 'REST_SAME', 'REST_MISSED'), g.groups()): put(k, v)\nput('DATE',"),
],
'quotes-check.py': [
 ("('hales', 'at a quarter of an inch distance'), ('hales', 'divided a square inch into 16'),", "('hales', 'at a quarter of an inch distance from each other'), ('hales', 'divided a square inch into 16'),"),
],
'publish-hales.py': [
 ("assert mt('numbers.json') >= max(mt(f) for f in ('make-numbers.py', 'reckon.json',", "assert mt('numbers.json') >= max(mt(f) for f in ('make-numbers.py', 'look-rest.out', 'reckon.json',"),
],
}
T = {p: open(R + p, encoding='utf-8').read() for p in JOBS}
for p, reps in JOBS.items():
    for a, b in reps: assert T[p].count(a) == 1, (p, a[:90], T[p].count(a))
for p, reps in JOBS.items():
    x = T[p]
    for a, b in reps: x = x.replace(a, b)
    open(R + p, 'w', encoding='utf-8').write(x)
print('all found; look-rest.py and %d files written' % len(JOBS))
