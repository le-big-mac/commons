"""one-off edits: rows20.py takes the FIRST table row of each 3-split (the table of Theorem A20; later tables of the text
are tables of tests); test_b16.py gets a planted control that meets five classes modulo 5."""
p = 'rows20.py'; s = open(p).read()
old = "    if len(cells) < 5 or sum(k) != 20: continue\n"
assert s.count(old) == 1
s = s.replace(old, "    if len(cells) < 7 or sum(k) != 20 or k in rows: continue      # the first table only: the table of Theorem A20\n")
open(p, 'w').write(s)
p = 'test_b16.py'; s = open(p).read()
i = s.index("C, n = one(broken=True)")
s = s[:i] + ("# planted control, H broken (the sixteen meet five classes modulo 5): each class of six (2,1,1,1,1), the class of four (0,1,1,1,1)\n"
"cls3 = [0] * 6 + [1] * 6 + [2] * 4; r5 = [0, 0, 1, 2, 3, 4, 0, 0, 1, 2, 3, 4, 1, 2, 3, 4]\n"
"C = [zcnt.crt([a, b], [3, 5]) for a, b in zip(cls3, r5)]; z = zcnt.analyse(C, 15, S)['Z']\n"
"print('planted control, H broken (five classes modulo 5 are met), %s on Z_15: |Z(C)| = %d (1872 + %d)' % (sorted(C), z, z - 1872))\n"
"assert z > 1872\n")
s = s.replace("Control (H broken): the same with a class of eight modulo 5 that is (4,1,1,1,1) modulo 25: the assertion must be able to fail.",
              "Planted control (H broken): sixteen elements that meet five classes modulo 5; there |Z(C)| > 1872: the assertion can fail.")
open(p, 'w').write(s); print('patched')
