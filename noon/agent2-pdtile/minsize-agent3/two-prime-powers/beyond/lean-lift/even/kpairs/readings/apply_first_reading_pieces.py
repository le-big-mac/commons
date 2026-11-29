"""Round K, after the reader's first report: the replacements in the small pieces (the reader's findings by number),
the held pieces on the combination's referee's second look, and one more bracket for section 28 (finding 15)."""
import shutil, os
def sub(path, pairs):
    t = open(path).read()
    for a, b in pairs:
        assert t.count(a) == 1, (path, t.count(a), a[:70])
        t = t.replace(a, b)
    open(path, 'w').write(t)
sub('section-29.draft.md', [   # my own slip in apply_first_reading.py: the line's own words instead of mine
 ("(for p = 5 seventy rows and one-variable facts, for p ≥ 7 a further one-variable fact, by its line).",
  "(by its line: \"for p = 5: the 70 rows (b0) and the one-variable facts (V4); for p ≥ 7 also (V5)\")."),
])
sub('p2given.txt', [   # 8
 ("*Its Lemma J′*: Lemma J with the events of its proof, and Hölder's inequality for six and for seven sequences.",
  "*Its Lemma J′*: \"Lemma J (ii) with the events (F1) to (F4) of its proof, and so all that Lemma J is given; Hölder's inequality for six and for seven sequences; c*_m = P_m(2) for even m, not increasing from m = 4 on\"."),
])
sub('combstatus.txt', [   # 7 (g)
 ("no number differs from its own recomputation in exact fractions (of which the table's ingredients were taken from the programs of the night before)",
  "no number differs from the recomputation in exact fractions that a copy of it made and that it carries on that copy's report (the table's ingredients were taken from the programs of the night before, and four constants from the output of the program of the text on the recursion)"),
])
sub('signs-whose.txt', [   # 7 (h), 3, 21
 ("is mine and adds no argument (two substitutions, and two runs of programs that are not mine).",
  "is mine and adds no argument to the theorems (two substitutions, and runs of two programs: my program of the night before as one of the three instances copied and changed it, and a program of that instance's referee)."),
 ("the recursions of the third text are section 28's role W3's with the part prime to 3 taken out, and for one special first layer of two pairs section 27's role E3 already had, exactly, what the third text proves as inequalities for every first layer of two pairs (found by that text's referee).",
  "the recursions of the text on the recursion are section 28's role W3's with the part prime to 3 taken out, and for one special first layer of two pairs section 27's role E3 already had, exactly for that layer, the mechanism of one proposition of that text and one case of another, where that text has inequalities for every first layer of two pairs (the text as returned said the first itself; which case matches which is its referee's reading)."),
])
sub('signs-status.txt', [   # 13 (e)
 ("a printed number false in its seventh decimal place on which no bound rested",
  "a printed number false in its seventh decimal place, with which no bound changes"),
])
sub('front-row.txt', [   # 13 (f), 13 (g)
 ("(as its referee read it: `combination-pairs.as-refereed.md`; what changed: the `combination-pairs.changes-after-….diff` files; its template and a first sketch are in `kpairs/mine/`)",
  "(as its referee read it: `combination-pairs.as-refereed.md`; as at the second look: `combination-pairs.as-at-second-look.md`; after the second look: `combination-pairs.after-second-look.md`; what changed: the `combination-pairs.changes-after-….diff` files; its template `kpairs/combination-pairs.template.md`; the template's earlier states and a first sketch are in `kpairs/mine/`)"),
 ("scored in `kpairs/score-kpairs.md`, `score-referees-kpairs.md`;",
  "scored in `kpairs/score-kpairs.md`, `score-referees-kpairs.md`, `score-referee-combination.md`;"),
])
sub('clock-addition.txt', [   # 12
 ("one found exactly how much they can add when the number of hours is a power of one prime from 5 on;",
  "one proved that, when the number of hours is a power of one prime from 5 on, they can add no more than arrangements already known come as near to as one likes, and never quite that much;"),
])
sub('clock-open.txt', [   # 17 (offered)
 ("it is now nearly settled, on paper, how fast that share falls in the worst case.",
  "it is now nearly settled, on paper (no person has read the proofs), how fast that share falls in the long run in the worst case."),
])
sub('sec28-notdone.txt', [   # 16 (offered), with 13 (b)
 ("and bounded by 1.009271 in place of a sum of weights;",
  "and bounded by 1.009271 in place of the sum of weights of section 21's first text;"),
])
sub('signs-limits.txt', [   # 21 (offered)
 ("The recursion through a first layer of 3 holds with the values",
  "The recursion through an even first layer of 3 holds with the values"),
])
# 15 (offered): one more bracket in section 28
open('sec28-left.txt', 'w').write(" [Added @@NOW@@ UTC, 29 November: by section 29, 0.0047 are left, and the row of two pairs holds the bound through another number.]\n")
# the held pieces on the second look of the combination's referee
for f in ('combcheck2.txt', 'combstatus2.txt'):
    assert not os.path.exists(f); shutil.copy(os.path.expanduser('~/pq2/rule-drafts/round-K-hold/' + f), f)
sub('combcheck2.txt', [   # 20 (offered)
 ("they are made, and it has not read them as made.",
  "they are made, and it has not read them as made. At this look \"No table program was rerun\"."),
])
sub('build_K.py', [
 ("a = \"or a recursion like role E3's for more first layers than its own.\"\ns = rep(s, a, a + piece('sec28-notdone.txt'))",
  "a = \"or a recursion like role E3's for more first layers than its own.\"\ns = rep(s, a, a + piece('sec28-notdone.txt'))\na = \"what is left between the two ends, 0.0136, lies in what first layers of two pairs can add at the divisors not divisible by 9**\"\ns = rep(s, a, a + piece('sec28-left.txt'))"),
])
print('pieces done')
