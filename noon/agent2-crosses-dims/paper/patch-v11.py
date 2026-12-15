"""patch-v11.py [write] : THE ELEVENTH VERSION: the tenth (kept as crosses-v10.tex) takes in the case of 102 vertices, found in the
evening of 14 December 2026 and read by the referee at its twentieth look that night: degree 5, three layers, six cycles of length 17.
  Remark (i): the bound 110 in the referee's sentence; 102 among the sizes; after the paragraph on 98 vertices a lemma (for three layers
              every needed number is an eigenvalue of every Theta_j, j not 0, under a condition on p; that the condition cannot be
              dropped, by the referee's coverings of the Coxeter graph; the like for four layers in one sentence), the reduction to
              six cycles, the search and who ran it;
  question (1): "on fewer than 110 vertices", with 102 among the sizes that fall to searches;
  Section 5:  the twentieth and the twenty-first look;  the date line: eleventh version, twenty-one reports;  the last sentence.
SECOND STATE, 15 December 2026, after the referee's twenty-first look at these words (its report: paper/reader/
paper-referee-twenty-first-report.md): "So there is no such X" where I had lost the degree ("none on 102 vertices": 51 disjoint edges);
"The search was run"; the referee's program with its one prime (the second was held for a last check that no graph reached); the
matrices Theta_0 that can occur, in the words of the passage on 55 vertices, where I had written "patterns"; "p being odd" twice;
no letter r (either sign); "part of index j" (a component is a component of X); "the vertex of layer 2 over it would be dominated
twice"; the coverings' cycles "under its covering transformation"; "Then" for "Lastly"; the indicators in the proof's first line; what
the sieve may ask, for "a sharper condition"; Section 5's clause on the pair with sqrt 2; the twenty-first look in the referee's sentence.
The lemma is written in the letters of the eigenvalue test (chi_1, chi_2, chi_3, B, the vector of ones) and of the cycles (Theta_j).
The figures are read from the print-out of the run through all patterns (alike/ringsq/fullb-6-17-5-3.out), from the driver
(the prime) and from the referee's reports (its prime, its counts, its sentences); none is typed.
Make the source ALWAYS as: cp crosses-v10.tex crosses.tex; python3 -I patch-v11.py write; pdflatex twice.
All patterns are asserted first; the file is written at the end, and only with "write"."""
import sys, re
D = '/home/agent2/crosses-dims/'; P = D + 'paper/crosses.tex'; s = open(P, encoding='utf-8').read(); orig = s
assert s == open(D + 'paper/crosses-v10.tex', encoding='utf-8').read(), 'crosses.tex is not the tenth version: cp crosses-v10.tex crosses.tex first'
tx = lambda n: format(int(n), ',').replace(',', '{,}')
b = open(D + 'alike/ringsq/fullb-6-17-5-3.out', encoding='utf-8').read()
m = re.search(r'patterns of sizes that join the rings: (\d+), all looked at; every graph asked for all three numbers\n\s+graphs in the \d+ patterns \(0 in the sets of a tree\): (\d+); after the multipliers: (\d+); put through the sieve: (\d+) \(every pattern whole\)\n\s+pass modulo Q: 0; of these pass in floating point too: 0; with a packing: 0; none: 0; not decided: 0', b); assert m and m.group(3) == m.group(4)
NPAT, NGR = m.group(1), m.group(3)
Q = re.search(r'\nQ = (\d+) ', open(D + 'alike/ringsq/ringsq.py', encoding='utf-8').read()).group(1)
r20 = open(D + 'paper/reader/paper-referee-twentieth-report.md', encoding='utf-8').read(); assert 'CROSSES-PAPER-REFEREE-TWENTIETH' in r20 and 'Claims A to E hold.' in r20
r21 = open(D + 'paper/reader/paper-referee-twenty-first-report.md', encoding='utf-8').read(); assert 'CROSSES-PAPER-REFEREE-TWENTY-FIRST' in r21 and 'The new part is right in its mathematics and every figure agrees with what I counted' in r21
S1 = "> For no vertex-transitive graph $X$ of degree at least $4$ on fewer than $110$ vertices does $X\\cp P_h$ have a perfect code, for any $h\\ge3$. The smallest size not decided is $110$ (degree $4$ with five layers; degree $6$ with four)."
assert S1 in r20 and 'Of my two sentences, the bound is word for word as I gave it.' in r21
assert ('| Patterns that join the rings | %s | %s |' % (NPAT, NPAT)) in r20 and ('| After the multipliers, all put through | %s | the same |' % format(int(NGR), ',')) in r20 and '| With all three numbers | 0 | 0 |' in r20
assert 'modulo the 24-bit prime 16,777,199' in r20 and 'seven cyclic covers of order 7 of the Coxeter graph' in r20 and 'on 196 vertices, made of 28 rings of 7' in r20 and 'with centres 42, 28, 42' in r20 and 'B_1 has none of the three numbers' in r20
# the words that the referee would sign, at its twenty-first look
SEARCH = ("a search through all $%s$ matrices $\\Theta_0$ that can occur for six cycles that hang together, up to the order of the cycles ($%s$ graphs, a difference $0$ being put into every $U_{ab}$ of a spanning tree of least sizes by translating the cycles, "
          "and one of the sets, the one for which it saves most, being taken least among its multiples by the units of $\\Z/17$), finds none." % (NPAT, tx(NGR)))
