p = open('part3.md').read()
a = "The named multisets (`named_all.txt`:"
b = "The run of the kind `open` (seed 5, 300 seconds; `test-open-5.out`; added last, for the part of the row that is left): only multisets made to violate (K): T14's tree for the class of fourteen at level 2 or 3 on Z_2835 or Z_8505, the residues modulo 5 and 7 placed as \"best\", \"heavyC\" or at random pair by pair, and then always one element of P or of Q (sometimes of both) redrawn modulo 5 or 7. The same assertions as in the run with seed 4. Its lines (as for seed 4):\n\n```\n@@brief4:test-open-5.out@@\n```\n\nThe named multisets (`named_all.txt`:"
assert a in p; p = p.replace(a, b, 1)
open('part3.md', 'w').write(p)
q = open('part4.md').read()
a = "(5) `test_r14b.py` was changed between its runs, five times in all (the patches are the files `patch_test.py` and `patch_test2.py` to `patch_test5.py`;"
b = "(5) `test_r14b.py` was changed between its runs, six times in all (the patches are the files `patch_test.py` and `patch_test2.py` to `patch_test6.py`; the last one only adds the builder of the kind `open`;"
assert a in q; q = q.replace(a, b, 1)
open('part4.md', 'w').write(q); print('ok')
