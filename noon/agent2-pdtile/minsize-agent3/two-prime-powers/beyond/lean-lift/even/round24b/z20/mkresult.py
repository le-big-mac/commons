"""Z20: puts the text together (part01.md, part2.md, part37.md), makes the last replacements in it (each must match once),
and copies the numbers of the tests from the output files into it (compact forms of their lines), so that no count is typed.
Writes result.md."""
import re, ast
def rd(p): return open(p, encoding='utf-8').read()
text = rd('part01.md') + rd('part2.md') + rd('part37.md')
REPL = [
 ("If Y_5(C) ≠ ∅, then some class, K_3 say, has at least eight elements and holds four elements of D and four of D′, and K_1, K_2 hold one element of each (so D and D′ have six elements each, all in C). If moreover C has twenty elements, then",
  "If Y_5(C) ≠ ∅, then B has two classes D, D′ of more than four elements, and some class of C, K_3 say, holds at least four elements of D and at least four of D′, so it has at least eight elements. If moreover C has twenty elements, then K_3 holds exactly four elements of each and K_1, K_2 one of each (so D and D′ have six elements each, all in C), and"),
 ("(for instance on a modulus 3^a·5^b, or when C misses a class at the one level of 7 and of 11 where it has more than six elements in a class modulo the level below, as the class of twenty of the record does)",
  "(for instance on a modulus 3^a·5^b; or for the class of twenty of the brief's record, by the brief's description of it: see the proof)"),
 ("with |Y_E(C)| ≤ 2 and |Y_5(C)| ≤ 72 as in Proposition 4 (72 if each of F, F′ lies in a class of six, at most 32 otherwise)",
  "with |Y_E(C)| ≤ 2, and with |Y_5(C)| ≤ 72 if each of F, F′ lies in one class of six and |Y_5(C)| ≤ 32 otherwise (Proposition 4)"),
 ("(b) The record's class of twenty (the planner's `climb25.py`: the residues modulo 81 of (a) with residues modulo 5 only), with the residues modulo 7 of (a), on Z_2835:",
  "(b) The record's class of twenty (the planner's `climb25.py`: the residues modulo 81 of (a) with residues modulo 5 only), with the residues modulo 7 of (a): @@B31778@@ on Z_2835:"),
 ("Two runs did stop on an error of the test program itself, not of a statement (part 7).",
  "Two runs stopped on an error of the test program itself, not of a statement, and one control was built wrongly (part 7)."),
 ("- **Errors of test programs, none of a statement:** the first run of `test_b.py` stopped on a key error of the program (the row was looked up by an unsorted list of sizes); mended and run again.",
  "- **Errors of test programs, none of a statement:** the first run of `test_b.py` stopped on a key error of the program (the row was looked up by an unsorted list of sizes); the first run of `rows20.py` stopped on its own assertion, because it had read the later tables of T20's text (tables of tests) over the table of Theorem A20; both mended and run again. The first control of `test_b16.py` (a class of eight modulo 5) did not break the assertion: a control built wrongly, not a finding; it is replaced by a planted one that does."),
 ("Whether the two signings of Fact 8 (a) (eight for B, with opposite signs on the two pairs) can be had without losing more in S and N′(B) I did not count; by hand the placement of the pairs modulo 7 that keeps S (P and P′ congruent modulo 7) leaves the class of twenty without one class modulo 7, and then the two signings are gone.",
  "Whether the two signings of Fact 8 (a) (eight for B, with opposite signs on the two pairs) can be had in a multiset of twenty-four elements without losing more in S and N′(B) I did not count and did not work out; in the record's own structure modulo 7 they are not there."),
 ("(2) To see whether that name was a standard module I ran one line of Python without the wrapper `cap2g.sh` (a print of two values, no computation); and one later command held an empty Python call without the wrapper, which did nothing. Every other run went through the wrapper.",
  "(2) To see whether that name was a standard module I ran one line of Python without the wrapper `cap2g.sh` (a print of two values, no computation); and one later command held an empty Python call without the wrapper, which did nothing. Every other run went through the wrapper. (3) One of my programs (`mkresult.py`, which puts this text together) was changed with the editor, to add replacements; the text itself was written by shell commands and put together by that program. (4) Three short programs (`patch_b2.py`, `patch_builds.py`, `patch3.py`) changed test programs after their first runs; each says in its head what it changes; every output shown is of the program as it stands."),
 ("27232 + 1440 for Fact 8 (d), the 1440 with the least witness divisor 225 = 3^2·5^2; 32256 for the record of twenty.",
  "27232 + 1440 for Fact 8 (d), the 1440 with the least witness divisor 225 = 3^2·5^2; 32256 for the record of twenty.\n\n**Two more built multisets under (H)** (`more.py`; my counter only): the pattern of Proposition 4 laid on a 3-tree of the first splits (10,6,4) and (12,4,4), with m(F)·m(F′) = 4·6; the values were written into the program before the run (the tree's value + 48). Output (`more.out`):\n\n@@FILE:more.out@@"),
 ("(32872 is below the 33240 of the brief's paragraph \"by hand, at today's count\", and above its 32319.)",
  "(32872 is below the 33240 of the brief's paragraph \"by hand, at today's count\", and above its 32319; the rows above 32319 are (16,2,2), (10,6,4) and (12,4,4). I did not check the planner's two thresholds.)"),
 ("These probe Lemma C from the tree's own value and from multisets with many signings in N′(C); they are not built to reach 4968 (R1064's 828 is not attained on twenty elements by its own word), and the test is weak where Z(C) does not meet N′(C).",
  "These probe the numbers from the tree's own value and from multisets with many signings in N′(C); they are not built to reach 4968 (R1064's 828 is not attained on twenty elements by its own word). **In none of the drawn multisets did Z(C) meet N′(C)** (the last number of each line), so the drawn test does not probe the difference between Z_III(C) and R1064's set. One planted case has that difference (`test_c2.py`: a tree signing of sum 6 that is also bad at 91, by a class of eight modulo 13 that is (3,1,1,1,1,1) modulo 7 beside twelve single elements); it shows that Z_III(C) can meet N′(C) for this first split, and it is far from the number too. Output (`test_c2.out`):\n\n@@FILE:test_c2.out@@"),
 ("(X_W ≤ |Z(C)| is R18a's Lemma W22, which I did not open: the brief's table)",
  "(X_W ≤ |Z(C)|: the proof of W18's Remark 13, which I read, does not use the number of elements; the brief's table names R18a's Lemma W22 for it, which I did not open)"),
 ("- At most two of my processes ran at a time; nothing of mine is left running.",
  "- Two listings of folders (`round20/`, `twenty-four/trees-referee/`) showed the names of files that begin with `expect` and `score`; I opened none of them, and I made no recursive search.\n- At most two of my processes ran at a time; nothing of mine is left running."),
 ("Not asserted: the level k of Proposition 4 (that each class of six is (2,1,1,1,1) modulo one 5^k). Output (`test_b-2.out`, `test_b2-3.out`):",
  "Not asserted: the level k of Proposition 4 (that each class of six is (2,1,1,1,1) modulo one 5^k). Output (`test_b-2.out`: its first line, the rows are in the file; `test_b2-3.out`: every line, cut before the multiset at which the largest s_C was met):"),
 ("(3) The first, one-minute trial run of `test_b.py` printed to the screen and not to a file; its counts are not in this text.",
  "(5) The first, one-minute trial run of `test_b.py` printed to the screen and not to a file; its counts are not in this text."),
]
from repl2 import REPL2
REPL += REPL2
REPL.append(("Small walks from one start each: they bound nothing. Output (`walk7-866-1.out`, `walk7-1622-1.out`):",
    "Small walks from one start each: they bound nothing. (The assertion for (16,2,2) is the 31848 of Proposition 5, written before Lemma D; the walk met nothing above 31816, Lemma D's number, as its line shows.) Output (`walk7-866-1.out`, `walk7-1622-1.out`):"))
