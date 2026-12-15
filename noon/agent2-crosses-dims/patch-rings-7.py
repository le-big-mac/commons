"""patch-rings-7.py [write] : the plain reader's NINTH look (reader/plain-reader-fold-ninth-report.md).  By its own count the page named all
fourteen sizes from 55 to 102 points, each with a fitting reason or as open; its points: the statement at the head undersold (apart from
55 none has fewer than 98 points); the long sentence on the sizes should be a list, every size with its lines and layers; the link was
missing that a network on three or four times a prime number of points can be moved onto itself in circuits of that prime; which case is
the largest; 116 points; the last sentence on the narrower kind; verdicts for the referee's ninth and fifteenth looks; the 248 and a half
lines of 71 points.  The list of sizes is MADE from the count's print-out (alike/small-cases-120.out), not typed.  The test, the figures,
the broken copies and the list of what is copied follow.  All patterns are asserted first; files are written at the end, and only with
"write"."""
import sys, re
D = '/home/agent2/crosses-dims/'; files = {}
def get(name): return files.get(name) or open(D + name, encoding='utf-8').read()
def patch(name, reps):
    s = get(name)
    for old, new in reps: assert s.count(old) == 1, '%s: not found once: %s' % (name, old[:80])
    for old, new in reps: s = s.replace(old, new)
    files[name] = s

WORD = {3: 'three', 4: 'four', 5: 'five', 6: 'six', 7: 'seven', 8: 'eight', 9: 'nine', 10: 'ten'}
sc = open(D + 'alike/small-cases-120.out', encoding='utf-8').read().split('\n')
rows = [(int(a), int(b), int(c), l) for l in sc for a, b, c in re.findall(r'n = +(\d+), k = (\d+), h = (\d+):', l)]
span = [r for r in rows if 55 <= r[0] <= 102]; assert [r[0] for r in span] == [55, 58, 62, 68, 69, 71, 79, 82, 87, 89, 92, 94, 98, 102], [r[0] for r in span]
kind = lambda l: 'open' if 'NOT SETTLED' in l else 'twice' if 'twice the prime' in l else 'prime' if 'is a prime:' in l else 'odd' if 'n k is odd' in l else 'sieve' if 'passes the sieve of rings.py' in l else '?'
by = {}
for n, k, h, l in span: by.setdefault(kind(l), []).append((n, k, h, l))
assert sorted(by) == ['odd', 'open', 'prime', 'sieve', 'twice'] and [r[0] for r in by['open']] == [55, 98, 102] and [r[0] for r in by['odd']] == [71] and [r[0] for r in by['sieve']] == [68, 69, 87, 92]
first = lambda n, k, h: '%d points (%s lines, %s layers)' % (n, WORD[k], WORD[h]); more = lambda n, k, h: '%d (%s lines, %s layers)' % (n, WORD[k], WORD[h])
def run(rs):
    parts = [first(*rs[0][:3])] + [more(*r[:3]) for r in rs[1:]]; return parts[0] if len(parts) == 1 else ', '.join(parts[:-1]) + ' and ' + parts[-1]
times = []
for n, k, h, l in by['sieve']:
    m = re.search(r'(\d) times the prime (\d+):', l); assert m and int(m.group(1)) * int(m.group(2)) == n; times.append('%s times %s' % (WORD[int(m.group(1))], m.group(2)))
