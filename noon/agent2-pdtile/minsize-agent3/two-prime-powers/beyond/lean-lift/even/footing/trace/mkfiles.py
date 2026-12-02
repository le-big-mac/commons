"""Writes places.json (the table of places as data) and edges-read.json (every edge that the author or the referee looked up in place,
with its verdict and who looked it up; which of the four graphs have it is looked up here by program).  Names and verdicts are typed here;
the 'anchor' of an edge is a string that build.py cuts from the naming text, so that a wrong one shows."""
import json
from lib58 import *
P = paths()
g3 = {tuple(e) for e in json.load(open('graph3.json', encoding='utf-8'))['edges']}
F = '/home/agent3/lean/lift-check/even/footing/'
g1 = {(e['from'], e['to']) for e in json.load(open(F + 'given.json', encoding='utf-8'))['edges']}
g2 = {(e['from'], e['to']) for e in json.load(open(F + 'given2.json', encoding='utf-8'))['edges']}
rr = json.load(open(F + 'referee-trace/gr.json', encoding='utf-8'))
def pairs(x):
    out = set()
    for e in x:
        if isinstance(e, (list, tuple)) and len(e) >= 2: out.add((e[0], e[1]))
        elif isinstance(e, str) and '>' in e: out.add(tuple(e.split('>')[:2]))
        elif isinstance(e, dict): out.add((e.get('from'), e.get('to')))
    return out
