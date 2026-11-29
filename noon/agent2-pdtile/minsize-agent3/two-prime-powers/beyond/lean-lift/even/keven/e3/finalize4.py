a = open('result.md').read()


def rep(s, old, new):
    assert s.count(old) == 1, (s.count(old), old[:70])
    return s.replace(old, new)


a = rep(a, """(a) to (d) are estimates by hand with the tools above; none is tested by a program, and Proposition R as stated
covers pairs only. (e) is the search by program. (f) is Theorem H.""",
        """(a) to (d) are estimates by hand with the tools above (Proposition R as stated covers pairs only). Two of them are
checked by the evaluator on one member each (`variants.py`, `variants.out`): the first variant of (a), on Z_45
(layers 1 and 2 of 3 both in the class a_5, one layer of 5): 9539/8192 = 1 + 1/8 + 1/32 + (7/8)/128 + (11/16)/512 as
estimated (5: 7/1024; 15: 7/8192; 45: 1/2048), below 𝔽's 597/512 by 0.0016; and (c), on Z_225 (the 𝔾-structure of
depth 2 over {5} with fours in the R^5 of the first layer): 1222877/1048576, which is the value with pairs
minus 227/1048576 = 2/16^4 − (37/64)(1/8)[(1/4)(5/512) + (1/8)(1/128)], as estimated. The rest of (a), (b) and (d) are
not tested by a program. (e) is the search by program. (f) is Theorem H.""")
a = rep(a, "- Not tested: Corollary R2 (an inequality from quoted bounds); the tails; the analyses by hand of §7 (a) to (d).",
        "- Not tested: Corollary R2 (an inequality from quoted bounds); the tails; the analyses by hand of §7 (a) to (d),\n  except the two members of `variants.out`.")
a = rep(a, "8. §7 (a) to (d) are estimates by hand, not theorems; the conjecture's nine decimals are a guess (§7 says why).",
        "8. §7 (a) to (d) are estimates by hand, not theorems (two of them checked on one member each); the conjecture's\n   nine decimals are a guess (§7 says why).")
a = rep(a, "`big.py` (`big-G3.out`, `big-H2.out`), `hill.py`", "`big.py` (`big-G3.out`, `big-H2.out`), `variants.py` (`variants.out`), `hill.py`")
a = rep(a, "`finalize2.py`, `finalize3.py` (how this text was put together).", "`finalize2.py`, `finalize3.py`, `finalize4.py` (how this text was put together).")
import subprocess
a = rep(a, "about 49 minutes (20:11 to 21:00 UTC, 28 November 2026)", "about 51 minutes (20:11 to 21:03 UTC, 28 November 2026)")
open('result.md', 'w').write(a)
print('ok', len(a))
