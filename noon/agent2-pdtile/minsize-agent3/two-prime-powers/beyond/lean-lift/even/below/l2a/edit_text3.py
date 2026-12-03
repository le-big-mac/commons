# edit_text3.py -- the text's sources after the run of the families at 20000, 20001, 50000, 50001.
def edit(fn, pairs):
    s = open(fn, encoding='utf-8').read()
    for a, b in pairs:
        if s.count(a) == 0 and b in s:
            continue
        assert s.count(a) == 1, (fn, s.count(a), a[:70])
        s = s.replace(a, b)
    open(fn, 'w', encoding='utf-8').write(s)

edit('sec5.md', [
    ("(`p2-circ.out`, `p2-far-circ.out`, `p2-scan-circ.out`, `p2-scan2-circ.out`, `p2-scan3-circ.out`; read together by `x_scan.py`, `x-scan.out`). At @@NSIZES@@ sizes from 601 to 10001 (601 to 604; every hundredth even size from 700 to 4000 and every tenth from 1100 to 1600; 6000, 10000; the odd sizes 801, 1001, 1401, 2001, 3001, 3801, 6001, 10001),",
     "(`p2-circ.out`, `p2-far-circ.out`, `p2-scan-circ.out`, `p2-scan2-circ.out`, `p2-scan3-circ.out`, `p2-vfar-circ.out`; read together by `x_scan.py`, `x-scan.out`). At @@NSIZES@@ sizes from 601 to 50001 (601 to 604; every hundredth even size from 700 to 4000 and every tenth from 1100 to 1600; 6000, 10000, 20000, 50000; the odd sizes 801, 1001, 1401, 2001, 3001, 3801, 6001, 10001, 20001, 50001),"),
    ("*What the tests do not reach:* a row that is not heavy at a size beyond 10001 other than the single ones of test 4;",
     "*What the tests do not reach:* a row that is not heavy at a size beyond 10001 other than the single ones of test 4; a heavy row beyond 50001 other than those of test 4;"),
])
edit('sec0.md', [
    ("the family functions against the exact rows at @@NSIZES@@ sizes up to 10001;", "the family functions against the exact rows at @@NSIZES@@ sizes up to 50001;"),
])
edit('sec8.md', [
    ("The tests compare F with the exact row at @@NSIZES@@ sizes up to 10001,", "The tests compare F with the exact row at @@NSIZES@@ sizes up to 50001,"),
])
edit('sec9.md', [
    ("`p2-scan2-circ.out`, `p2-scan3-circ.out`, `x-scan.out`,", "`p2-scan2-circ.out`, `p2-scan3-circ.out`, `p2-vfar-circ.out`, `x-scan.out`,"),
    ("`edit_p3b.py`, `edit_text1.py`, `assemble.py`, `fills.txt`", "`edit_p3b.py`, `edit_text1.py`, `edit_text2.py`, `edit_text3.py`, `assemble.py`, `fills.txt`"),
    ("(the longest: the single rows at 1000000, about three minutes)", "(the longest: the single rows at 1000000, about three minutes, and the families at 20000 to 50001)"),
])
print('ok')
edit('result.src.md', [
    ("**Proved here, on paper, with three parts of the proof by a program of my own in exact integers and fractions: GIVEN",
     "**Proved here, on paper, with two of the three parts of the proof made by a program of my own in exact integers and fractions and the constants of the third formed by it: GIVEN"),
])
print('ok head')
edit('result.src.md', [
    ("the chains of runs are `runs2.sh`, `runs3.sh`, `runs4.sh`. The three runs of the proof", "the chains of runs are `runs2.sh` to `runs5.sh`. The three runs of the proof"),
])
print('ok part 4')
edit('sec9.md', [
    ("Each has its `.err` beside it, empty.", "Each has its `.err` beside it, empty. Beside them `checktext.out` and the one-line outputs of the edit scripts."),
])
print('ok files')
edit('sec5.md', [
    ("where the row of (11,11), with NP(22), reaches it near 3600 on both tables.",
     "where the row of (11,11), which takes NP(22), reaches it between 3600 and 3800 on both tables (in the planner's thin runs the rows of (13,13) and (15,11) lead at 2800 and 3200: `heavy-self-4.out`)."),
])
print('ok 6b')
edit('result.src.md', [
    ("`sparse-3.out`, `sparse-1.out`, `famlim.out` and `step-a-L-wide.out` (its last six lines, and by a command its largest numbers) after my own runs of (P1) and (P2).",
     "`sparse-3.out`, `sparse-1.out`, `famlim.out`, the first six lines of `heavy-self-4.out` and `step-a-L-wide.out` (its last six lines, and by a command its largest numbers) after my own runs of (P1) and (P2)."),
])
print('ok part 6')