gr = pairs(rr['edges_all']); print('graphs: mine', len(g3), '; given.py', len(g1), '; given2', len(g2), '; the referee\'s (every form)', len(gr))
A, R, B = 'the author', 'the referee', 'both'
bef, aft = 'before the report', "after the report, at the referee's naming"
bef5 = "before the text was returned, by the author's own account only; not told in the text as returned"
T, M, N, X = 'a taking', 'a mention', 'named as not taken', 'an error of a pattern'
ED = [
 ('R16a', 'R16b', T, B, bef, 'the statements of the second text on this row as returned ("R16b"', "in R16a's Remark B, added after the reports"),
 ('R16b', 'R16a', T, B, bef, "GIVEN T20's Lemma N20 (b), (c) and R16a's Lemma I20 (b), each as returned", "in item (3) of R16b's Remark X, by a GIVEN clause; the remark has no \"Given\" line (the referee's finding)"),
 ('R20h', 'R20a', T, B, bef, "Given also R20a's Theorem R24", ''),
 ('Z20', 'R18a', T, B, bef, "R18a (`round22/r18a/result.final.md`): Lemma W22 with its proof", ''),
 ('U20', 'T21', T, B, bef, "From T21 (`round21/t21/result.final.md`): Tool B", ''),
 ('R1284', 'T18', T, B, bef, "From T18 (`round19/t18/result.final.md`): Lemma K6 as it stands", ''),
 ('O21', 'T12', T, B, bef, 'T12 to T17: the sources as T19\'s "Given" lists them', 'a source of values'),
 ('J22', 'R1444', T, A, bef, "(3) Theorem R1444 (i) (131450), with its Lemma W7", "a joined statement of J22's list (the referee's anchor, looked up at the last replacements; the author had read the lesser naming, the count of R1444's multiset)"),
 ('R1086', 'T18', T, A, bef5, "from T18 (`round19/t18/result.final.md`): **Lemma K6**", ''),
 ('R10104', 'T18', T, A, bef5, "From T18 (`round19/t18/result.final.md`): Lemma K6, of which I use", ''),
 ('R16a', 'T20', T, A, bef5, 'Lemma N20 (b), (c) of the table text of this round ("T20")', ''),
 ('U20', 'T18', T, A, bef5, "From T18 (`round19/t18/result.final.md`): Tool 1", ''),
 ('R1264', 'N22', T, B, bef5, "From N22 (`round23/n22/result.final.md`): **Lemma N22 in this form", ''),
 ('J20', 'R1064', T, B, aft, "*(4) R1064's Theorem R1064*", "missing in the author's graph: no stretch for the head \"What it is given\", and a name after \"Theorem\" is passed over"),
 ('J20', 'R1244', T, B, aft, "*(5) R1244's Theorem R (i)*", "missing in the author's graph, as the last"),
 ('J20', 'R884', T, B, aft, "*(6) R884's Theorem R884*", "missing in the author's graph, as the last"),
 ('J22', 'R1066', T, B, aft, "(6) Theorem R1066 (i)", "missing in the author's graph, as the last"),
 ('J22', 'R1084', T, B, aft, "(5) Theorem R1084", "missing in the author's graph, as the last"),
 ('J22', 'R1264', T, B, aft, "(4) Theorem R1264", "missing in the author's graph, as the last"),
 ('J22', 'R886', T, B, aft, "(7) Theorem R886", "missing in the author's graph, as the last"),
 ('R20b', 'T18', T, B, aft, "T18's Lemma N18 (|N′| ≤ 544 for eighteen elements) with its clauses", ''),
 ('O23', 'T14', T, R, '', '', "by the referee's report; not looked up by the author"),
 ('R1086', 'H24', T, R, '', '', "by the referee's report; not looked up by the author"),
 ('T19', 'N2', T, R, '', '', "by the referee's report; not looked up by the author"),
 ('O23', 'T23', M, B, bef, "(T23 as revised takes 220294)", 'what T23 does'),
 ('T24', 'R10', M, B, bef, "statements of R14a, R10 and R8, which are the texts that β(18) is given", "what W18's Theorem 8 is given"),
 ('R1644', 'R1444', M, A, bef, "the cover is drawn from Lemma T, as in R1444", 'a model'),
 ('J24', 'R20b', M, R, '', '', "by the referee: a row of a table of phrases, in a stretch that runs on; not looked up by the author"),
 ('T24', 'O23', M, R, '', '', "in the referee's graph only; by the referee's report"),
 ('Z20', 'R16b', M, R, '', '', "in the referee's graph only; by the referee's report"),
 ('R1644', 'R1244', M, R, '', '', "in the referee's graph only; by the referee's report"),
 ('P24', 'R1064', M, R, '', '', "in the referee's graph only; by the referee's report"),
 ('R18a', 'W18', M, R, '', '', "in the referee's graph only; by the referee's report"),
 ('J20', 'R16b', M, R, '', '', "in the referee's graph only; by the referee's report"),
 ('J22', 'R18b', M, R, '', '', "in the referee's graph only; by the referee's report"),
 ('J24', 'O21', M, R, '', '', "in the referee's graph only; by the referee's report"),
 ('R1644', 'T22', N, B, bef, "**No Rule of T22 is used**", ''),
 ('N24', 'U20', N, B, bef, "Nothing is taken from U20.", ''),
 ('H24', 'U20', N, B, aft, "nothing of U20 as a statement", ''),
 ('R1064', 'R16b', N, B, aft, "R16a and R16b are not used", ''),
 ('R1266', 'Z20', N, B, aft, "nothing of Z20, U22, U20", ''),
 ('R1266', 'U20', N, B, aft, "nothing of Z20, U22, U20", ''),
 ('Z20b', 'U22', N, B, aft, "which is proved here for |D| ≤ 10); U22; H24.", 'the end of the list that begins "Not used:"'),
 ('Z20b', 'H24', N, B, aft, "which is proved here for |D| ≤ 10); U22; H24.", 'the end of the list that begins "Not used:"'),
 ('R1266', 'T24', X, B, bef, "are T24 and P24 (iii) together.)", "N24's Proposition T24"),
 ('R888', 'T24', X, B, bef, "by their heads T24 and P24 (i), (ii) were read as new by referee n24a", "N24's Proposition T24"),
 ('R1644', 'T24', X, B, bef, "(T24 and P24 (i), (ii): read as new by referee n24a", "N24's Proposition T24"),
 ('R1086', 'P24', X, B, aft, "N24's Propositions T24 and P24", "N24's Proposition P24"),
 ('R1644', 'P24', X, B, aft, "rest on N24's Propositions T24 and P24", "N24's Proposition P24"),
 ('R888', 'P24', X, B, aft, "N24's Propositions T24 and P24", "N24's Proposition P24"),
 ('R1266', 'P24', X, B, aft, "are P24's alone", "N24's Proposition P24; an edge that all three patterns have (the referee's finding)"),
 ('J22', 'R884', X, R, '', '', "by the referee: T20's own Theorem R884 inside a quotation; an error of the referee's rule; in the referee's graph only"),
]
out = []
for a, b, v, who, when, anchor, note in ED:
    assert a in P and b in P, (a, b)
    kind = {('R16b', 'R16a'): 'by a GIVEN clause in a remark that says it is no theorem (as K21 → O21 and K23 → O23, which this file does not have)', ('R16a', 'R16b'): 'in a "Given" line of a comparison remark, as returned'}.get((a, b), '')
    out.append({'from': a, 'to': b, 'verdict': v, 'kind_of_line': kind, 'looked_up_by': who, 'author_looked_it_up': when, 'anchor_in_the_naming_text': anchor, 'note': note,
                'in_graphs': {'author (graph3)': (a, b) in g3, 'given.py': (a, b) in g1, 'given2.py': (a, b) in g2, "referee (gr.json, every form)": (a, b) in gr}})
