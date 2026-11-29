"""One-off: two more corrections of result.md; each old string must occur exactly once."""
s = open("result.md").read()
def rep(old, new):
    global s
    assert s.count(old) == 1, (s.count(old), old[:60])
    s = s.replace(old, new)
rep("no failure of any check; P(E) > 0 at 406, 433 and 93 of them.", "no failure of any check; P(E) > 0 at 406, 433 and 93 of them. (Three side counts of the two runs on Z_15 are equal: 43, 24 and 1,397; in two runs of 20 seconds with the same seeds, `climb-short-71.out`, `climb-short-72.out`, they differ, so I take them for small families that both long runs exhausted; not examined further. No number that I cite depends on them.)")
rep("`climb.py`, `chain2.sh` and `climb-M-SEED.out` (the search)", "`climb.py`, `chain2.sh` and `climb-M-SEED.out` (the search; `climb-short-*.out` are two runs of 20 seconds)")
rep("`sums_e1_copy.py` (e1's program, copied unchanged); `started.txt`, `closed.txt`; this file.", "`sums_e1_copy.py` (e1's program, copied unchanged); `fix_result.py`, `fix_result2.py` (corrections of this file after I reread it against the outputs: the number of planted decorations, one credit, the ratio at 105, the list of files, and the search added); `started.txt` (written at 22:16, after the work had begun at 22:03), `closed.txt`; this file.")
open("result.md", "w").write(s)
print("done")