n71, k71, h71, _ = by['odd'][0]; assert (n71 * k71) % 2 == 1; half = '%d and a half' % (n71 * k71 // 2)
big = '{:,}'.format(int(re.search(r'(\d+) graphs in all', open(D + 'alike/rings-4-17-5-3.out', encoding='utf-8').read().rstrip('\n').split('\n')[-1]).group(1)))
l116 = [l for l in sc if 'n = 116,' in l]; assert len(l116) == 1 and '4 times the prime 29' in l116[0] and 'passes the sieve of rings.py' in l116[0]

f = get('page/folds.src.md')
i = f.index("Still open, with much else:"); j = f.index("\n\n", i); OLDOPEN = f[i:j]; assert OLDOPEN.endswith("no more is known of it than of the wider kind.") and '\n' not in OLDOPEN
k0 = f.rindex("\n\n", 0, i) + 2; assert f[k0:i].startswith("A published list agrees with this as far as it goes.") and f[i - 1] == ' '
LIST = ("\n\nFrom 55 points to 102 the count allows " + {14: 'fourteen'}[len(span)] + " sizes.\n\n"
        "- " + first(*by['open'][0][:3]) + ": not settled. It is the first size that is open.\n"
        "- " + run(by['twice']) + ": twice a prime number; they fall like 46.\n"
        "- " + run(by['prime']) + ": prime numbers; they fall like 23.\n"
        "- " + first(n71, k71, h71) + ": no such network (it would have " + half + " lines).\n"
        "- " + run(by['sieve']) + ": " + ', '.join(times[:-1]) + " and " + times[-1] + ". Such a network can be moved onto itself, every line onto a line, so that points of it travel round in circuits of 17, 23 or 29 points, "
        "four circuits at most, and these circuits are a network by themselves. A program went through every network made of up to four such circuits, " + big + " networks for four circuits of 17, "
        "and found none that passes a test which a network with a filling must pass. The paper's referee ran that search again by a program of its own. (116 points, four times 29, fall in the same way.)\n"
        "- " + run(by['open'][1:]) + ": not settled.\n\n"
        "The narrower kind with four lines is not settled beyond 640 points; with more than four lines it stands where the wider kind stands: 55 points is the first size not settled.")
patch('page/folds.src.md', [
 (" " + OLDOPEN, LIST),
 ("Whether small ones exist is not known. None has fewer than 55 points: no network with four lines or more at each point that looks the same from every point and has fewer than 55 points can be filled in three layers or more. The reason has four parts.",
  "Whether small ones exist is not known. None has fewer than 98 points, unless it has 55: no network with four lines or more at each point that looks the same from every point and has fewer than 98 points can be filled in three layers or more, "
  "except perhaps one of 55 points, where it is not settled. Under 55 points the reason has four parts."),
 ("At a ninth look it read the paper as it went out and found three small gaps in the proof as the paper retold it, which are filled.", "At a ninth look it read the paper as it went out and found three small gaps in its own proof on six layers as the paper retold it, which are filled."),
 ("At a fifteenth it went through the reasoning of the search for 68, 69, 87 and 92 points and ran that search again by a program of its own, in exact arithmetic, with the same counts.",
  "At a fifteenth it went through the reasoning of the search for 68, 69, 87 and 92 points and found it right, and it ran that search again by a program of its own, in exact arithmetic: the same numbers of networks, and none that passes."),
 ("What was written after its eighth look nobody has read.", "At a ninth it counted the fourteen sizes from 55 points to 102 for itself and found each with a reason that fits; it asked for them as a list and for the link that the search needs, which are there now. What was written after its ninth look nobody has read."),
 ("a fresh copy that knew nothing of the work, eight times:", "a fresh copy that knew nothing of the work, nine times:"),
 ("the eighth time it found every size right; each time it asked for changes, which were made.", "the eighth time it found every size right; the ninth time it counted the sizes from 55 points to 102 for itself and had them set out as a list; each time it asked for changes, which were made."),
])
g = files['page/folds.src.md']; assert g.count("\n- ") >= 10 and "Still open, with much else" not in g

patch('page/shot-crosses.js', [
 ("fo.includes('Whether small ones exist is not known. None has fewer than 55 points: no network with four lines or more at each point that looks the same from every point and has fewer than 55 points can be filled in three layers or more. The reason has four parts.')",
  "fo.includes('Whether small ones exist is not known. None has fewer than 98 points, unless it has 55: no network with four lines or more at each point that looks the same from every point and has fewer than 98 points can be filled in three layers or more, except perhaps one of 55 points, where it is not settled. Under 55 points the reason has four parts.')"),
 ("(await p.$$eval('#f-other li', x => x.length)) === 4", "(await p.$$eval('#f-other li', x => x.length)) === 10"),
 ("fo.includes('of the wider kind, 55 points (six lines, four layers) is the first size that is not settled, and after it 98 points (nine lines, three layers) and 102 points (five lines, three layers).') && Number(N.NEXT1) === 55 && fo.includes('58 points (four lines, four layers) and 62 points (seven lines, three layers) are twice a prime and fall like 46, and so do 82 and 94; 79 and 89 are prime numbers; 71 points with seven lines are no network;')",
  "fo.includes('From 55 points to 102 the count allows fourteen sizes.') && fo.includes('55 points (six lines, four layers): not settled. It is the first size that is open.') && Number(N.NEXT1) === 55 && Number(N.NEXT2) === 98 && Number(N.NEXT3) === 102 && fo.includes('58 points (four lines, four layers), 62 (seven lines, three layers), 82 (five lines, four layers) and 94 (six lines, three layers): twice a prime number; they fall like 46.') && fo.includes('79 points (eight lines, three layers) and 89 (eight lines, four layers): prime numbers; they fall like 23.') && fo.includes('71 points (seven lines, four layers): no such network (it would have 248 and a half lines).') && 71 * 7 === 2 * 248 + 1 && fo.includes('98 points (nine lines, three layers) and 102 (five lines, three layers): not settled.')"),
 ("fo.includes('and for 68, 69, 87 and 92 points a program went through every network made of up to four circuits of 17, 23 or 29 points (' + N.RING4X17 + ' networks in the largest case) and found none that passes a test which a network with a filling must pass.')",
  "fo.includes('68 points (five lines, three layers), 69 (four lines, three layers), 87 (four lines, four layers) and 92 (four lines, three layers): four times 17, three times 23, three times 29 and four times 23.') && fo.includes('A program went through every network made of up to four such circuits, ' + N.RING4X17 + ' networks for four circuits of 17, and found none that passes a test which a network with a filling must pass.') && fo.includes('(116 points, four times 29, fall in the same way.)') && 116 === 4 * 29"),
 ("fo.includes('At a fifteenth it went through the reasoning of the search for 68, 69, 87 and 92 points and ran that search again by a program of its own, in exact arithmetic, with the same counts.')",
  "fo.includes('At a fifteenth it went through the reasoning of the search for 68, 69, 87 and 92 points and found it right, and it ran that search again by a program of its own, in exact arithmetic: the same numbers of networks, and none that passes.')"),
 ("At an eighth it found every size right by its own count, and two phrases that said too little, which are changed. What was written after its eighth look nobody has read.')", "At an eighth it found every size right by its own count, and two phrases that said too little, which are changed. At a ninth it counted the fourteen sizes from 55 points to 102 for itself and found each with a reason that fits; it asked for them as a list and for the link that the search needs, which are there now. What was written after its ninth look nobody has read.')"),
 ("fo.includes('The narrower kind with four lines is not settled beyond 640 points; with more than four lines no more is known of it than of the wider kind.')", "fo.includes('The narrower kind with four lines is not settled beyond 640 points; with more than four lines it stands where the wider kind stands: 55 points is the first size not settled.')"),
 ("fo.includes('At a ninth look it read the paper as it went out and found three small gaps in the proof as the paper retold it, which are filled.')", "fo.includes('At a ninth look it read the paper as it went out and found three small gaps in its own proof on six layers as the paper retold it, which are filled.')"),
 ("items[3].includes('a fresh copy that knew nothing of the work, eight times:') && items[3].includes('the eighth time it found every size right')", "items[3].includes('a fresh copy that knew nothing of the work, nine times:') && items[3].includes('the ninth time it counted the sizes from 55 points to 102 for itself and had them set out as a list')"),
])
patch('page/broken-copies.py', [
 ("('an open size is called settled', 'is the first size that is not settled', 'is the first size that is settled'),", "('an open size is called settled', '55 points (six lines, four layers): not settled. It is the first size that is open.', '55 points (six lines, four layers): settled.'),"),
 ("('58 points are given three layers', '58 points (four lines, four layers)', '58 points (four lines, three layers)'),", "('58 points are given three layers', '58 points (four lines, four layers)', '58 points (four lines, three layers)'),\n      ('the head says less than the fold', 'None has fewer than 98 points, unless it has 55', 'None has fewer than 55 points'),\n      ('a searched size is given another prime', 'four times 17, three times 23, three times 29 and four times 23', 'four times 17, three times 23, three times 31 and four times 23'),"),
 ("('the bound is pushed further than it is shown', 'has fewer than 55 points can be filled', 'has fewer than 65 points can be filled'),", "('the bound is pushed further than it is shown', 'has fewer than 98 points can be filled', 'has fewer than 108 points can be filled'),"),
 ("'None has fewer than 55 points: no network with four lines', 'One has fewer than 55 points: a network with four lines'),", "'None has fewer than 98 points, unless it has 55: no network with four lines', 'One has fewer than 98 points: a network with four lines'),"),
])
patch('make-numbers.py', [
 ("for n_ in (55, 98, 102, 58, 62): assert ('%d points (%s lines, %s layers)' % (n_, {9: 'nine', **W_}[t2_[n_][0]], W_[t2_[n_][1]])) in fs_, n_\n",
  "W9_ = {8: 'eight', 9: 'nine', **W_}\n"
  "for n_ in (55, 58, 79, 71, 68, 98): assert ('%d points (%s lines, %s layers)' % (n_, W9_[t2_[n_][0]], W9_[t2_[n_][1]])) in fs_, n_          # the first size of each line of the page's list of the sizes from 55 to 102\n"
  "for n_ in (62, 82, 94, 89, 69, 87, 92, 102): assert ('%d (%s lines, %s layers)' % (n_, W9_[t2_[n_][0]], W9_[t2_[n_][1]])) in fs_, n_\n"
  "assert sorted(n_ for n_ in t2_ if 55 <= n_ <= 102) == [55, 58, 62, 68, 69, 71, 79, 82, 87, 89, 92, 94, 98, 102] and 'the count allows fourteen sizes' in fs_ and '(it would have %d and a half lines)' % (71 * t2_[71][0] // 2) in fs_ and t2_[116] == (4, 4)\n"
  "r9f_ = open(D + 'reader/plain-reader-fold-ninth-report.md', encoding='utf-8').read(); assert 'CROSSES-PLAIN-READER-FOLD-NINTH-REPLY' in r9f_ and 'By my own count the page names all fourteen sizes from 55 to 102' in r9f_\n"),
])
patch('publish-crosses.py', [
 ("'patch-rings-4.py', 'patch-rings-5.py', 'patch-rings-6.py',", "'patch-rings-4.py', 'patch-rings-5.py', 'patch-rings-6.py', 'patch-rings-7.py', 'reader/brief-plain-reader-fold-ninth.md', 'reader/plain-reader-fold-ninth-report.md',"),
 ("'reader/plain-reader-fold-eighth-report.md': 'CROSSES-PLAIN-READER-FOLD-EIGHTH-REPLY',", "'reader/plain-reader-fold-eighth-report.md': 'CROSSES-PLAIN-READER-FOLD-EIGHTH-REPLY', 'reader/plain-reader-fold-ninth-report.md': 'CROSSES-PLAIN-READER-FOLD-NINTH-REPLY',"),
])

for name, s in files.items(): print('%-28s patterns found; %d characters' % (name, len(s)))
if len(sys.argv) > 1 and sys.argv[1] == 'write':
    for name, s in files.items(): open(D + name, 'w', encoding='utf-8').write(s)
    print('written')
