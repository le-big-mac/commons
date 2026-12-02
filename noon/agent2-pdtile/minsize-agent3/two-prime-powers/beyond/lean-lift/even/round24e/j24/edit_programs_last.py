# edit_programs_last.py -- the changes to my programs after the referees' second looks (run once).
import re


def edit(path, pairs, append=""):
    s = open(path, encoding="utf-8").read()
    for old, new in pairs:
        assert s.count(old) == 1, (path, s.count(old), old[:70])
        s = s.replace(old, new)
    s += append
    open(path, "w", encoding="utf-8").write(s)


# ---------------- quotes.py: new cuts ----------------
edit("quotes.py", [(r'''    ("N24.given", "N24",''', r'''    ("NOTE.35first", "NOTE", r"Before this went up two fresh instances read it, each in two looks\.(?= \*The words\.\* One, working in three copies)", r"each in two looks\."),
    ("NOTE.36first", "NOTE", r"Before this went up two fresh instances read it, each in two looks\.(?= \*The words\.\* One, working with eight copies)", r"each in two looks\."),
    ("NOTE.41first", "NOTE", r"Before this went up two fresh instances read it, each in two looks, the second a short one on what had changed\.", r"on what had changed\."),
    ("NOTE.35words", "NOTE", r"It recounted nothing and refereed no mathematics; it read neither the proofs nor the tests of the four texts", r"of the four texts"),
    ("NOTE.36not", "NOTE", r"It did not referee the seven texts, and read of them only", r"the proof of Corollary R20-T once\."),
    ("NOTE.41brief", "NOTE", r"The other, briefed to assume that what is mine is wrong, counted again with programs of its own", r"programs of its own"),
    ("NOTE.41not", "NOTE", r"It did not referee the proofs of the ten texts, and its own arguments", r"have been read by nobody\."),
    ("NOTE.35given", "NOTE", r"\*\*Given\.\*\* - \*The first text\* \(T18; the \"Given\" list of its part 1\)", r"of its part 1\)"),
    ("NOTE.36given", "NOTE", r"\*\*Given\.\*\* - \*The table text\* \(T20; the \"Given\" list of its part 1\)", r"of its part 1\)"),
    ("NOTE.41given", "NOTE", r"\*\*Given\.\*\* Each text lists, statement by statement, what it is given", r"what it is given"),
    ("R20a.r24given", "R20a", r"\*\*13\. Remark R24″", r"for the last clause of \(4\)\.\*"),
    ("T24.remB21", "T24", r"through O21.s Lemma S21 it and β\(18\) also stand behind", r"and formed it again by program\)\."),
    ("T24.remB18", "T24", r"β\(18\) enters the closed rows \(18,6\), \(18,4,2\) and \(18,3,3\) directly", r"given the texts that β\(18\) is given\."),
    ("T24.remBenter", "T24", r"β\(23\) enters no row\. β\(22\) enters only the row", r"and the open row \(20,2,2\)\."),
    ("R20h.s6proof", "R20h", r"\*\*Proof of Statement 6\.\*\*", r"\(H24.s Statement 6\)\. ∎"),
    ("N24.given", "N24",''')])

# ---------------- build.py: more sources for the gate ----------------
edit("build.py", [(r'''    "this text as returned": "round24e/j24/result.as-returned.md",
''', r'''    "this text as returned": "round24e/j24/result.as-returned.md",
    "this text as at the second looks": "round24e/j24/result.as-at-second-look.md",
    "second report of referee j24a": "round24e/report-referee-j24a-2.md", "second report of referee j24b": "round24e/report-referee-j24b-2.md",
    "the coordinator's last message": "round24e/message-j24-last.txt",
    "R18a": "round22/r18a/result.final.md",
''')])

# ---------------- seconds2.py: a phrase is newer where the copy of a text that holds it lacks it ----------------
edit("seconds2.py", [(r'''    still = [k for k in where if fr in second[k]]
    if still:
        n_in += 1
    else:
        n_new += 1
        print(f"  NEWER: [{fr[:110]}] ({', '.join(where)})")
        lines.append(f"| phrase: {fr[:110].replace('|', '/')}{'…' if len(fr) > 110 else ''} | {', '.join(where)} | not there |")''',
                      r'''    newer = [k for k in where if fr not in second[k]]        # since the second looks of THAT text: the rule of both referees
    if not newer:
        n_in += 1
    else:
        n_new += 1
        old_in = [k for k in where if k not in newer]
        print(f"  NEWER in {', '.join(newer)}: [{fr[:110]}]" + (f" (also in {', '.join(old_in)}, old there)" if old_in else ""))
        lines.append(f"| phrase: {fr[:110].replace('|', '/')}{'…' if len(fr) > 110 else ''} | {', '.join(newer)} | not there" + (f" (the phrase also stands in {', '.join(old_in)}, and in the second-look copy there)" if old_in else "") + " |")'''),
                     (r'''print(f"  phrases compared: {n_in + n_new}; in a second-look copy: {n_in}; newer than the second looks: {n_new}")''',
                      r'''print(f"  phrases compared: {n_in + n_new}; in the second-look copy of every text that holds them: {n_in}; missing from the second-look copy of a text that holds them: {n_new}")'''),
                     (r'''#     rounds or in N24: does it stand in the second-look copy of a text in which the final has it?''',
                      r'''#     rounds or in N24: does it stand in the second-look copy of EVERY text in which the final has it?
#     (Rule changed after the referees' second looks: as it stood, a phrase counted as old when the copy of ANY
#     text held it, and three phrases that are newer in the text they are quoted from were missing in the table.)''')])

