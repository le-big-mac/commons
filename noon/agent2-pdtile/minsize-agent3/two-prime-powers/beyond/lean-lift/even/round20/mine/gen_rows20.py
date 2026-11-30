"""agent3, 30 November 2026.  Writes the brief of the second round (four open first splits of twenty) from mine/rows20-template.md:
the list of what is known from the authors' brief, the four rows from T20's table as returned, and the best multisets known from
twenty/shape20-open-rows.out (every number read from those files and asserted to have the expected form)."""
import re
R = '/home/agent3/lean/lift-check/even/round20/'; TW = '/home/agent3/lean/lift-check/even/twenty/'
tpl = open(R + 'mine/rows20-template.md').read(); brief = open(R + 'brief-twenty-COMMON.md').read(); t20 = open(R + 't20/result.as-returned.md').read()
a = brief.index("- **Section 17's three texts**"); b = brief.index('- **Twenty elements: 219190/1048576')
known = brief[a:b].rstrip()
known += "\n- **Twenty elements: 219190/1048576 ≤ β(20)**; of the 1048576 signings 184756 have signs adding up to 0, so the question is whether more than 34434 signings outside \"sum 0\" can be bad. The lower end is a count: ten pairs on Z_2835 with the first split (16, 2, 2), found by searches of mine among multisets of pairs (`twenty/`: the programs, outputs, two sealed sheets and their scores; `twenty/score-anneal20.md` has the best count found for each first split of ten pairs)."
r16 = '''  - **`round20/r16a/result.as-returned.md` ("R16a"): the row (16,2,2).** Its Theorem R20: every multiset with first split (16,2,2) has at most 32328 + |N′(B)| bad signings outside "sum 0" (the cover T ∪ S ∪ W ∪ N′(B) with |T| = 22880, |S| ≤ 544, |W| ≤ 4·(2208 + s_C), s_C ≤ 18); at most 34434 if B is one full group (4,4,4,4,4) at a level of 5, and that occurs; at most 34434 whenever |N′(B)| ≤ 2106, which T20's Lemma N20 gives for every multiset that is not one full group of 5 with five even sizes of at most 8. So, given the two texts, the row (16,2,2) is closed with its exact number; that last line is mine and no referee has read it. Tools of R16a that your row may need: the small facts (O⁺), (★1), (★2); Fact E18⁺ and **Lemma U18** (eighteen elements: a signing of N′ need NOT have a least divisor among the divisors prime to 3 at which it is bad, with a counterexample on Z_5005; what holds instead; |Exc(A)| ≤ 34); Fact E20; Lemma N20h; Lemma I20 (what stands in the place of injectivity); Lemma V18; Lemma W20; Lemma H20 (the trade under (4,4,4,4,4)).
  - **`round20/r16b/result.as-returned.md` ("R16b"): the same row, from the structure of 5.** Lemma F (a group of 5 with at most four elements in each class), Lemma E20, Lemma S20 (S under the structure of 5, by a count that needs no least-divisor lemma), Lemma H20, Theorem R20 (ii) and (v). Its hypothesis (HU), a least-divisor lemma for eighteen elements, is FALSE by R16a's counterexample; what it proves without hypotheses does not use it.'''
for w in ('at most 32328 + |N′(B)| bad signings outside F_0', 'Lemma U18', 'Lemma V18', 'Lemma N20h', 'Fact E18⁺', 'Lemma I20', 'Lemma H20', 'Lemma W20'): assert w in open(R + 'r16a/result.as-returned.md').read(), w
for w in ('Lemma F ', 'Lemma E20', 'Lemma S20', 'Lemma H20', '(HU)'): assert w in open(R + 'r16b/result.as-returned.md').read(), w
shape = open(TW + 'shape20-open-rows.out').read()
blocks = [x for x in re.split(r'(?m)^(?=a20-split-)', shape) if x.strip()]
best = {}
for x in blocks:
    m = re.search(r'first split (\([0-9, ]+\)):\n\s+on Z_2835: (\[[0-9, ]+\])\n\s+bad signings (\d+) of 1048576 \(the line carries (\d+): equal\); by least divisor: (.*)\n\s+tree of classes modulo powers of 3: (.*)\n\s+modulo 5: (\([0-9, ]+\))\n\s+modulo 7: (\([0-9, ]+\))', x)
    assert m and m.group(3) == m.group(4)
    sp = m.group(1).replace(' ', '')
    if sp not in best or int(m.group(3)) > best[sp][1]: best[sp] = (m.group(2), int(m.group(3)), m.group(5).strip(), m.group(6).strip(), m.group(7), m.group(8))
rows = []
for sp, role in (('(10,6,4)', 'r1064'), ('(8,6,6)', 'r866'), ('(12,4,4)', 'r1244'), ('(8,8,4)', 'r884')):
    m = re.search(r'(?m)^\| ' + re.escape(sp) + r' \| (\d+) \| (\d+) \| ([0-9; †]+) \| 2178 \| ([0-9; †]+) \| (\d+) \| \*\*open\*\* \((\d+) above\) \|$', t20); assert m, sp
    E, S2 = int(m.group(1)), int(m.group(2)); III = m.group(3).replace(' †', ''); row = m.group(4).replace(' †', ''); above = int(m.group(6))
    iii_last = int(III.split(';')[-1]); row_last = int(row.split(';')[-1]); assert E + S2 + iii_last + 2178 == row_last and row_last - 34434 == above
    L, cnt, by, tree, c5, c7 = best[sp]; byl = [(int(d), int(c)) for d, c in re.findall(r'(\d+): (\d+)', by)]; assert byl[0] == (1, 184756) and sum(c for d, c in byl) == cnt
    iii_txt = ('%d (by a lemma; %d by the Rules alone)' % (iii_last, int(III.split(';')[0]))) if ';' in III else str(iii_last)
    rows.append('| %s | %d | %d | %s | 2178 | %d | %d | %d (%d bad signings): %s; %s; the tree of its classes modulo 3, 9, 27, 81: %s; classes %s modulo 5 and %s modulo 7 |' % (sp, E, S2, iii_txt, row_last, above, cnt - 184756, cnt, L, ', '.join('%d at %d' % (c, d) for d, c in byl[1:]), tree, c5, c7))
out = tpl.replace('@@KNOWN@@', known).replace('@@R16@@', r16).replace('@@ROWS@@', '\n'.join(rows)); assert '@@' not in out
open(R + 'brief-rows20-COMMON.md', 'w').write(out); print('\n'.join(rows)); print(len(out.split()), 'words')
