# given26.py : the "Given" as a list (part (E) of the brief): every quotation is cut from its final text by this
# program (one match asserted for each), never typed.  Writes gen-given.md (for result.md) and given-heads.txt (the
# four heads of the joining theorems and T24's "Given" paragraph whole).
import re
import inputs26
from inputs26 import text, one

R = text(inputs26.RTXT)
J = text(inputs26.JTXT)
T = text(inputs26.T24)


def q(s):
    return '> ' + s.strip() + '\n'


out = []
heads = []

# ---- (1) the Rules and rule D
r_first = one(r'\n(\*\*This text proves four statements, on paper,[^\n]*\*\*)\n', R)
r_s4 = one(r'\n(\*\*Statement 4 \(the Rules for an even number of elements\)\.[^\n]*?for the last clause T24\'s table and the numbers of its "Given"\.\*)', R)
r_s1 = one(r'\n(\*\*Statement 1 \(rule D\)\.\*\* \*Given:[^\n]*?proved again below for both parities\.\*)', R)
r_facts = one(r'\n(\*\*Facts \(Lemma T, \(G\), \(H\); proved again in part 3,[^\n]*?\*Given: nothing but the definitions\.\*)', R)
r_nobody = one(r'(\*\*What I changed after the second looks \([^\n]*?has been read by nobody\.\*\*)', R)
r_halves = one(r'(\*Added after the second looks \(referee ra\'s remark, and referee rb\'s like one, each its own; checked by me; read by nobody\):\* '
               r'[^\n]*?Given: \(H\)\.)', R)
out.append('**(1) The Rules (R0) to (R6) with (R4′), (R6″), the clauses (Cover), (Rows), (os), (Halves), and rule D: R, Statements 4 and 1, with the Facts.** '
           'R\'s first sentence (what is proved, given what, who has read it):\n\n' + q(r_first))
out.append('The Facts, with their "Given":\n\n' + q(r_facts))
out.append('Statement 1, head and "Given":\n\n' + q(r_s1))
out.append('Statement 4, head and "Given":\n\n' + q(r_s4))
out.append('What of R nobody has read, in its words (part 0):\n\n' + q(r_nobody))
out.append('Of the clause (Halves) the table uses the last addition (every number even, so every half whole), which stands there so:\n\n' + q(r_halves))

# ---- (2) the odd rules and U(m)
r_s2 = one(r'\n(\*\*Statement 2 \(the rules for an odd number of elements\)\.\*\* \*Given:[^\n]*?\(O3\) rests on it\.\)\*)', R)
r_o7 = one(r'\n(\*\*Remark O7 \(os for a second class of two or four elements; not in the plan\)\.\*\* \*Given:[^\n]*?not proved\)\.\*)', R)
r_f4 = one(r'\n(\*\*Remark F4 \(four elements\)\. ADDED AFTER THE REPORTS:[^\n]*?line by line and counted\.\*\* \*Given: nothing but the definitions\.\*)', R)
r_s3 = one(r'\n(\*\*Statement 3 \(an odd number of elements at divisors prime to 3\)\.\*\* \*Given:[^\n]*?its part on what is missing\.\)\*)', R)
r_u = one(r'(U\(m\) for m = 5, 7, …, 39 \(`psi3_r\.py`, exact fractions\): [0-9, ]+ \(from [0-9, ]+ patterns\)\.)', R)
r_osle = one(r'\n(\*\*Remark OS≤ \(the number of \(O6\) is at most the row\'s number\)\. ADDED AFTER THE SECOND LOOKS:[^\n]*?\*Given: Statement 2 with Remark O7\.\*)', R)
r_t26 = one(r'\n(\*\*Remark T26 \(what the table for twenty-six to thirty-eight elements takes beyond T24\'s "Given"\)\. ADDED AFTER THE SECOND LOOKS:'
            r'[^\n]*?os\(r\) for odd r ≤ 21\.\*)', R)
out.append('**(2) The rules (O1) to (O6) for an odd number of elements, Remark O7, and U(m): R, Statements 2 and 3.** Statement 2, head and "Given":\n\n' + q(r_s2))
out.append('Remark O7 (used for os(r) only), and Remark F4 under it:\n\n' + q(r_o7) + '\n' + q(r_f4))
out.append('Statement 3, head and "Given" (the lemmas of `quarter/two`, `root/three`; `root/one` for a clause that the bound does not need), and its numbers:\n\n'
           + q(r_s3) + '\n' + q(r_u))
out.append('Two remarks of R that the table leans on only for what it asserts by program itself (os ≤ O; which size takes what), each read by nobody:\n\n'
           + q(r_osle) + '\n' + q(r_t26))

