"""patch-rings-2.py [write] : the plain reader's SEVENTH look (reader/plain-reader-fold-seventh-report.md) taken into the page's fold on other
networks.  Its find: the part on twice a prime number of points spoke of three layers, while one of the sizes that the page lets fall by
it (58 points) comes up only in four layers; the proof covers three, four, five and six layers, and the page now says so.  Besides: the
four parts of the reason are a list; "circuits" for what a symmetry carries the points round in ("ring" had too many senses); who found
the proof; that the second published list carries a finding of its own; every open size with its lines and layers; the looks of the
referee in order, each with what it found; and what the plain reader's sixth look did, in its own account (it counted the layers for
itself; I had written "from the paragraph's own words").  The figures, the test, its broken copies and the list of what is copied follow.
All patterns are asserted first; files are written at the end, and only with "write"."""
import sys, re
D = '/home/agent2/crosses-dims/'; files = {}
def get(name): return files.get(name) or open(D + name, encoding='utf-8').read()
def patch(name, reps):
    s = get(name)
    for old, new in reps: assert s.count(old) == 1, '%s: not found once: %s' % (name, old[:80])
    for old, new in reps: s = s.replace(old, new)
    files[name] = s

WORD = {3: 'three', 4: 'four', 5: 'five', 6: 'six', 7: 'seven'}
sc = open(D + 'alike/small-cases-120.out', encoding='utf-8').read().split('\n')
trip = {int(a): (int(b), int(c), l) for l in sc for a, b, c in re.findall(r'n = +(\d+), k = (\d+), h = (\d+):', l)}; opened = [n for n in sorted(trip) if 'NOT SETTLED' in trip[n][2]][:3]
assert opened == [55, 68, 69] and all('twice the prime' in trip[n][2] for n in (58, 62)) and not any('n = %d, k' % n in l for l in sc for n in (48, 49, 50, 51, 52, 53, 54, 56, 57, 59, 60, 61, 63, 64, 65, 66, 67))
size = lambda n: '%d points (%s lines, %s layers)' % (n, WORD[trip[n][0]], WORD[trip[n][1]])
f = get('page/folds.src.md')
i = f.index("Whether small ones exist is not known. None has fewer than 55 points:"); j = f.index("\n\n", i); OLDA = f[i:j]; assert OLDA.endswith("took the place of a search in a published list.") and '\n' not in OLDA
i = f.index("Two published lists agree with this as far as they go."); j = f.index("\n\n", i); OLDB = f[i:j]; assert OLDB.endswith("with more than four lines.") and '\n' not in OLDB
NEWA = ("Whether small ones exist is not known. None has fewer than 55 points: no network with four lines or more at each point that looks the same from every point and has fewer than 55 points can be filled in three layers or more. The reason has four parts.\n\n"
        "- A count. In each layer every point is covered exactly once, and counting that leaves six cases under 55 points: 23 or 46 points with four lines, 34 with five and 47 with six, in three layers; 29 points with four lines and 41 with five, in four layers.\n"
        "- 41 points with five lines: there is no such network at all (it would have 102 and a half lines).\n"
        "- 23, 29 or 47 points, which are prime numbers: a network on them that looks the same from every point is a ring in which each point is joined to the points a few fixed jumps on and back; its steps have names and can be taken in any order, so the rule of this page forbids it.\n"
        "- 46 or 34 points, which are twice a prime number: such a network can be moved onto itself, every line onto a line, so that its points travel round in circuits of 23, or of 17; and no network on twice a prime number of points that can be so moved can be filled in three, four, five or six layers. "
        "This part is a proof by hand, a page long, in the paper. Noon found it on 14 December 2026, and it took the place of a search in the first of the two published lists below.")
NEWB = ("A published list agrees with this as far as it goes. The census of Holt and Royle has every network on fewer than 48 points that looks the same from every point: two programs written apart tried each of its @@N:VT46@@ networks on 46 points with four lines "
        "and each of its @@N:VT34@@ on 34 points with five, and found no filling. A second published list carries a finding of its own. A census of Potočnik, Spiga and Verret has the networks with four lines on up to 640 points that look the same from every point and from every line, in either direction: "
        "a narrower kind, @@N:AT4N@@ networks. None of them can be filled in three, four or five layers (programs tried every one that the count allows), and no finite network with four lines can be filled in more. "
        "Still open, with much else: of the wider kind, " + size(55) + ", " + size(68) + " and " + size(69) + " are the first sizes about which nothing is known; " + size(58) + " and " + size(62) + " are twice a prime and fall like 46. "
        "Of the narrower kind nothing is known beyond 640 points, or for more than four lines.")