# ---------------- searches.py: the three joined values by their stems ----------------
edit("searches.py", [], append=r'''
print("the three joined values by their stems, in the thirteen final texts and in five earlier texts that the main row takes (line breaks taken out):")
stems = ["β(18)", "β(20)", "β(22)", "b(18)", "b(20)", "b(22)", "57604", "219190", "836930", "14401/65536", "109595/524288", "418465/2097152"]
for t in texts + ["round-n24/n24", "round24b/z20", "round24b/h24", "round24b/u22", "round23/n22"]:
    s = flat(t + "/result.final.md")
    hits = {st: len(re.findall(r"(?<![0-9])" + re.escape(st) + r"(?![0-9])", s)) for st in stems}
    got = {k: v for k, v in hits.items() if v}
    print(f"{t}: {got if got else 'none of the twelve stems'}")
''')

# ---------------- extra_arith.py: the remarks of the second looks, and assertions ----------------
edit("extra_arith.py", [], append=r'''
# ---------------- added after the referees' second looks ----------------
# assertions for comparisons that were only printed (referee j24a's remark on check (h))
assert got == said and [g <= TARGET for g in got] == [True, True, False, True, True]
_rest = max(v for s_, v in closed_final.items() if s_ != (18, 4, 2))
assert max(_rest, r2, others_open) == others_open == max(_rest, r3, others_open)
assert max(m243, m25, m7) < lc < m11 and max(cases.values()) < lc and mx == m11
assert a8 + 4 * z_all > TARGET and a10 + 4 * z_all > TARGET
print("(14) for referee j24a's line (Theorem J24 needs none of the three joined values directly):")
m = re.search(r"\(21,3\) stays closed only while b\(19\) ≤ (\d+) and b\(18\) ≤ (\d+)", t24)
lim19, lim18 = map(int, m.groups())
b18_single = S.Z(18) + o18
assert b18_single <= lim18 and S.b[18] <= lim18
print(f"    the five rows with the single texts' own numbers: {dict(zip(['(18,6)', '(18,3,3)', '(18,4,2)', '(20,4)', '(22,2)'], got))}; four stay at most {TARGET}; (18,4,2) by Remark R1842' (iii): {r2} ({r3} without the two referees' remarks)")
print(f"    (21,3): T24's Remark B has it closed while b(18) <= {lim18}; with T18's own O(18) = {o18}, b(18) = C(18,9) + {o18} = {b18_single}, at most {lim18}: {b18_single <= lim18}")
print(f"    the largest closed row is then {second[1]} with {second[0]}")
m = re.search(r"the cruder 32626 gives (\d+);", r20a)
foot = int(m.group(1))
assert m25 < foot < lc and foot < m11
print(f"(15) referee j24a's second line: the footing of the line for 25 in (5'): without it {foot} for {m25}; below {m11}: {foot < m11}; below {lc}: {foot < lc}")
m = re.search(r"\|S\| ≤ \|N′\(A\)\| \+ \|Exc\(A\)\| ≤ (\d+) \(\(H2\), \(H3\), U22.s Statement 4, last sentence\)", r20h)
n22 = int(m.group(1))
assert n22 == s6
c1 = t6 + 4 * z6 + 2 * n22 + h6
c2 = t6 + 4 * z6 + 2 * n22 + nc
assert c1 <= TARGET < c2
print(f"(16) referee j24b's footing for case (i): |S| <= 2*{n22} = {2 * n22}; {t6} + 4*{z6} + {2 * n22} + {h6} = {c1}, at most {TARGET}: {c1 <= TARGET}; with N24 (c)'s {nc} for H24's {h6}: {c2}, at most {TARGET}: {c2 <= TARGET}")
thr = max(others_open, r20h_i, r20h_ii, m243, m25, m7)
assert thr == m243 and max(second[0], r2, r3) <= others_open and m11 > thr
print(f"(17) referee j24b's line: with Remark R1842' (iii): max({others_open} [every row but (20,2,2)], {r20h_i} [not heavy], {r20h_ii} [another heavy list], {m243} [3^5], {m25} [25], {m7} [7]) = {thr}; "
      f"so more than {thr} + {C2412} = {thr + C2412} bad signings need the row (20,2,2), the list (6,6,4,4,4) and 3^5*25*7 = {243 * 25 * 7} dividing the modulus; the number for 11 is {m11}, above {thr}: 11 is not reached")
''')
print("programs edited")