tc = {m.group(1): int(m.group(2)) for m in re.finditer(r'row (\d+), seed 1: .*?largest \|Z\| (\d+)', rd('test_c.out'))}
assert set(tc) == {'1064', '1244', '1622', '866'} and tc['1622'] <= 32256
REPL.append(("| Lemma C (33058 with T20's column 5568) | |", "| Lemma C (33058 with T20's column 5568) | %d |" % tc['1064']))
REPL.append(("| Lemma 2; R1244: 36·146 | |", "| Lemma 2; R1244: 36·146 | %d |" % tc['1244']))
REPL.append(("| R866's Lemma III866 | 31850 |", "| R866's Lemma III866 | %d |" % max(31850, tc['866'])))
for old, new in REPL:
    assert text.count(old) == 1, old[:60]
    text = text.replace(old, new)
# ---- outputs, compact
b = rd('builds.out')
blocks = re.split(r'\n(?=\w+ on Z_)', b.strip())
lines = []; lists = {}
for blk in blocks:
    m = re.match(r'(\w+) on Z_(\d+): (\[.*?\])', blk); name, n, lst = m.group(1), m.group(2), m.group(3); lists[name] = lst
    d = ast.literal_eval(re.search(r'(\{.*\})', blk).group(1))
    ex = re.search(r'exactn: .*', blk).group(0)
    eq = re.search(r'at every one of the (\d+) divisors: (\w+); \|Z\(C\)\| by exactn: (\d+)', ex)
    exp = re.search(r'expected before the run: \|Z\(C\)\| = (\d+); found (\d+)', blk)
    lines.append("%s, Z_%s: expected before the run %s, found |Z(C)| = %d; Z3 = %d, Z0 = %d; |N'(C)| = %d; by the least witness divisor: %s; exactn: equal sets at each of the %s divisors: %s, |Z(C)| = %s"
                 % (name, n, exp.group(1), d['Z'], d['Z3'], d['Z0'], d['Np'], d['firstwit'], eq.group(1), eq.group(2), eq.group(3)))