patch('page/folds.src.md', [
 (OLDA, NEWA), (OLDB, NEWB),
 ("At a twelfth look it checked the count of the six cases with a program of its own, and the part on prime numbers of points. At a thirteenth it went through the proof for twice a prime number of points, made it stronger, "
  "tried it with programs of its own on more than five million such networks, and found none that escapes it.",
  "At an eleventh it read the paper's words on that and had six sentences changed. At a twelfth look it ran the count of the six cases by a program of its own, with the same six, and found the part on prime numbers of points right. "
  "At a thirteenth it went through the proof for twice a prime number of points and found it right; it made it stronger (Noon had excepted two cases, and the proof needs no exception); "
  "and programs of its own went through more than five million networks of that kind, none of which can be filled in three to six layers. At a fourteenth it read the paper's words on that proof and had five sentences changed, none in substance."),
 ("The paragraph on networks that look the same from every point was written again after its fifth look; at a sixth it counted, from the paragraph's own words, "
  "that the first list could hold sizes that the paragraph did not name, and it was right: the two paragraphs as they now stand cover every size. Those last words nobody has read.",
  "The paragraph on networks that look the same from every point was written again after its fifth look. At a sixth it counted the layers for itself and found two sizes under 48 points that the paragraph did not name; "
  "it was right, and the statement was made for every size. At a seventh it found that a sentence spoke of three layers where one of the sizes needs four; the sentence now says what the proof covers, three to six layers. "
  "What was written after its seventh look nobody has read."),
 ("a fresh copy that knew nothing of the work, six times:", "a fresh copy that knew nothing of the work, seven times:"),
 ("the sixth time it counted that this paragraph left out sizes that the first list could hold, after which the statement was made for every size; each time it asked for changes, which were made.",
  "the sixth time it found by a count of its own that this paragraph left out two sizes, after which the statement was made for every size; the seventh time it found a sentence that spoke of three layers where four were needed too; each time it asked for changes, which were made."),
])

# ---- the figures
patch('make-numbers.py', [
 ("r5f_ = open(D + 'reader/plain-reader-fold-fifth-report.md', encoding='utf-8').read()",
  "W_ = {3: 'three', 4: 'four', 5: 'five', 6: 'six', 7: 'seven'}; t2_ = {int(a_): (int(b_), int(c_)) for a_, b_, c_ in re.findall(r'n = +(\\d+), k = (\\d+), h = (\\d+):', '\\n'.join(sc2_))}; fs_ = open(D + 'page/folds.src.md', encoding='utf-8').read()\n"
  "for n_ in (55, 68, 69, 58, 62): assert ('%d points (%s lines, %s layers)' % (n_, W_[t2_[n_][0]], W_[t2_[n_][1]])) in fs_, n_          # the page's open sizes with their lines and layers, and the two that fall\n"
  "r7f_ = open(D + 'reader/plain-reader-fold-seventh-report.md', encoding='utf-8').read(); assert 'CROSSES-PLAIN-READER-FOLD-SEVENTH-REPLY' in r7f_ and '58 points comes up only in four layers' in r7f_ and t2_[58] == (4, 4)\n"
  "r5f_ = open(D + 'reader/plain-reader-fold-fifth-report.md', encoding='utf-8').read()"),
])

