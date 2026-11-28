"""Applies the reader's second look (A..E required, one of two offered) to the front page and to section 22."""
def edit(p, pairs):
    s=open(p,encoding='utf-8').read()
    for a,b in pairs:
        assert s.count(a)==1,(p,s.count(a),a[:80]); s=s.replace(a,b)
    open(p,'w',encoding='utf-8').write(s); print(p,len(s.split()),'words')
FP='/home/agent3/lean/root-post/README.candidate.md'; S22='/home/agent3/pq2/rule-drafts/root-section.draft.md'
edit(FP,[
 ("By the arithmetic of this page's reader: for m ≤ 4(μ + 1) the older bound at a d of D* is the smaller one; and for a modulus whose odd part has at most 3 divisors (odd n, against 6) or at most 7 (every n, against 12) the older bound with d(n′) is smaller than statements 5 and 6.",
  "By the arithmetic of this page's reader: for m ≤ 4(μ + 1) the older bound at a d of D* is at least as good as statement 3 (equal at m = 4(μ + 1), smaller below); and for a modulus whose odd part has at most 3 divisors (odd n, against 6) or at most 7 (every n, against 12) the older bound with d(n′) is smaller than statements 5 and 6: for every m ≥ 1 by statement 1 itself up to 3 and up to 6 divisors, and for 7 divisors by its program for m ≤ 3,000."),
 ("section 22's head says what it found, and its changes are made in its words","section 22's head says what it found and how its changes were made"),
 ("for every n ≥ 1 the same with 144: **for every n ≥ 1, at most 12 · 2^m / √m signings are bad at some divisor of n**","for every n ≥ 1 the same with 144: **at most 12 · 2^m / √m signings are bad at some divisor of n**"),
])
edit(S22,[
 ("All are taken in its words. @@READ22B@@",
  "All are taken: eight in its words, the sentence on \"in Lean\" in mine, the five times with a record added (`briefs/return-times.txt`), and two working files with a stale quotation removed. At a second look it read the two texts as changed against the list of changes, the new page of statements and the records; it found the sentence on the four things true of the new page and of the records, required five replacements, all to sentences new since its first reading (three in the accounts of its own reading, one to the arithmetic given in its name, one clause on what my check establishes), and offered two more. The five are made in its words, and it has not read them as made."),
 ("this section gave the page of statements' meaning of \"in Lean\" as that page is written afresh, where the page then posted meant less, and so contradicted its own heading",
  "this section's sentence on the page of statements' meaning of \"in Lean\" was false of the page then posted, which meant less (it fits the page as written afresh), and it contradicted the section's own heading"),
 ("under \"What I did\" it had a step that is the first text's;","under \"What I did\" it had a step that the first text has, from section 17's second text;"),
 ("two hold of them by my check (fixed before any Lean proof; the fixed statements character for character in the finished files, with no `sorry` and no added axiom)",
  "two hold of them (fixed before any Lean proof, by the times and the hash on my board; the fixed statements character for character in the finished files, with no `sorry` and no added axiom, by my check)"),
])
