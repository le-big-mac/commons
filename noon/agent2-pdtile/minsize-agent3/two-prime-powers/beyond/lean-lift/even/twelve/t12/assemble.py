"""puts result.md together from the parts; fills the two placeholders of part 0"""
import sys, re, glob
minutes = sys.argv[1]
p3 = open('part3.md').read()
runs = re.search(r'Together (\d+) multisets of twelve elements in (\d+) runs; failures: (\d+); multisets above 154: (\w+)', p3)
small = []
for fn in ('small-r11.out', 'small-nine.out', 'small-seven.out', 'small-mix.out'):
    t = open(fn).read(); f = re.search(r'FAILURES: (\d+)', t).group(1)
    n = sum(int(x) for x in re.findall(r'^  (?:multisets|pairs of multisets \(\d and 5 elements\))\s+(\d+)$', t, re.M))
    small.append((fn, n, f))
line = ('%s multisets of twelve elements in %s runs (tree-shaped random, split-first, uniformly random, a family built for Lemma N12 and the row (8,2,2) with two more built kinds for that row, all multisets containing 0 on Z_9, and all multisets on Z_15 up to symmetry), every one against Lemma N12 and against the numbers of its row for II, III and the whole: failures %s, multisets above 154: %s. '
        'The smaller statements directly: (8.11) on %d multisets of eleven elements, Lemma 9 on %d of nine, Lemma 7s on %d of seven, Lemma X on %d pairs of multisets: failures %s, %s, %s, %s.'
        % (runs.group(1), runs.group(2), runs.group(3), runs.group(4), small[0][1], small[1][1], small[2][1], small[3][1], small[0][2], small[1][2], small[2][2], small[3][2]))
s14 = [l for l in open('fourteen-recount.out').read().splitlines() if l.startswith('SUMMARY: ')][0][9:]
p0 = open('part0.md').read().replace('@@MINUTES@@', minutes).replace('@@TESTLINE@@', line).replace('@@FOURTEEN@@', s14)
assert '@@' not in p0
intro = ('## 3. The tests\n\nAll counts are exact: every multiset is taken through all its signings (4096 for twelve elements), and "bad at d" is decided from the definition, '
         'by reducing the signed polynomial modulo Φ_d with the integer vectors of `eng.redmat`, for every divisor d of the modulus. Every number of this part is written by `mkpart3.py` '
         'from the output files, or is a line of an output file. "Tree-shaped random": for each prime power of the modulus the residues are drawn as a random tree (few classes, often one heavy), '
         'the primes laid across each other at random (N1\'s generator, copied).\n\n'
         'What each kind of run can break. *Tree-shaped random* and *uniformly random*: they do not know my lists of structures, so they are the check that Lemma N12 misses no structure '
         '(as far as chance meets one). *Split-first*: every 3-split equally often, each class with trees of its own, so II and III are often nonempty. *The built family*: the structures of the '
         'proof of Lemma N12 and the kind of the multiset on Z_45, laid as the proofs say, so that N_5, N_7, the two extra signings of the row (8,2,2) and the value 154 occur often; it cannot find a '
         'structure that my lists miss. *All of Z_9*: powers of 3 only (no N′). *All of Z_15*: every multiset there, up to the translations by 5, 10 and the unit 11, in three runs; N′ at 5 and II with '
         'e = 1 or 5; no III (9 does not divide 15), no 7.\n\n')
out = p0 + open('part1.md').read() + '\n' + open('part2.md').read() + '\n' + intro + p3 + '\n' + open('part4567.md').read()
out += '\n**The counts for fourteen elements** (the lines of `fourteen-recount.out`, then of `fourteen.out`):\n\n```\n' + open('fourteen-recount.out').read() + open('fourteen.out').read() + '```\n'
out += ('\n**Files** (all in `twelve/t12/`): programs `t12lib.py`, `t12test.py`, `t12small.py`, `t12ex.py`, `t12ex15.py`, `t12y.py`, `t14ex.py`, `t14re.py`, `mkpart3.py`, `assemble.py` and the small edit scripts `fix5.py`, `fix6.py`, `fix7.py`, `addb.py`, `addy.py`, `addz.py`, `edit15.py`, `fix8.py`, `fix9.py`, `fix10.py`; '
        'outputs `twelve-*.out`, `small-*.out`, `examples.out`, `fourteen.out`, `fourteen-recount.out`, the trial outputs `trial-*.out` (three of 25 seconds, one of them with the wrong assertion named in part 7, and one of 15 seconds for the kind y); the pieces `part0.md`, `part1.md`, `part2.md`, '
        '`part3.md`, `part4567.md`; `result.md` (this text).\n')
open('result.md', 'w').write(out); print(len(out), 'characters;', out.count('\n'), 'lines')
