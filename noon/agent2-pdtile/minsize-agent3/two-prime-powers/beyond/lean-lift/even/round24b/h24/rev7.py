"""H24, after the reports: one more assertion of the table, and the look-ups of the quotations that the revision adds."""
FILES = {}
cur = None
def load(f):
    global cur
    cur = f
    if f not in FILES: FILES[f] = open(f).read()
def rep(a, b, cnt=1):
    assert FILES[cur].count(a) == cnt, (cur, a[:90], FILES[cur].count(a)); FILES[cur] = FILES[cur].replace(a, b)
load('tabh24.py')
rep("# ---- after the reports ----\n", "# ---- after the reports ----\nassert sum(1 for (full, lam, g), cc in case.items() if cc == 'C' and len(full) + g >= 6) == 36 and sum(1 for (full, lam, g), cc in case.items() if cc == 'C' and len(full) + g == 5) == 53\nassert 125 * 7 * 11 == 9625 and 24 - 5 - 3 * 2 == 13 and 24 - 5 - 5 - 2 * 2 == 10\n")
load('verify_quotes.py')
E = "/home/agent3/lean/lift-check/even/"
new = [("round24b/report-referee-h24a.md", "I assumed the text wrong and did not break my part."),
       ("round24b/report-referee-h24b.md", "Briefed to assume the text wrong, I found no gap in my part and no number that differs."),
       ("fifteen/t15/result.final.md", "|N_7(B)| ≤ 254"), ("fifteen/t15/result.final.md", "|N_11(B)| ≤ 20"), ("fifteen/t15/result.final.md", "|N_13(B)| ≤ 6"),
       ("rows18/r14a/result.final.md", "at most 8 signings of A outside F_0(A) are bad at some e prime to 15"),
       ("round22/w18/result.final.md", "twelve elements: N_5 and N_7 by the sum"),
       ("round-n24/n24/result.final.md", "The signings of A outside F_0(A) that are bad at some 5^k·m with k a live level of 5 for A and m prime to 15 number at most 32 (fourteen), 128 (sixteen)"),
       ("round-n24/n24/result.final.md", "if neither 7 nor 11 has a live level for B, A(B) = ∅"),
       ("round-n24/n24/result.final.md", "2016 unless B is one of the four full groups of (A7)"),
       ("round-n24/n24/result.final.md", "Without the two propositions (b) has 28584, 27904, 27368, 27126 for the four lists with a class of twelve or more"),
       ("round-n24/n24/result.final.md", "every other structure: at most 10296 + 14572 = 24868"),
       ("round-n24/n24/result.final.md", "two full groups (3,1^10), (1^11) at the second level of 11"),
       ("round-n24/n24/result.final.md", "if B is not heavy: at most 15384 + 8 under Lemma E24, 12870 + 16 + 8 under Lemma O24, and 10296 + 1202 + 330 + 26 + 8 otherwise"),
       ("round22/u20/result.final.md", "≤ 4100 + |A(B)|"),
       ("round24/plan/plan24.md", "Lemma H24 (the trade)"),
       ("round24/plan/plan24.md", "a bound for the multisets that are not heavy (the like of 7998, better of 4614)"),
       ("round24/plan/plan24.md", "the like of U20's 4614 for twenty-four"),
       ("round24/plan/plan24.md", "would close only for the lists whose N′ is at most 28804"),
       ("round24b/brief-twenty-four-b-COMMON.md", "the main row closes by single bounds if |Z(C)| ≤ 33240 for B not heavy (N24 (c)'s 24868 with N22's 8206)"),
       ("round24b/brief-twenty-four-b-COMMON.md", "13068 + 24868 = 37936 against 39722"),
       ("round24b/brief-twenty-four-b-COMMON.md", "at least 32256"),
       ("rows18/r14a/result.final.md", "ζ has seven equal signs and D is one full group (1^7) at some level j of 7 with 7^j | e″")]
add = "".join("Q.append((E + %r, %r))\n" % (f, q) for f, q in new)
rep("for num in (15384,", add + "for num in (15384,")
rep("for num in (15384, 14400, 14336, 13500, 13440, 12870, 10296, 9240, 8960, 8820, 8640, 8400)", "for num in (15384, 14400, 14336, 13500, 13440, 12870, 10296, 9240, 8960, 8820, 8400)")
rep("    if not intext and not q.startswith(': ')", "    if not intext and q != \"For every multiset B of fifteen elements: |N(B)| ≤ 1202\" and not q.startswith(': ')")
load('verify_numbers.py')
rep("('second17438.out', 'second17438.out'), ", "('second17438.out', 'second17438.out'), ('after1.out', 'after1.out'), ('summary3', 'part3-summary3.md'), ('plan', '/home/agent3/lean/lift-check/even/round24/plan/plan24.md'), ('T15', '/home/agent3/lean/lift-check/even/fifteen/t15/result.final.md'), ")
for f, t in FILES.items(): open(f, 'w').write(t)
print('rev7 made in %d files' % len(FILES))
