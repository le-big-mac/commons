import subprocess
s = open('mkpart3.py').read()
a = "the structures (ii) to (v) in most cases (each replaced by another layout or a random tree in about one case in fourteen)"
assert s.count(a) == 1
s = s.replace(a, "the structures (ii) to (v) in most cases (each drawn afresh from the list of layouts of the run `main` in about one case in fourteen)")
a = "a layout from a list (the heavy one in about half of the cases; others:"
assert s.count(a) == 1
s = s.replace(a, "a layout from a list (the one of (ii) to (v) in four to seven cases of ten, by prime; others:")
a = "…) or a random tree; the single elements apart in half of the cases'"
assert s.count(a) == 1
s = s.replace(a, "…) or, in about one case in eight, a random tree; the single elements apart in half of the cases'")
open('mkpart3.py', 'w').write(s)
c = open('part-c.md').read()
def rep(old, new):
    global c
    assert c.count(old) == 1, old[:40]
    c = c.replace(old, new)
rep("read (33 lines) and used for the cross-check of part 3, if that paragraph is there.", "read (33 lines) and used for the cross-check of part 3.")
rep("No modulus divisible by 121 or 169 was used, so the structures ((1^11); 4) and ((1^13); 2) with outside elements never had a nonempty event at 11 or 13 here (they need a second level): the second values 18 and 4 of (B11), (B13) were tested only as upper bounds, and 4 was not met.",
    "The ten runs made first have no modulus divisible by 121 or 169, so there the structures ((1^11); 4) and ((1^13); 2), which need a second level, never had a nonempty event; one shorter run on such moduli was added (`run-sq-41.out`; part 3 has the values of |N_11| and |N_13| that it met).")
rep("while they ran I started no other Python program. One sentence of the proof of Theorem 2 was repaired with `sed`.",
    "while they ran I started no other Python program; after them the cross-check and the run on moduli with 121 or 169 ran side by side, then the small programs one at a time. Two sentences of part 2 were repaired and two stray lines removed with `sed`. **Slips:** (1) one waiting loop of the shell matched its own command line and would not have ended; I stopped it (it was mine and computed nothing). (2) A listing of my processes, made to see which runs were left, also showed command lines of the other role's jobs; I touched nothing of them.")
rep("`cross15.py` with `cross15.out` (my count against `count14.count`), `mkpart3.py` (writes part 3 from the outputs), `fix1.py`, `fix2.py` (the two repairs of the test program before the runs),",
    "`test15sq.py` (the run on moduli with 121 or 169, through the same `analyse15`), `cross15.py` with `cross15.out` (my count against `count14.count`), `mkpart3.py` (writes part 3 from the outputs), `fix1.py`, `fix2.py` (the two repairs of the test program before the runs), `fix3.py`, `fix4.py` (changes to `mkpart3.py` and to the pieces of this text),")
open('part-c.md', 'w').write(c)
print('ok')