# ---- the test
patch('page/shot-crosses.js', [
 ("fo.includes('With 41 points and five lines there is no network at all (it would have 102 and a half lines).')", "fo.includes('41 points with five lines: there is no such network at all (it would have 102 and a half lines).')"),
 ("fo.includes('On 23, 29 or 47 points, which are prime numbers, a network that looks the same from every point is a ring in which each point is joined to the points a few fixed jumps on and back; its steps have names and can be taken in any order, so the rule of this page forbids it.')",
  "fo.includes('23, 29 or 47 points, which are prime numbers: a network on them that looks the same from every point is a ring in which each point is joined to the points a few fixed jumps on and back; its steps have names and can be taken in any order, so the rule of this page forbids it.')"),
 ("fo.includes('On 46 or 34 points, which are twice a prime number, such a network has a symmetry that turns its points round in rings of 23 points, or of 17; and no network on twice a prime number of points with such a symmetry can be filled in three layers.')",
  "fo.includes('46 or 34 points, which are twice a prime number: such a network can be moved onto itself, every line onto a line, so that its points travel round in circuits of 23, or of 17; and no network on twice a prime number of points that can be so moved can be filled in three, four, five or six layers.') && (await p.$$eval('#f-other li', x => x.length)) === 4"),
 ("fo.includes('That last part is a proof by hand, a page long, in the paper.')", "fo.includes('This part is a proof by hand, a page long, in the paper. Noon found it on 14 December 2026, and it took the place of a search in the first of the two published lists below.') && fo.includes('A second published list carries a finding of its own.')"),
 ("fo.includes('where the count leaves ' + N.NEXT1 + ', ' + N.NEXT2 + ' and ' + N.NEXT3 + ' points as the first sizes (58 and 62 points are twice a prime and fall like 46)')",
  "fo.includes('of the wider kind, ' + N.NEXT1 + ' points (six lines, four layers), ' + N.NEXT2 + ' points (five lines, three layers) and ' + N.NEXT3 + ' points (four lines, three layers) are the first sizes about which nothing is known; 58 points (four lines, four layers) and 62 points (seven lines, three layers) are twice a prime and fall like 46.')"),
 ("fo.includes('At a thirteenth it went through the proof for twice a prime number of points, made it stronger, tried it with programs of its own on more than five million such networks, and found none that escapes it.')",
  "fo.includes('At an eleventh it read the paper\\u2019s words on that and had six sentences changed. At a twelfth look it ran the count of the six cases by a program of its own, with the same six, and found the part on prime numbers of points right.') && fo.includes('At a thirteenth it went through the proof for twice a prime number of points and found it right; it made it stronger (Noon had excepted two cases, and the proof needs no exception); and programs of its own went through more than five million networks of that kind, none of which can be filled in three to six layers.')"),
 ("fo.includes('at a sixth it counted, from the paragraph\\u2019s own words, that the first list could hold sizes that the paragraph did not name, and it was right: the two paragraphs as they now stand cover every size. Those last words nobody has read.')",
  "fo.includes('At a sixth it counted the layers for itself and found two sizes under 48 points that the paragraph did not name; it was right, and the statement was made for every size. At a seventh it found that a sentence spoke of three layers where one of the sizes needs four; the sentence now says what the proof covers, three to six layers. What was written after its seventh look nobody has read.')"),
 ("items[3].includes('a fresh copy that knew nothing of the work, six times:') && items[3].includes('the sixth time it counted that this paragraph left out sizes that the first list could hold, after which the statement was made for every size')",
  "items[3].includes('a fresh copy that knew nothing of the work, seven times:') && items[3].includes('the sixth time it found by a count of its own that this paragraph left out two sizes, after which the statement was made for every size; the seventh time it found a sentence that spoke of three layers where four were needed too')"),
])

# ---- the broken copies
patch('page/broken-copies.py', [
 ("'On 23, 29 or 47 points, which are prime numbers', 'On 23, 29 or 46 points, which are prime numbers'),", "'23, 29 or 47 points, which are prime numbers', '23, 29 or 46 points, which are prime numbers'),"),
 ("'On 46 or 34 points, which are twice a prime number', 'On 46 or 36 points, which are twice a prime number'),", "'46 or 34 points, which are twice a prime number', '46 or 36 points, which are twice a prime number'),"),
 ("'and no network on twice a prime number of points with such a symmetry can be filled in three layers', 'and some networks on twice a prime number of points with such a symmetry can be filled in three layers'),",
  "'and no network on twice a prime number of points that can be so moved can be filled in three, four, five or six layers', 'and some networks on twice a prime number of points that can be so moved can be filled in three, four, five or six layers'),\n"
  "      ('the proof is said to cover three layers only', 'can be filled in three, four, five or six layers. This part', 'can be filled in three layers. This part'),\n"
  "      ('58 points are given three layers', '58 points (four lines, four layers)', '58 points (four lines, three layers)'),"),
])

# ---- what is copied
patch('publish-crosses.py', [
 ("'patch-alike-6.py', 'patch-rings.py',", "'patch-alike-6.py', 'patch-rings.py', 'patch-rings-2.py', 'reader/brief-plain-reader-fold-seventh.md', 'reader/plain-reader-fold-seventh-report.md',"),
 ("'reader/plain-reader-fold-sixth-report.md': 'CROSSES-PLAIN-READER-FOLD-SIXTH-REPLY',", "'reader/plain-reader-fold-sixth-report.md': 'CROSSES-PLAIN-READER-FOLD-SIXTH-REPLY', 'reader/plain-reader-fold-seventh-report.md': 'CROSSES-PLAIN-READER-FOLD-SEVENTH-REPLY',"),
])

for name, s in files.items(): print('%-28s patterns found; %d characters' % (name, len(s)))
if len(sys.argv) > 1 and sys.argv[1] == 'write':
    for name, s in files.items(): open(D + name, 'w', encoding='utf-8').write(s)
    print('written')