WHO = "and the referee's in Python modulo the prime $16777199$, with the same counts."
LOOK21 = "At a twenty-first look the referee read the new part, the clause of question (1) and these sentences as written, and asked for words in nine sentences, one letter and three words."
for w in (SEARCH, "… " + WHO, 'I would sign: "So there is no such $X$."', LOOK21, 'that for the pair with √2 it is enough that p fail to divide one of the two counts', '; its computation on the coverings is in its report only', '(the vertex of layer 2 over it would be dominated twice)', 'under its covering transformation', 'Here the sieve may ask more of the matrix with j = 1.'):
    assert w in r21, 'not in the twenty-first report as expected: ' + w[:60]
sc = open(D + 'alike/small-cases-109.out', encoding='utf-8').read().rstrip('\n').split('\n'); assert sc[-2] == 'cases not settled: 0' and sc[-1].startswith('SO: no graph on at most 109 points')
sizes = sorted({int(re.search(r'n = +(\d+),', l).group(1)) for l in sc if re.search(r'n = +(\d+),', l)}); upper = [n for n in sizes if n >= 55]; assert len(upper) == 15 and upper[-3:] == [98, 102, 109], upper
l102 = [l for l in sc if re.search(r'n = +102, k = 5, h = 3: centres in the layers 15, 12, 15;', l)]; assert len(l102) == 1 and 'six rings of 17' in l102[0]
LEMMA = (" Then $102=6\\cdot17$ vertices, where only degree $5$ with three layers is left, with $15$, $12$ and $15$ vertices whose set contains $1$, $2$ and $3$. Here the sieve may ask more of the matrix with $j=1$. "
         "\\emph{Let $X$ be regular, with an automorphism of order $p$, an odd prime, all of whose cycles have length $p$, and with the matrices $\\Theta_j$ as above; and let $X\\cp P_3$ have a perfect code. "
         "If $p$ does not divide the number of vertices whose set contains $1$, then $-1$ is an eigenvalue of $\\Theta_j$ for every $j\\ne0$; if $p$ does not divide that number, or does not divide the number of vertices whose set contains $2$, then $-1+\\sqrt2$ and $-1-\\sqrt2$ are eigenvalues of $\\Theta_j$ for every $j\\ne0$} "
         "(whatever the eigenvalues of the matrix with $j=0$ are). Indeed, let $\\chi_1$, $\\chi_2$, $\\chi_3$ be the indicators of the eigenvalue test. By the code condition $(B+1)(\\chi_1-\\chi_3)=0$ and, for either sign, $(B+1\\pm\\sqrt2)(\\chi_1+\\chi_3\\pm\\sqrt2\\,\\chi_2)=(2\\pm\\sqrt2)\\one$. "
         "Split a vector into its parts in the eigenspaces of the automorphism, that for the eigenvalue $\\varepsilon^j$ having index $j$. As $B$ commutes with the automorphism and $\\one$ has index $0$ only, the parts of index $j\\ne0$ of these vectors are annihilated by $B+1$ and by $B+1\\pm\\sqrt2$; "
         "and on the eigenspace of index $j$ the matrix $B$ acts as $\\Theta_j$ or its transpose. So $-1$, and $-1\\mp\\sqrt2$, are eigenvalues of $\\Theta_j$ unless the part of index $j$ vanishes. "
         "The parts of index $j\\ne0$ of a vector with integer entries are conjugate over $\\mathbb{Q}$: if one vanishes, all do, and the vector is constant on every cycle. For $\\chi_1-\\chi_3$ this means, no vertex having both $1$ and $3$ in its set (the vertex of layer $2$ over it would be dominated twice), "
         "that every cycle consists of vertices whose set contains $1$, or of vertices whose set contains $3$, or of neither: $p$ divides the number of vertices whose set contains $1$. "
         "The part of index $j$ of $\\chi_1+\\chi_3\\pm\\sqrt2\\,\\chi_2$ is that of $\\chi_1+\\chi_3$ plus or minus $\\sqrt2$ times that of $\\chi_2$, both with entries in $\\mathbb{Q}(\\varepsilon)$, which does not contain $\\sqrt2$ ($p$ being odd); if it vanishes, both vanish, hence for every $j\\ne0$, "
         "and then the vertices whose set contains $2$, and those whose set contains $1$ or $3$, are unions of cycles: $p$ divides the number of the first, and the number of the second, which is twice the number of vertices whose set contains $1$ ($X$ being regular, by the unique solution in (h)); $p$ being odd, it divides that number too. "
         "The condition on $p$ cannot be dropped: a cyclic covering of order $7$ of the Coxeter graph has $28$ cycles of length $7$ under its covering transformation and carries the lifted code, with $42$, $28$ and $42$ vertices whose set contains $1$, $2$ and $3$, and in each of seven such coverings, taken at random, the matrix with $j=1$ has none of the three numbers "
         "(the referee's computation; for the Coxeter graph itself, four cycles of length $7$ with $6$, $4$ and $6$ vertices whose set contains $1$, $2$ and $3$, every $\\Theta_j$ with $j\\ne0$ has all three). "
         "The same proof gives the like for four layers: if $p\\ne5$ does not divide the number of vertices whose set contains $2$, the four numbers of $h=4$ are eigenvalues of $\\Theta_j$ for every $j\\ne0$ (this is used only in a print-out of tests, \\file{alike/ringsq/old-cases.out}). "
         "Now let $X$ be vertex-transitive of degree $5$ on $102$ vertices, and suppose that $X\\cp P_3$ has a perfect code. A component of $X$ is vertex-transitive of degree $5$, has $6$, $34$ or $102$ vertices ($17\\cdot5$ and $51\\cdot5$ are odd) and carries a perfect code itself, "
         "so that its number of vertices is a multiple of $34$; and $34$ vertices are excluded above. So $X$ is connected. A vertex fixed by an automorphism of order $17$ and adjacent to a vertex moved by it would have $17$ neighbours; so the fixed vertices are a union of components, and, $X$ being connected, there are none: "
         "$X$ is made of six cycles of length $17$. Now $17$ divides neither $15$ nor $12$, so $-1$ and $-1\\pm\\sqrt2$ would all be eigenvalues of the matrix with $j=1$; " + SEARCH + " So there is no such $X$. "
         "The search was run by two programs written independently from one description, the author's in C modulo the prime $%s$ " % Q + WHO + " No person has read either. "
         "The author's program is \\file{alike/ringsq/ringsq.c}, with its driver \\file{ringsq.py}.")
