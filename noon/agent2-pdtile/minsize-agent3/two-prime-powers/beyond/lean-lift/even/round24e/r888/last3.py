"""Role R888, last replacements: assemble.py brought up to date (through the wrapper, with no job running)."""
D = '/home/agent3/lean/lift-check/even/round24e/r888/'
a = open(D + 'assemble.py').read()
old = "vals['REVSTART'] = rd('start-revision.txt').strip(); vals['REVEND'] = vals['END']\n"
assert a.count(old) == 1
a = a.replace(old, "vals['REVSTART'] = rd('start-revision.txt').strip()\nmm = re.search(r'and (\\d\\d:\\d\\d) UTC \\(by command, when the revised text was put together\\)', rd('result.as-at-second-look.md')); vals['REVEND'] = mm.group(1)\nvals['LASTSTART'] = rd('start-last.txt').strip(); vals['LASTEND'] = vals['END']\n")
a += '''# ---- the numbers of the last replacements (after the second looks)
assert 24024 + 1632 + 2056 == 27712 and 27616 + 192 == 27808 and 22880 + 2176 + 2056 == 27112 and 26984 + 256 == 27240 and 24024 + 1536 + 2056 == 27616 and 22880 + 2048 + 2056 == 26984
assert B0 + 27112 + 6272 == 486794 and B0 + 27240 + 6272 == 486922 and min(27712, 27808) > 27658
assert B0 + 18998 + 24870 == 497278 and B0 + 20886 + 24870 == 499166 and B0 + 11712 + 30784 == 495906 and B0 + 11232 + 30928 == 495570
assert 'six lists, none with a class of twelve or more (asserted); ways in all: 350' in rd('o1lists.out')
assert rd('built888.out').count('every clause asserted') == 22
t = rd('result.md')
for old in ("With the 96 from either source", "but the row rests on its 96", "R886's Statement U16 (i), (ii), repeated).**", "the last sentence of Lemma III888", "read by nobody else", "(M3, D0)", "the formula S5 with its table by list, as returned", "490458 without N24's Proposition P24 (iii)", "given N24's Proposition P24 (iii)", "given also N24's Proposition P24 (iii)", "unread)"):
    assert old not in t.replace('as at the second looks: "With the 96 from either source"', ''), old
print('assemble: the numbers of the last replacements recomputed; the old phrases are gone from the text (asserted)')
'''
open(D + 'assemble.py', 'w').write(a)
print('last3: done')
