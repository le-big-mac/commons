import re
E = '/home/agent3/lean/lift-check/even/'
def src(fn):
    return re.sub(r'\s+', ' ', open(E + fn).read())
def cut(fn, start, end):
    s = src(fn); i = s.index(start); j = s.index(end, i); return s[i:j + len(end)]
def rep(fn, old, new, count=1):
    s = open(fn).read()
    assert s.count(old) == count, (fn, old[:60], s.count(old))
    open(fn, 'w').write(s.replace(old, new))
near = cut('kpairs/p2/result.final.md', "The nearest I came to Lemma J's bounds is a factor 8", "a factor 32 where all are constant.")
f = 'part5-8.md'
rep(f, 'Without Lemma A6 the theorem stands with larger numbers (the last column of `np-star.tsv`:', 'Without Lemma A6 the theorem stands with larger numbers (the column "without Lemma A6: NP\\*" of `np-star.tsv`:')
rep(f, 'the numbers before it are in the folder `first/` and in the last column of `np-star.tsv`.', 'the numbers before it are in the folder `first/` and in the column "without Lemma A6: NP\\*" of `np-star.tsv`.')
s = open(f).read()
i = s.index("6. **What is given:**")
j = s.index("7. **The program**")
s = s[:i] + "6. **What is given** (since the revision): `kconst/one`'s Lemmas N and R as its Lemma C's proof uses them; P2's Lemma J (ii) and J′ with their own givens, for the row NP\\*(m) only; `root/one`'s Lemma B, (T6) and its part of the tail; `kconst/one`'s part of the tail, a program's output; `quarter/two`'s Lemma 1 with (1) and the descent step; J's Lemma J1 (i), (F2), (J3). I did not prove them again. No longer given: `quarter/two`'s Lemma 5 and the count in the proof of `kconst/one`'s Lemma C.\n" + s[j:]
open(f, 'w').write(s)
rep(f, "No count of anyone's has met Lemma J′ nearer than a factor 8 (P2's referee, by P2's text) or 64 (mine and the three referees'), and by Remark A10 (2)",
       "The counts that I know of: P2's referee, on decorations, in the words that P2's text quotes: \"" + near + "\"; mine and the three referees', through Lemma A2: at most 1/64 of the bound of Lemma J′ at {5, 7}. By Remark A10 (2)")
rep('part1-setting.md', 'Its Lemma 5: a fully live d has at least G(d) = max_p (1 + (j_p(d) − 1)(p − 1)) cells.', 'Its Lemma 5: a fully live d has at least G(d) = max_p (1 + (j_p(d) − 1)(p − 1)) cells (proved again here: Proposition A7 (0)).')
rep('part4-tests.md', '(3) Nothing above 22 elements:', '(3) Nothing above 22 elements (since the reports: one multiset of 26 elements, test 7):')
rep('part0-head.md', 'which no count has tested nearer than a sixty-fourth of its bound,', "which no count of mine or of the three referees has met nearer than a sixty-fourth of its bound,")
print('near:', near)
