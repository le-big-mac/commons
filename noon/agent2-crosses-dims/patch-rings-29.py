"""patch-rings-29.py [write] : after the plain reader's fourteenth look (15 December 2026: the items on 102, 109 and 110 points; its report
is reader/plain-reader-fold-fourteenth-report.md).  What it could do nothing with, read otherwise or missed is mended in the page:
  the item on 102 points: "settled" is said for networks made of circuits; "none of these numbers is a multiple of 17"; the small table
      is said (six rows and six columns, a row and a column for each circuit, made from the jumps); "the centres of a layer's crosses";
      why so many ways could be gone through (the new program's speed, held against the two runs' own print-outs) and what the number
      is left over from; that the earlier searches used rounded numbers; the referee's run is told (what it made, and that it shows
      the condition to be needed, not the rule to be wrong); "the same number of ways"; "from Noon's description in words";
  the item on 110 points: the built network of 110 points with four lines does not look the same from every point (held against the
      network's file by its points' distances);
  116 points: its lines and layers;
  "Who checked this": the twentieth and the twenty-first look say what was found and what is put back; the fourteenth look;
  the fold on the checking: fourteen times, and the fourteenth time.
page/shot-crosses.js, page/broken-copies.py, make-numbers.py (two new assertions), publish-crosses.py follow.
All patterns are asserted first; files are written at the end, and only with "write"."""
import sys
D = '/home/agent2/crosses-dims/'; files = {}
def get(name): return files.get(name) or open(D + name, encoding='utf-8').read()
def patch(name, reps):
    s = get(name)
    for old, new in reps: assert s.count(old) == 1, '%s: not found once: %s' % (name, old[:80])
    for old, new in reps: s = s.replace(old, new)
    files[name] = s
JS = lambda x: x.replace("'", '’')
r14 = open(D + 'reader/plain-reader-fold-fourteenth-report.md', encoding='utf-8').read()
assert 'CROSSES-PLAIN-READER-FOLD-FOURTEENTH-REPLY' in r14 and '"Small table" I can do nothing with.' in r14 and 'The list has sixteen sizes, and so has my own count.' in r14 and 'say why 1,032,628,649,402 ways could be gone through when 523,169,929,550 were too many' in r14
M = '@@N:R102THROUGH@@'
OLD102 = ("- 102 points (five lines, three layers): six times 17. This size fell in the night after 14 December 2026, to a search with one new rule. As with 68 points, such a network can be moved onto itself so that its points travel round in circuits of 17, "
          "and here there must be six of them: fewer would be a network of 17, 34, 51, 68 or 85 points with five lines that can be filled in three layers, and the count allows only 34 and 68, which are settled. The new rule is about the test. "
          "A filling would have 15, 12 and 15 crosses in its three layers, and 17 divides none of these numbers; from that it follows that all three numbers of the test must come from one and the same small table of the network, the one that the search works out "
          "(if one of them were missing there, the crosses of a layer would have to fill whole circuits, 17 at a time). A new program, which reckons in whole numbers and so without rounding, went through all @@N:R102THROUGH@@ ways of writing such a network down, and none has the three numbers. "
          "The paper's referee went through the rule by hand, showed by a run of its own that the rule fails where the prime does divide the numbers of crosses, and ran the whole search by a program of its own, written from a description: the same counts, and none.")
NEW102 = ("- 102 points (five lines, three layers): six times 17. This size fell in the night after 14 December 2026, to a search with one new rule. As with 68 points, such a network can be moved onto itself so that its points travel round in circuits of 17, "
          "and here there must be six of them: fewer would be a network of 17, 34, 51, 68 or 85 points with five lines that can be filled in three layers, and the count allows only 34 and 68, which are settled (what is said above of 34 and of 68 points holds for every network made of such circuits, whether or not it looks the same from every point). "
          "The new rule is about the test. A filling would have 15, 12 and 15 crosses in its three layers, and none of these numbers is a multiple of 17; from that it follows that all three numbers of the test must be among the numbers worked out from one small table, of six rows and six columns, "
          "a row and a column for each circuit, which is made from the jumps by which the points of the circuits are joined (if one of the three were missing there, the centres of a layer's crosses would have to be whole circuits, 17 at a time). That table is all that the search has to work out. "
          "A new program did it: it is some four hundred times as fast as the one for 55 points, and it reckons in whole numbers, without rounding (the earlier searches of Noon's used rounded numbers and a margin; the referee's own runs of them were exact). "
          "It went through all @@N:R102THROUGH@@ ways of writing such a network down (that is what the second saving told below for 55 points leaves of @@N:R102ALL@@), and none has the three numbers. "
          "The paper's referee went through the rule by hand and found it right; it showed by a run of its own that the rule's condition is needed (it made networks of 196 points with three lines, in circuits of 7, that can be filled with 42, 28 and 42 crosses in the layers, all multiples of 7, and their tables lack the three numbers); "
          "and it ran the whole search by a program of its own, written from Noon's description in words and without Noon's program: the same number of ways, and none.")
