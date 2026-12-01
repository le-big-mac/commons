"""one-off: bring edit8.py into its final form (source = the frozen text; quotes inside bold heads without asterisks; three cells of the table; two more second numbers)."""
s = open('edit8.py', encoding='utf-8').read()
def rep(old, new):
    global s
    assert s.count(old) == 1, (s.count(old), old[:60])
    s = s.replace(old, new)
rep("s = open('result.md', encoding='utf-8').read()", "s = open('result.as-at-second-look.md', encoding='utf-8').read()")
rep("made in result.md itself.", "made from the frozen text result.as-at-second-look.md into result.md (the files in parts/ stay as at the second look).")
# the check of the 124: say only what the check used
rep("both kinds of case (4) use of n_Z only case G; for n_Z = 30 the group X ∪ Y is (6,2,2,2,2), the kind N_5 again has n_X = 0 and |S′| ≤ 6·30/2, the kind N_7 has |S′| ≤ 72 + 30 + 6; with 118 of (1), 106 of (2) for n_Y ≤ 4 and 124 of (3) the largest is 124. It holds.",
    "n_Z = 30 is case G by (0); both kinds of case (4) use of n_Z only that X ∪ Y is one full group whose classes have at most six elements, and my enumeration in it is over both lists of sizes; so for n_Z = 30 the kind N_5 again has n_X = 0 and |S′| ≤ 6·30/2 = 90, and the kind N_7 has |T_X| ≤ 72 and |S′| ≤ 72 + 30 + 6 = 108; with the 118 of (1), the 106 of (2) for n_Y ≤ 4, the 124 of (3) and the 112 of (4) the largest is 124. It holds.")
# the place in Remark E4: the first referee's count, as its own
rep("The first referee counted at its second look too: [0, 0, 5, 5, 10, 10, 15, 15, 20, 20, 1, 1] on Z_25 has four signings of N′ and is not 5-free.",
    "The first referee, by whose word \"it fails\" stood here as revised, counted at its second look as well: [0, 0, 5, 5, 10, 10, 15, 15, 20, 20, 1, 1] on Z_25 has four signings of N′ and is not 5-free; that count too is not mine.")
# the place of part 5: the second referee's R3 word for word
rep("the numbers 158 and 120 that stand now are the second referee's);\", \"pair Proposition 6 (164; 128)\")", "the numbers 158 and 120 that it has now are the second referee's);\", \"pair Proposition 6 (164; 128)\")")
# quotations inside bold heads: without the asterisks of the reports
import re
lines = s.split('\n'); out = []
for ln in lines:
    if ('"head ' in ln or 'table readings' in ln or 'Proposition 6 readings' in ln or 'credits readings' in ln) :
        pass
    out.append(ln)
s = '\n'.join(out)
for q in ['Remark 5⁺ (s_C ≤ 2): holds.', 'Remark 5⁺: holds.', 'Statement 6⁺ (|S′| ≤ 126): holds.', 'Statement 6⁺: holds.', 'Remark E1: holds', 'Remark E2: holds', 'Remark E3: holds.',
          'Remark E4: holds with a replacement', 'Remark 12⁺: holds.', 'Remark 15: holds; the counts agree with mine.', 'Remark 15: holds.', "Theorem 8\\'s table as it stands: holds.", "Theorem 8\\'s table as it stands: holds",
          'Proposition 6 as it stands (158 and 120): holds.', 'The two credits: both right.']:
    n = s.count('"**' + q + '**')
    assert n >= 1, q
    s = s.replace('"**' + q + '**', '"' + q)
assert '"**' not in s.replace('"**and at most', ''), [m.start() for m in re.finditer(r'"\*\*', s)]
# three cells of the table as it stands, and two more second numbers
add = '''
rep("Remarks E1, E2, E3: nobody but me. |", "Remarks E1, E2, E3: the second referee at its second look, as new (\\"holds\\" for each); the first, whose they are. |", "cell (6,6,6)")
rep("Remark 5⁺: nobody but me. |", "Remark 5⁺: the first referee at its second look, as new (\\"holds\\"); the second, whose it is. |", "cell (10,4,4)")
rep("The changed numbers and Statement 6⁺: nobody but me. |", "The changed numbers and Statement 6⁺: the first referee at its second look, as new (\\"holds\\" for each); the second, whose they are. The 8428: the first referee, whose it is, and me. |", "cell (8,6,4)")
rep("Statement 6⁺ (the row (8,6,4) at most 8430);", "Statement 6⁺ (the row (8,6,4) at most 8430; 8428 with 124 for 126: " + MARK + ");", "8428 in part 0, added")
rep("Not done: the largest |S′| for (8,6,4), between 120 and 126.", "Not done: the largest |S′| for (8,6,4), between 120 and 126 (124 by the first referee's offer at its second look).", "124 in part 7")
rep("find the largest |S′| for (8,6,4) between 120 and 126.", "find the largest |S′| for (8,6,4) between 120 and 126 (124 by the first referee's offer at its second look).", "124 in part 8")
rep("(role W18; revised after two referees' reports)", "(role W18; revised after two referees' reports; last replacements after their second looks)", "title")
'''
rep("s = s.rstrip('\\n') + '\\n\\n' + open('parts/p6.md', encoding='utf-8').read()", add + "s = s.rstrip('\\n') + '\\n\\n' + open('p6-second-looks.md', encoding='utf-8').read()")
rep('With one more remark the row is at most 8430: Statement 6⁺. Second looks:', 'With one more remark the row is at most 8430: Statement 6⁺ (8428 under the mark that stands there). Second looks:')
open('edit8.py', 'w', encoding='utf-8').write(s)
print('edit8.py brought into its final form')