assert len({(e['from'], e['to']) for e in out}) == len(out)
json.dump(out, open('edges-read.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
import collections
print(len(out), 'edges read;', dict(collections.Counter(e['verdict'] for e in out)), dict(collections.Counter(e['looked_up_by'] for e in out)))
print('told in the text as returned:', sum(e['author_looked_it_up'] == bef for e in out), '; before, by the account only:', sum(e['author_looked_it_up'] == bef5 for e in out))
print('referee looked up:', sum(e['looked_up_by'] in (R, B) for e in out), '; author:', sum(e['looked_up_by'] in (A, B) for e in out), '; author before the report:', sum(e['author_looked_it_up'] == bef for e in out))
print('in my graph and no taking:', sum(e['in_graphs']['author (graph3)'] and e['verdict'] != T for e in out), '; takings not in my graph:', sum((not e['in_graphs']['author (graph3)']) and e['verdict'] == T for e in out))
print('referee-only edges that are not in the referee graph (check):', [(e['from'], e['to']) for e in out if e['looked_up_by'] == R and not e['in_graphs']["referee (gr.json, every form)"]])
J10 = "statement (10), R20h's Statement 12"
PL = [
 {'text': 'T24', 'statements': ['its list of what it is given (b(18), b(20), b(22))', 'Theorem A24 (by "the numbers O(r), NP(r), NU(r), os(r) of the \'Given\' above")', 'Lemma R1842 (β(18))'],
  'rows': {'β(18)': ['(18,6)', '(18,4,2)', '(18,3,3)'], 'β(20)': ['(20,4)', '(20,2,2) (open in the table)'], 'β(22)': ['(22,2)']}, 'values': ['β(18)', 'β(20)', 'β(22)'], 'as': 'bounds for every multiset of that size',
  'reached_from_Theorem_J24': True, 'by': [['statement (1), T24\'s Theorem A24']],
  'need_by_the_text': "T24's Remark B: at full value only β(18), and only for (18,4,2) (closed only while b(18) ≤ 57611); the other form of that row, Remark R1842′ (iii), takes W18's Theorem 8, which is given the texts that β(18) is given",
  'not_a_taking': 'Remark X24 has 57604 and 836930 as counts of single multisets'},
 {'text': 'O21', 'statements': ['its list', 'Statement 7 (Lemma S21)', 'Statement 8 (Theorem O) by "all the statements above"', 'Statement 10 (Corollary P)', 'two statements added after its referee\'s report, by their "Given" lines ("Lemma S21 with its proof; (8.6); T18\'s Lemma N18" and "Theorem O with its proof; Propositions E1, E2, E4")'], 'rows': {'β(18)': ['(18,3) of the table of Lemma S21']}, 'values': ['β(18)'], 'as': 'a bound (57604 for r = 18)',
  'reached_from_Theorem_J24': True, 'by': [["statement (1), T24's Theorem A24", "T24's Lemma L213 (and Remark OS′)", "O21's Theorem O (O1)", "O21's Lemma S21"]],
  'need_by_the_text': "O21's list: with T18's own proved 57898 the row reads 178634 in place of 178046 (in a bracket of its list); T24's Remark B: the row (21,3) stays closed only while b(18) ≤ 86337"},
 {'text': 'T21', 'statements': ['its list', 'Lemma S21', 'Theorem 1 by "all the statements above"'], 'rows': {'β(18)': ['(18,3) of Lemma S21']}, 'values': ['β(18)'], 'as': 'a bound, "or in its place" Theorem Q\'s 89204 of a text outside the 58',
  'reached_from_Theorem_J24': True, 'by': [["statement (1), T24's Theorem A24", "T24's list (b(21)), Lemma L213, Remark OS′", "T21's Theorem 1", "T21's Lemma S21"], ["statement (1), T24's Theorem A24", "T24's list (b(23), which by T24 enters no row)", "T23's Theorem 1 (T24 names no statement of T23 for the number; Theorem 1 is a reading; it has 947100 GIVEN H(40286), and T24's author says of the statement: not opened)", "T23's Lemma S23", "T21's Theorem 1", "T21's Lemma S21"]],
  'need_by_the_text': "T21's list: the row closes for any bound up to 92812; Theorem Q (outside the 58; its statement and one line of its table read by T21's author, not its proof) gives 89204; \"So nothing here rests on β(18)\"; a nearer fallback, T18's Corollary B18 (178634), in a bracket after the third referee's report"},
 {'text': 'T20', 'statements': ['its list', 'Theorem A20 (the table)', 'Corollary B20 and Remark O by the name of Theorem A20'], 'rows': {'β(18)': ['(18,2)']}, 'values': ['β(18)'], 'as': 'a bound, O(18) = 8984',
  'reached_from_Theorem_J24': True, 'by': [[J10, "R20h's Statements 11 and 6, R20a's Theorem R24, Z20b's Statements 3, 9, 10", "Z20's Theorem 7 and Theorem 6 (a)", "T20's Rules with the numbers of its table"], ["statement (1), T24's Theorem A24", "T24's list (b(23), which by T24 enters no row)", "T23's Theorem 1 (T24 names no statement of T23 for the number; Theorem 1 is a reading; it has 947100 GIVEN H(40286), and T24's author says of the statement: not opened)", "T23's Lemma S23", "T20's Corollary B20", "T20's Theorem A20"]],
  'need_by_the_text': "T20's Remark 18 (referees', added after the reports): with 9278 the row is 20734, still closed; Theorem A20 and Corollary B20 need neither. Z20 says nothing; the author's sum: 2·9278 = 18556, below Z20's 30688 and 31850",
  'behind_a_fallback_also': "T24's Remark B and T22's Remark B name Corollary B20 (35538)"},
 {'text': 'T22', 'statements': ['its list', 'Theorem A22 (the table)', 'Corollary B22, Remarks B, O, B′ by the name of Theorem A22'], 'rows': {'β(18)': ['(18,4)', '(18,2,2)'], 'β(20)': ['(20,2)']}, 'values': ['β(18)', 'β(20)'], 'as': 'bounds, O(18) = 8984, O(20) = 34434',
  'reached_from_Theorem_J24': False, 'by': [], 'behind_a_fallback_only': "T24's Remark B names Corollary B22 (851172) as the fallback for b(22)",
  'need_by_the_text': "T22's Remark B: the 46 closed rows need, of β(18) to β(21), only T19's Theorem 1, T18's Theorem A18 and T20's Corollary B20"},
 {'text': 'O23', 'statements': ['its list', 'Statement 8 (its Lemma S23)', 'Statement 9 (Theorem O23) by "all the statements above"', 'Statement 11 (Corollary P23)', 'Proposition R6', 'Theorem O23′', 'Statement 19 (Corollary N), the one added statement'], 'rows': {'β(18)': ['(18,5)', '(18,3,2)'], 'β(20)': ['(20,3)']}, 'values': ['β(18)', 'β(20)'], 'as': 'bounds (57604, 219190)',
  'reached_from_Theorem_J24': False, 'by': [], 'outside_the_Given_lines': "K23's Remark F (a comparison, no theorem) is GIVEN O23's Theorem O23; K23 is not behind Theorem J24",
  'need_by_the_text': "O23's list: none of these rows is near the top; with 57898 and 220314 they read 701050, 720810, 678494 (added after the referee's report of O23)"},
 {'text': 'T23', 'statements': ['its list', 'Lemma S23'], 'rows': {}, 'values': [], 'as': 'no value taken: the two values are named as what the text took as returned; it takes T18\'s Corollary B18 (57898) and T20\'s Corollary B20 (220294)',
  'reached_from_Theorem_J24': True, 'by': [["statement (1), T24's Theorem A24", "T24's list (b(23), which by T24 enters no row; NU(23) = T23's Lemma B23)"]], 'need_by_the_text': 'not a place of a value; through its Theorem 1 (a reading: T24 names no statement of T23 for the number) and its Lemma S23 the path of b(23) goes on to T21\'s Theorem 1 and T20\'s Corollary B20'},
 {'text': 'J20', 'statements': ['Theorem J20'], 'rows': {'β(18)': ["(18,2) of T20's Theorem A20"]}, 'values': ['β(18)'], 'as': 'the value behind T20\'s table', 'reached_from_Theorem_J24': False, 'by': [], 'need_by_the_text': "not needed there: T20's Remark 18, or any O(18) ≤ 16128"},
 {'text': 'J22', 'statements': ['Theorem J22'], 'rows': {'β(18)': ["(18,4), (18,2,2) of T22's Theorem A22"], 'β(20)': ["(20,2) of T22's Theorem A22"]}, 'values': ['β(18)', 'β(20)'], 'as': 'the values behind T22\'s table', 'reached_from_Theorem_J24': False, 'by': [], 'need_by_the_text': "given neither joined value only GIVEN T22's Remark B and T20's Remark 18, as far as that was looked up"},
 {'text': 'J24', 'statements': ['Theorem J24'], 'rows': {}, 'values': ['β(18)', 'β(20)', 'β(22)'], 'as': 'the values behind T24\'s table', 'reached_from_Theorem_J24': True, 'by': [['it is the top']], 'need_by_the_text': "see T24"},
]
json.dump({'what': 'the places where a "Given" of one of the 58 final texts names a joined value (β(18), β(20), β(22)), and whether the chain behind Theorem J24 reaches each by names in "Given" lines', 'places': PL,
           'no_value_in_a_Given': 'the other 47 texts; J18 ("none is joined")'}, open('places.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('places:', len(PL), '; reached:', [p['text'] for p in PL if p['reached_from_Theorem_J24']])