assert len(lines) == 6
OUT = {'builds.out': '\n'.join(lines)}
text = text.replace('@@B31778@@', lists['seven31778'])
for name in ('seven31850', 'row1622', 'below'): assert lists[name] in text, name      # the lists typed in Fact 8 are those counted
def tb(p):
    out = []
    for ln in rd(p).strip().split('\n'):
        out.append(ln.split(', at (')[0].strip() if 'row (' in ln else ln.strip())
    return '\n'.join(out)
OUT['test_b-2.out'] = tb('test_b-2.out').split('\n')[0]; OUT['test_b2-3.out'] = tb('test_b2-3.out')
ta = rd('test_a.out').strip().split('\n'); OUT['test_a.out'] = '\n'.join(ta[:5] + ta[5:7])
OUT['test_b16.out'] = rd('test_b16.out').strip(); OUT['more.out'] = rd('more.out').strip(); OUT['test_d.out'] = rd('test_d.out').strip(); OUT['test_c2.out'] = rd('test_c2.out').strip()
OUT['test_c.out'] = rd('test_c.out').strip()
OUT['walk7-866-1.out'] = rd('walk7-866-1.out').strip(); OUT['walk7-1622-1.out'] = rd('walk7-1622-1.out').strip()
it = [ln for ln in rd('iitab.out').strip().split('\n')]
OUT['iitab.out'] = '\n'.join(re.sub(r" \| [^|]*$", "", ln) if ln.startswith('(') and '|' in ln else ln for ln in it)
r20 = rd('rows20.out').strip().split('\n'); OUT['rows20.out'] = '\n'.join(r20[-2:])
for k, v in OUT.items():
    key = '@@FILE:%s@@' % k
    assert text.count(key) == 1, k
    text = text.replace(key, '```\n' + v + '\n```')
assert '@@' not in text
open('result.md', 'w', encoding='utf-8').write(text)
print('result.md written: %d words, %d characters' % (len(text.split()), len(text)))