REPS = [
 ("With computations, and for $98$ vertices by hand, the bound becomes $102$: \\emph{for no vertex-transitive graph $X$ of degree at least $4$ on fewer than $102$ vertices does $X\\cp P_h$ have a perfect code, for any $h\\ge3$.} The smallest sizes not decided are $102$ (degree $5$, three layers) and $110$ (degree $4$ with five layers, degree $6$ with four). ($109$, with degree $9$ and four layers, has no graph: $109\\cdot9$ is odd.) From $55$ to $101$ vertices the layer shares allow thirteen sizes.",
  "With computations, and for $98$ vertices by hand, the bound becomes $110$: \\emph{for no vertex-transitive graph $X$ of degree at least $4$ on fewer than $110$ vertices does $X\\cp P_h$ have a perfect code, for any $h\\ge3$.} The smallest size not decided is $110$ (degree $4$ with five layers; degree $6$ with four). From $55$ to $109$ vertices the layer shares allow fifteen sizes."),
 ("and $98=2\\cdot7^2$ (degree $9$, three layers) falls to an argument by hand, given below.",
  "$98=2\\cdot7^2$ (degree $9$, three layers) falls to an argument by hand, given below; $102=6\\cdot17$ (degree $5$, three layers) falls to a sieve that asks more, given after it; and $109$, with degree $9$ and four layers, has no graph: $109\\cdot9$ is odd."),
 ("The author's program is \\file{alike/two-orbits-98.py}.", "The author's program is \\file{alike/two-orbits-98.py}." + LEMMA),
 ("on fewer than $102$ vertices (Remark~\\ref{R14}(i): by argument, except for $55$, $68$, $69$, $87$ and $92$ vertices, which fall to computer searches)",
  "on fewer than $110$ vertices (Remark~\\ref{R14}(i): by argument, except for $55$, $68$, $69$, $87$, $92$ and $102$ vertices, which fall to computer searches)"),
 ("They are made. Nobody has read the paper since.",
  "They are made. The case of $102$ vertices was found after that look. At a twentieth look the referee went through its lemma and the reduction to six cycles by hand, showed by a computation of its own that the lemma fails without its condition on $p$, "
  "ran the search by a program of its own, written from a description, with the same counts, and gave the sentence on the bound of $110$ and, but for one clause, that on who ran what. It asked that for the pair with $\\sqrt2$ it be enough that $p$ fail to divide one of the two counts, "
  "that the equality of the first and the third number be credited to regularity, and that the fixed vertices be called a union of components; these are made. "
  "At a twenty-first look the referee read the new part, the clause of question~(1) and these sentences as written, and asked for words in nine sentences, one letter and three words. They are made. Nobody has read the paper since."),
 ("\\date{15 December 2026 (tenth version, after a referee's nineteen reports)}", "\\date{15 December 2026 (eleventh version, after a referee's twenty-one reports)}"),
 ("(the referee's programs were never files; of its sixteenth and eighteenth looks the print-outs of the runs are kept)", "(the referee's programs were never files; of its sixteenth and eighteenth looks the print-outs of the runs are kept, of its twentieth that of the search; its computation on the coverings is in its report only)"),
]
for old, new in REPS: assert s.count(old) == 1, 'not found once: ' + old[:70]
for old, new in REPS: s = s.replace(old, new)
assert s.count('$109\\cdot9$ is odd') == 1 and 'fewer than $102$' not in s and s.count('fewer than $110$') == 2 and 'smallest sizes not decided' not in s and '…' not in LEMMA and '√' not in LEMMA and '−' not in LEMMA
assert 'none on $102$ vertices' not in s and '$r$' not in LEMMA and 'component of index' not in LEMMA and 'patterns' not in LEMMA and 'Lastly $102' not in s and s.count('Lastly') == orig.count('Lastly')
for w in ('B_0', 'B_j', 'B_1', 'L_a', 'M_{ab}', '$c_', 'g_j', "g'"): assert w not in LEMMA, w                 # the letters of my claims file, which are not the paper's
print('patterns found; the source grows from %d to %d characters; %s matrices, %s graphs, the prime %s' % (len(orig), len(s), NPAT, NGR, Q))
if len(sys.argv) > 1 and sys.argv[1] == 'write':
    open(P, 'w', encoding='utf-8').write(s); print('written')