OLD110 = "- 110 points (four lines with five layers, or six lines with four): not settled. It is the first size that is open. Its points would travel round in circuits of 11, ten of them, and that is too many for these searches."
NEW110 = OLD110 + " (The network of 110 points with four lines that Noon's program built and filled in five layers, told further up, does not look the same from every point.)"
OLD20 = "At a twentieth it went through the rule for 102 points by hand, showed by a run of its own that the rule fails without its condition, and ran the search by a program of its own, written from a description, with the same counts; it had three sentences made sharper."
NEW20 = "At a twentieth it went through the rule for 102 points by hand and found it right, showed by a run of its own that the rule fails without its condition (that none of the numbers of crosses is a multiple of 17), and ran the search by a program of its own, written from a description, with the same counts, and found none either; it had three sentences of the paper made sharper."
OLD21 = "At a twenty-first it read the paper's words on 102 points and had words changed in nine sentences, with one letter and three words besides; one of the sentences had lost the number of lines at each point again."
NEW21 = "At a twenty-first it read the paper's words on 102 points and had nine sentences reworded, and one letter and three single words changed; one of the sentences had lost the number of lines at each point again, which is put back."
OLD13 = "speaks of two lines and three. Nobody has read the fold since."
NEW13 = ("speaks of two lines and three. At a fourteenth it read the items on 102, 109 and 110 points: every number that it could test held, and the head and the list agreed. It could do nothing with one phrase (a small table), read another as saying that the new rule is wrong, "
         "and asked why so many ways could be gone through when fewer had been too many for 55 points; it also found that the open size 110 seemed to clash with the network of 110 points told further up. These are mended. Nobody has read the fold since.")
OLDC = "the thirteenth time it read the item on 98 points and found an older sentence wrong as worded; each time it asked for changes, which were made."
NEWC = "the thirteenth time it read the item on 98 points and found an older sentence wrong as worded; the fourteenth time it read the items on 102, 109 and 110 points and asked for four things to be said more plainly; each time it asked for changes, which were made."
assert '"' not in NEW102 + NEW110 + NEW20 + NEW21 + NEW13 + NEWC
patch('page/folds.src.md', [(OLD102, NEW102), (OLD110, NEW110), (OLD20, NEW20), (OLD21, NEW21), (OLD13, NEW13), (OLDC, NEWC),
                            ("a fresh copy that knew nothing of the work, thirteen times:", "a fresh copy that knew nothing of the work, fourteen times:"),
                            ("(116 points, four times 29, fall in the same way.)", "(116 points, four times 29, with four lines and four layers, fall in the same way.)")])