# ---- (3) NP(26..38)
j_first = one(r'\n(\*\*Proved here on paper, for every even m,[^\n]*read by no person\.)\n', J)
j_given = one(r'\n(\*\*Theorem J \(the joined heavy bounds\)\.\*\* \*Given:[^\n]*?proved again in a line in part 3\)\.\*)', J)
j_j3 = one(r'\n(- \*\*\(J3\)\*\* \(the case h = 1; the planner\'s S0\)[^\n]*)\n', J)
j_take = one(r'\n  (So, given Theorem V \(a\), the number 2·⌊0\.0046355·2\^\(m−1\)⌋ may be taken as NP\(m\) in T24\'s sense for every even m\.)', J)
j_row = one(r'\n  (\| \*\*2·⌊0\.0046355·2\^\(m−1\)⌋\*\* \|[^\n]*)\n', J)
j_even = one(r'(\*\*The table should take the second row, the even numbers\.\*\*)', J)
j_line = one(r'\n  (\*A line for the table\'s author \(referee ja\'s at its second look; looked up in T24 and checked by me; read by nobody\)\.\*[^\n]*)\n', J)
j_v1 = one(r'(\*\*I did not check Theorem V\*\*: I read no proof of P1 or P3 and none of P2\'s Lemmas J, J′, E7\.)', J)
j_v2 = one(r'(So \(a\) is a line of P2\'s statement that is read as an inequality by P2\'s referee at its second look, and its number is a sum made by P2\'s program;)', J)
out.append('**(3) NP(26), …, NP(38): J, (J3), given Theorem V (a).** J\'s first sentences (what is proved, given what, who has read it):\n\n' + q(j_first))
out.append('Theorem J, head and "Given":\n\n' + q(j_given))
out.append('(J3), the sentence that hands the number to the table, the row of numbers, and the line on the halves:\n\n' + q(j_j3) + '\n' + q(j_take) + '\n'
           + q('| m | 26 | 28 | 30 | 32 | 34 | 36 | 38 |') + q(j_row) + '\n' + q(j_even) + '\n' + q(j_line))
out.append('Of Theorem V (a), J\'s part 5, item 2:\n\n' + q(j_v1) + '\n' + q(j_v2))

# ---- (4) b(24)
jv = inputs26.joined_values()
out.append('**(4) b(24) = %d: Theorem J24, with Theorems J18, J20, J22 in the places of b(18), b(20), b(22) of its "Given".** '
           'Of each head the first sentence of its "Given" and its last sentences, cut by program (each head whole, with the rest of its "Given", '
           'is in `given-heads.txt`):\n' % jv[24][0])
for r, name, path in ((24, 'J24', inputs26.J24), (18, 'J18', inputs26.J18), (20, 'J20', inputs26.J20), (22, 'J22', inputs26.J22)):
    v, head, last = jv[r]
    g1 = one(r'^\*\*Theorem ' + name + r'\.\*\* (\*Given: .*?\. )', head)
    end = one(r'(Let n be odd and B a multiset of [a-z-]+ elements of Z_n\. Then at most .*)$', head)
    rest = len(head) - len(g1) - len(end)
    out.append(q('**Theorem %s.** %s […] %s' % (name, g1.strip(), end)) +
               '\n(cut: %d characters of its "Given" between the two pieces)\n' % rest)
    heads.append('=== Theorem %s, head, whole, from %s\n%s\n' % (name, path.replace(inputs26.BASE, ''), head))
    first = one(r'\n(\*\*This is the role\'s full statement, and it is a GIVEN statement:[^\n]*)\n', text(path))
    reads = [x.strip().strip('*') + '.' for x in first.split('. ') if 'wo referees' in x]
    assert len(reads) >= 1, name
    out.append('Who has read %s, by its first paragraph:\n\n' % name + q(reads[0]))
    heads.append('=== %s, first paragraph, whole\n%s\n' % (name, first))

# ---- (5) the numbers up to twenty-three
t_given = one(r'\n(\*\*Given\*\* \(by name and place; part 4 says what I read of each\)\.[^\n]*)\n', T)
t_read = one(r'(\*\*Readings so far:\*\* two referees, fresh instances, each briefed to assume that the text is wrong, have read the text, a part each, two looks each: '
             r'the first at the text as returned, the second at the text as revised after their first reports\.)', T)
a = t_given.index('The numbers, each as it stands in its text and for the object named:')
b_ = t_given.index('From T19: Theorem 1 (65526)')
out.append('**(5) The numbers for at most twenty-three elements (and NP(24)): T24\'s "Given", each with the standing told there.** '
           'The part of that paragraph with the four lists, whole (the paragraph whole is in `given-heads.txt`):\n\n' + q(t_given[a:b_]))
out.append('Who has read T24, by its part 0:\n\n' + q(t_read))
heads.append('=== T24, the paragraph "Given" of its part 1, whole\n%s\n' % t_given)

open('gen-given.md', 'w', encoding='utf-8').write('\n'.join(out))
open('given-heads.txt', 'w', encoding='utf-8').write('\n'.join(heads))
print('RESULT given26: %d pieces written to gen-given.md (%d characters); given-heads.txt (%d characters)' % (
    len(out), len('\n'.join(out)), len('\n'.join(heads))))
