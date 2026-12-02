# Referee, second look: every quotation that the revision added, looked up at its source (exact substring;
# then with white space normalised, for sources with wrapped lines)
import re
E = '../../'
def norm(s): return re.sub(r'\s+', ' ', s)
Q = [
 ('T15 rule (part 5)', 'fifteen/t15/result.final.md', '(a,b,c) all odd and at least 3 ((9,3,3), (7,5,3), (5,5,5)): for each pair of classes (ε|C_s, −ε|C_t) is in N of an even number of elements, so σ(C_s) = σ(C_t) or it is in N′(C_s ∪ C_t). So either the three sums are equal (M = Σ_s ∏ C(c_t, (c_t + s)/2) signings) or some pair gives a signing of N′: |II| ≤ M + Σ over the pairs of ν′(c_s + c_t)·2^(c_u).'),
 ('T18 Lemma 15s', 'round19/t18/result.final.md', 'A multiset of fifteen elements has at most 4384 bad signings with a sum other than ±3; at most 1236 if its 3-split is (13,1,1)'),
 ('T14 Fact Q', 'fifteen/t14/result.final.md', 'If u, u′, w, w′ are roots of unity of odd order and u + u′ = w + w′, then {u, u′} = {w, w′} as multisets'),
 ('W18 given 1', 'round22/w18/result.final.md', "T18's Rules with the numbers of its table"),
 ('W18 given 2', 'round22/w18/result.final.md', 'two remarks of referees of earlier texts, each read at a second look by its own author only'),
 ('W18 8468', 'round22/w18/result.final.md', "|Z(C)| ≤ 8468 for every C, given T14's Remark N14′ and T16's Remark P86′"),
 ('W18 8468 as at its line 12', 'round22/w18/result.final.md', "|Z(C)| ≤ 8468, given T14's Remark N14′ and T16's Remark P86′"),
 ('T12 the author\'s sentence', 'twelve/t12/result.final.md', "changed with (8.11) after the second referee's report"),
 ('T12 my quotation', 'twelve/t12/result.final.md', "The 92 and its proof are the referee's"),
 ('T12 statement of (8.11)', 'twelve/t12/result.final.md', "Changed after the second referee's report: the text as returned had 94"),
 ('T17 S17\' head', 'seventeen/t17/result.final.md', "ADDED AFTER THE REPORTS: the third referee's"),
 ('T20 P88\' head', 'round20/t20/result.final.md', "ADDED AFTER THE REPORTS: the second referee's"),
 ('R1244 head', 'round20/r1244/result.final.md', "R10's proof of its Lemma III, with twelve for ten"),
 ('R1444 proof 1', 'round22/r1444/result.final.md', 'by Fact Q, {a, b} ≡ {c, c′} modulo d as multisets, hence modulo every divisor of d: the signing is bad at every divisor of d'),
 ('R1444 proof 2', 'round22/r1444/result.final.md', 'If ε|C were bad at a divisor g of e, then ε would be bad at g (its three parts are), 3 ∤ g, with a sum other than 0: ε ∈ N′(B), excluded'),
 ('R1444 statement', 'round22/r1444/result.final.md', 'ε|C ∈ Z_(j_0)(C), σ(Y) = 0 and σ(Z) = 0'),
 ('T15 S\' 4158', 'fifteen/t15/result.final.md', '4158'),
 ('T17 15280', 'seventeen/t17/result.final.md', 'in place of 15344 Remark S17′ has 15280'),
 ('T22 L193 (i)', 'round22/t22/result.final.md', '16668 + 544 = 17212 bad signings with a sum other than ±3'),
 ('T22 B22', 'round22/t22/result.final.md', '851172/4194304'),
 ('T22 Remark B 9278', 'round22/t22/result.final.md', "T18's Theorem A18 as T20's Remark 18 quotes it (9278)"),
 ('T22 Remark B 35538', 'round22/t22/result.final.md', "T20's Corollary B20 (35538)"),
 ('W18 without both', 'round22/w18/result.final.md', '8558 by Proposition 6 alone, and without both'),
]
for name, f, q in Q:
    t = open(E + f, encoding='utf-8').read()
    raw = q in t
    nrm = norm(q) in norm(t)
    line = t.count('\n', 0, t.find(q)) + 1 if raw else (norm(t)[:norm(t).find(norm(q))].count('\x00') if False else None)
    if not raw and nrm:
        # find the line where the normalised quotation begins
        first = q.split()[0:4]; pat = r'\s+'.join(re.escape(w) for w in q.split())
        m = re.search(pat, t); line = t.count('\n', 0, m.start()) + 1
    print('%-28s exact: %-5s with white space normalised: %-5s line %s' % (name, raw, nrm, line))
# the same words from "for each pair of classes" on, at the four other places
tail = 'for each pair of classes (ε|C_s, −ε|C_t) is in N of an even number of elements, so σ(C_s) = σ(C_t) or it is in N′(C_s ∪ C_t). So either the three sums are equal (M = Σ_s ∏ C(c_t, (c_t + s)/2) signings) or some pair gives a signing of N′: |II| ≤ M + Σ over the pairs of ν′(c_s + c_t)·2^(c_u).'
for f, ln in (('seventeen/t17/result.final.md', 148), ('round19/t19/result.final.md', 259), ('round21/o21/result.final.md', 175), ('round23/o23/result.final.md', 211)):
    L = open(E + f, encoding='utf-8').read().split('\n')[ln - 1]
    i = L.find('for each pair of classes')
    seg = L[i:i + len(tail) + 12]
    print(f, 'line', ln, ': the same words:', tail in L, '' if tail in L else '; there: ' + seg[seg.find('So either'):])
# which proof each of the five lines stands in
for f, ln in (('fifteen/t15/result.final.md', 98), ('seventeen/t17/result.final.md', 148), ('round19/t19/result.final.md', 259), ('round21/o21/result.final.md', 175), ('round23/o23/result.final.md', 211)):
    L = open(E + f, encoding='utf-8').read().split('\n')
    k = ln - 1
    while k >= 0 and not L[k].startswith('**Proof'): k -= 1
    print(f, 'line', ln, 'stands under:', L[k][:60] if k >= 0 else None, '(line %d)' % (k + 1))
