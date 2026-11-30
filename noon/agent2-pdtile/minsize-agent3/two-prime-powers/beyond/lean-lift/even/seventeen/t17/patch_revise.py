s = open('revise.py').read()
def rep(a, b):
    global s
    assert s.count(a) == 1, a[:60]
    s = s.replace(a, b)
rep(r"""NOT read: T14\'s Statement N12⁺; the part "More exactly" of T12\'s Lemma N12; T14\'s Remark N14′ beyond its head;""",
    r"""Read last, for the third referee\'s (a): the statement of T14\'s Statement N12⁺ and lines 111 to 121 of T12 (the whole statement of Lemma N12 with its added sentences, each line cut after 1600 characters by my listing). NOT read: T14\'s Remark N14′ beyond its head; the proofs of Lemma N12 and of Statement N12⁺;""")
rep(r"""The referees\' statements that I did not take (the row (11,5,1) exactly 13748; the values 924, 928, 930, 932; the numbers with Remark N14′) may well be true: I did not check them.""",
    r"""Part (a) of Remark S17′ (13748 exact for (11,5,1)) was checked and written last, in a few minutes, and leans on T14\'s Statement N12⁺ and on sentences of T12\'s Lemma N12 of which I read the statements only. The referees\' statements that I did not take (the values 924, 928, 930, 932; the numbers with Remark N14′) may well be true: I did not check them.""")
rep(r"""Remark S17′: the largest row of the other first splits can read 15280);""", r"""Remark S17′: the largest row of the other first splits can read 15280, and the 3-split (11,5,1) has exactly 13748);""")
rep(r"""`named17r.py` with `named17r.out`, `tables17r.py` with `tables17r.out`,""", r"""`named17r.py` with `named17r.out`, `tables17r.py` with `tables17r.out`, `test17s.py` with `runs-lay-81.out` (one run of 150 seconds, started after the chains, alone),""")
rep(r"""for ph, txt in (('RRUN', '\n'.join(rrun)),""", r"""for ph, txt in (('RLAY', open('runs-lay-81.out').read().strip()[:600]), ('RRUN', '\n'.join(rrun)),""")
open('revise.py', 'w').write(s)
a = open('add-1.md').read()
old = 'it rests on the part "More exactly" of Lemma N12, which I have not read'
assert a.count(old) == 1
a = a.replace(old, 'it rests on the exactness sentences of Lemma N12, which I read only after this remark was written and did not work through')
open('add-1.md', 'w').write(a)
b = open('add-3.md').read()
old = '**The runs after the reports** (first lines of the outputs `runr-*.out`, by command; no assertion failed in any):'
assert b.count(old) == 1
b = b.replace(old, '**The run `lay`** (`test17s.py`, for part (a) of Remark S17′: the family of Theorem 2 reduced modulo 85085, its residues modulo 3 laid anew as (11,5,1) or as (13,3,1): at random, inside T_5 ∩ T_7, or with the four single elements of 5 in the class of five; asserted beside everything else: at most 13748 for (11,5,1), at most 13688 with the single elements of 5 in the class of five; its first line, by command):\n\n```\nRLAY\n```\n\n' + old)
open('add-3.md', 'w').write(b)
print('patched')