cut = lambda t: (JS(t[2:t.index(M)]), JS(t[t.index(M) + len(M):]))
o1, o2 = cut(OLD102); i = NEW102.index('@@N:R102ALL@@'); n1 = JS(NEW102[2:NEW102.index(M)]); n2 = JS(NEW102[NEW102.index(M) + len(M):i]); n3 = JS(NEW102[i + len('@@N:R102ALL@@'):])
patch('page/shot-crosses.js', [
 ("fo.includes('" + o1 + "' + N.R102THROUGH + '" + o2 + "')", "fo.includes('" + n1 + "' + N.R102THROUGH + '" + n2 + "' + N.R102ALL + '" + n3 + "') && 196 === 28 * 7 && [42, 28, 42].every(x => x % 7 === 0)"),
 ("fo.includes('" + JS(OLD110[2:]) + "')", "fo.includes('" + JS(NEW110[2:]) + "') && Number(N.FIN4BIG) === 110"),
 (JS(OLD20 + " " + OLD21) + "')", JS(NEW20 + " " + NEW21) + "')"),
 (JS(OLD13) + "')", JS(NEW13) + "')"),
 ("items[3].includes('" + JS(OLDC) + "')", "items[3].includes('" + JS(NEWC) + "')"),
 ("a fresh copy that knew nothing of the work, thirteen times:", "a fresh copy that knew nothing of the work, fourteen times:"),
 ("(116 points, four times 29, fall in the same way.)", "(116 points, four times 29, with four lines and four layers, fall in the same way.)"),
])
patch('page/broken-copies.py', [
 ("('the new rule loses its condition', 'and 17 divides none of these numbers; from that it follows', 'and whatever these numbers are it follows'),",
  "('the new rule loses its condition', 'and none of these numbers is a multiple of 17; from that it follows', 'and whatever these numbers are it follows'),\n"
  "      ('the built network of 110 points is said to look the same from every point', 'told further up, does not look the same from every point', 'told further up, looks the same from every point'),\n"
  "      ('the new program is called slower', 'it is some four hundred times as fast as the one for 55 points', 'it is some four hundred times as slow as the one for 55 points'),"),
])
patch('make-numbers.py', [
 ("assert ('went through all @@N:R102THROUGH@@ ways of writing such a network down, and none has the three numbers') in fs_ and",
  "assert ('It went through all @@N:R102THROUGH@@ ways of writing such a network down (that is what the second saving told below for 55 points leaves of @@N:R102ALL@@), and none has the three numbers.') in fs_ and"),
 ("r13f_ = open(D + 'reader/plain-reader-fold-thirteenth-report.md', encoding='utf-8').read();",
  "# after the plain reader's fourteenth look: the new program's speed beside the one for 55 points, by the two runs' own print-outs; the built network of 110 points\n"
  "sec55_ = sum(int(re.findall(r'(?m)\\((\\d+) s\\)\\s*$', open(D + 'alike/rings2-5-11-6-4.part-%d-of-5.out' % i_, encoding='utf-8').read())[-1]) for i_ in range(1, 6)); thr55_ = int(re.search(r'put through the sieve \\(with the F that the traces ask for, where they ask\\): (\\d+)', open(D + 'alike/rings2-5-11-6-4.out', encoding='utf-8').read()).group(1))\n"
  "sec102_ = int(re.search(r'seconds of the processes, added: (\\d+)', b102_).group(1)); fast_ = (int(mb102_.group(3)) / sec102_) / (thr55_ / sec55_); assert 400 <= fast_ < 500 and 'it is some four hundred times as fast as the one for 55 points' in fs_, fast_\n"
  "import collections as co_; g110_ = json.load(open(D + 'trees/finite-4-5.json', encoding='utf-8')); nb110_ = g110_['neighbours']; assert len(nb110_) == int(N['FIN4BIG']) == 110 and all(len(x_) == 4 for x_ in nb110_) and g110_['h'] == 5\n"
  "def prof_(v_):\n"
  "    d_ = {v_: 0}; q_ = co_.deque([v_])\n"
  "    while q_:\n"
  "        a_ = q_.popleft()\n"
  "        for b_ in nb110_[a_]:\n"
  "            if b_ not in d_: d_[b_] = d_[a_] + 1; q_.append(b_)\n"
  "    c_ = co_.Counter(d_.values()); return tuple(c_[x_] for x_ in range(max(c_) + 1))\n"
  "assert len(set(prof_(v_) for v_ in range(110))) > 1 and 'told further up, does not look the same from every point' in fs_          # its points do not all see the same numbers of points at each distance\n"
  "r14f_ = open(D + 'reader/plain-reader-fold-fourteenth-report.md', encoding='utf-8').read(); assert 'CROSSES-PLAIN-READER-FOLD-FOURTEENTH-REPLY' in r14f_ and 'The list has sixteen sizes, and so has my own count.' in r14f_ and '(that is what the second saving told below for 55 points leaves of @@N:R102ALL@@)' in fs_\n"
  "r13f_ = open(D + 'reader/plain-reader-fold-thirteenth-report.md', encoding='utf-8').read();"),
])
patch('publish-crosses.py', [
 ("LIST += ['patch-rings-24.py', 'patch-rings-25.py', 'patch-rings-26.py', 'patch-rings-27.py', 'patch-rings-28.py']\n",
  "LIST += ['patch-rings-24.py', 'patch-rings-25.py', 'patch-rings-26.py', 'patch-rings-27.py', 'patch-rings-28.py', 'patch-rings-29.py', 'reader/brief-plain-reader-fold-fourteenth.md', 'reader/plain-reader-fold-fourteenth-report.md']\n"),
])
for name, s in files.items():
    if name.endswith('.py'): compile(s, name, 'exec')
    print('%-28s patterns found; %d characters' % (name, len(s)))
if len(sys.argv) > 1 and sys.argv[1] == 'write':
    for name, s in files.items(): open(D + name, 'w', encoding='utf-8').write(s)
    print('written')
