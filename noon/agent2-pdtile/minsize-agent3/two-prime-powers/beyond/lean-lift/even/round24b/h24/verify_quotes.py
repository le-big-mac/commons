"""H24: every quotation of result.md is looked up in the one file it is said to come from (bold marks removed)."""
import sys
E = '/home/agent3/lean/lift-check/even/'
Q = [
 (E + 'round19/t18/result.final.md', "A signing of a multiset of r elements, r even, r ≤ 12, that is bad at some e prime to 15 has sum 0"),
 (E + 'round20/t20/result.final.md', "A signing of a multiset of fourteen elements that is bad at some e prime to 15 has sum 0 or fourteen equal signs"),
 (E + 'round-n24/n24/result.final.md', "under Lemma E24 with R = 2, 4 or 6 at most 17440 = 15384 + 2056"),
 (E + 'round-n24/n24/result.final.md', "On a modulus prime to 7: |A(B)| ≤ 8"),
 (E + 'round-n24/n24/result.final.md', "the like of 4614 would be 17440, proved only under Lemma E24"),
 (E + 'round-n24/n24/result.final.md', "As in N22"),
 (E + 'round-n24/report-referee-n24b.md', "U20's (E3) is wider in R, up to twelve other elements; the text sends R ≥ 8 to \"every other structure\". U20 made its 4614 exact with its Statements 13, 14 and (B7); the text has no counterpart"),
 (E + 'round-n24/report-referee-n24b.md', "17440, 14926, 12352, 11016, 12870, 2048. Nothing above 17440."),
 (E + 'round-n24/report-referee-n24b.md', "did not try to carry U20's argument over"),
 (E + 'round24b/brief-twenty-four-b-COMMON.md', "more than t signings at 7 leave none at a power of 5"),
 (E + 'round24b/brief-twenty-four-b-COMMON.md', "the structures of 5 sorted below 10296"),
 (E + 'round22/u20/result.final.md', "the 197 structures"),
 (E + 'round-n24/n24/tab24.out', "number of structures under rule E: 22"),
 (E + 'round-n24/n24/result.final.md', "30928, 30784, 29800, 29056, 28936, 28552, 28216, 27616, 27256, 27144, 27096, 26984, 26696"),
 (E + 'round-n24/n24/result.final.md', "17440 = 15384 + 2056, two multisets"),
 (E + 'round22/u20/result.final.md', "one sign v on the four single elements of the first group, −v on its class of thirteen, one sign on the second group"),
]
Q.append((E + 'fifteen/t15/result.final.md', "For every multiset B of fifteen elements: |N(B)| ≤ 1202"))
Q.append((E + 'fifteen/t15/result.final.md', "So |N(B)| ≤ 924 + 254 + 20 + 6 = 1204"))
Q.append((E + 'rows18/r14a/result.final.md', "Let ζ be a signing of a multiset D of r ≤ 7 elements that is bad at some e″ ≥ 1 all of whose prime factors are at least 7. Then σ(ζ) = 0 (so r is even), or r = 7, ζ has seven equal signs"))
Q.append((E + 'round-n24/report-referee-n24b.md', "two odd full groups at the second level of 5"))
Q.append((E + 'round-n24/report-referee-n24b.md', "10 structures, 4 each"))
Q.append((E + 'round-n24/report-referee-n24b.md', "= Tool 1 + a each time"))
Q.append((E + 'rows18/r14a/result.final.md', "sixteen elements in one group of 5 with classes of both parities"))
Q.append((E + 'rows18/r14a/result.final.md', "If two of these five classes have 3 or 5 elements together, then |N′(A)| ≤ 8"))
Q.append((E + 'round22/r18a/result.final.md', "twenty elements in one group of 5 with a class of three"))
Q.append((E + 'round22/r18a/result.final.md', "R16a's Lemma V18 is the like for eighteen elements"))
Q.append((E + 'round22/r18a/result.final.md', "η = t on the classes of three and −t on the classes of four"))
Q.append((E + 'round24b/report-referee-h24a.md', 'I assumed the text wrong and did not break my part.'))
Q.append((E + 'round24b/report-referee-h24b.md', 'Briefed to assume the text wrong, I found no gap in my part and no number that differs.'))
Q.append((E + 'fifteen/t15/result.final.md', '|N_7(B)| ≤ 254'))
Q.append((E + 'fifteen/t15/result.final.md', '|N_11(B)| ≤ 20'))
Q.append((E + 'fifteen/t15/result.final.md', '|N_13(B)| ≤ 6'))
Q.append((E + 'rows18/r14a/result.final.md', 'at most 8 signings of A outside F_0(A) are bad at some e prime to 15'))
Q.append((E + 'round22/w18/result.final.md', 'twelve elements: N_5 and N_7 by the sum'))
Q.append((E + 'round-n24/n24/result.final.md', 'The signings of A outside F_0(A) that are bad at some 5^k·m with k a live level of 5 for A and m prime to 15 number at most 32 (fourteen), 128 (sixteen)'))
Q.append((E + 'round-n24/n24/result.final.md', 'if neither 7 nor 11 has a live level for B, A(B) = ∅'))
Q.append((E + 'round-n24/n24/result.final.md', '2016 unless B is one of the four full groups of (A7)'))
Q.append((E + 'round-n24/n24/result.final.md', 'Without the two propositions (b) has 28584, 27904, 27368, 27126 for the four lists with a class of twelve or more'))
Q.append((E + 'round-n24/n24/result.final.md', 'every other structure: at most 10296 + 14572 = 24868'))
Q.append((E + 'round-n24/n24/result.final.md', 'two full groups (3,1^10), (1^11) at the second level of 11'))
Q.append((E + 'round-n24/n24/result.final.md', 'if B is not heavy: at most 15384 + 8 under Lemma E24, 12870 + 16 + 8 under Lemma O24, and 10296 + 1202 + 330 + 26 + 8 otherwise'))
Q.append((E + 'round22/u20/result.final.md', '≤ 4100 + |A(B)|'))
Q.append((E + 'round24/plan/plan24.md', 'Lemma H24 (the trade)'))
Q.append((E + 'round24/plan/plan24.md', 'a bound for the multisets that are not heavy (the like of 7998, better of 4614)'))
Q.append((E + 'round24/plan/plan24.md', "the like of U20's 4614 for twenty-four"))
Q.append((E + 'round24/plan/plan24.md', 'would close only for the lists whose N′ is at most 28804'))
Q.append((E + 'round24b/brief-twenty-four-b-COMMON.md', "the main row closes by single bounds if |Z(C)| ≤ 33240 for B not heavy (N24 (c)'s 24868 with N22's 8206)"))
Q.append((E + 'round24b/brief-twenty-four-b-COMMON.md', '13068 + 24868 = 37936 against 39722'))
Q.append((E + 'round24b/brief-twenty-four-b-COMMON.md', 'at least 32256'))
Q.append((E + 'rows18/r14a/result.final.md', 'ζ has seven equal signs and D is one full group (1^7) at some level j of 7 with 7^j | e″'))
for num in (15384, 14400, 14336, 13500, 13440, 12870, 10296, 9240, 8960, 8820, 8400): Q.append((E + 'round-n24/n24/tab24.out', ': %d' % num))
res = open('result.md').read().replace('**', '')
bad = 0
for f, q in Q:
    src = open(f).read().replace('**', '')
    insrc = q in src; intext = q in res
    print('%s | in its source: %s | in result.md: %s | %s' % (f.replace(E, ''), insrc, intext, q[:70]))
    if not insrc: bad += 1
    if not intext and q != "For every multiset B of fifteen elements: |N(B)| ≤ 1202" and not q.startswith(': ') and 'two multisets' not in q and 'one sign v on' not in q and 'rule E: 22' not in q and '197' not in q: print('   NOTE: not word for word in result.md')
print('quotations not found in their source: %d' % bad)
assert bad == 0
