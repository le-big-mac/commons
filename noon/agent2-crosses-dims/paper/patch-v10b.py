"""patch-v10b.py [write] : the tenth version, as it stood after the referee's fifteenth look, takes in the case of 55 vertices (found on
14 December 2026 after that look; the referee's sixteenth look was on it, its seventeenth on these words): five cycles of length 11,
degree 6, four layers; AND THE CASE OF 98 VERTICES (found that evening; the referee's eighteenth look was on it): degree 9, three
layers, by hand, with a search beside it.  So the bound is 102.
  Remark (i): the bound 98 without the exception, in the referee's sentence; 55 among the sizes that fall to a sieve; the reduction to
              cycles and the sieve said with their conditions (the referee's sentences of its seventeenth look); the trace identity and the
              multipliers, in the letters of the statement on two cycles (Theta_j, U_ab, and nu_1, nu_2, mu for what the claims file
              called p_1, p_2, f, which clashed; no letters for the traces of Theta_0 and for the number of cycles); the counts; who ran what;
  question (1): "on fewer than 98 vertices" without "except possibly on 55";
  Section 5:  the sixteenth and the seventeenth look;  the date line: 15 December, seventeen reports;  the last sentence (the author's
              programs are public; of the referee's runs at its sixteenth look the print-outs).
The figures are read from the print-outs (alike/rings2-5-11-6-4.out, alike/rings2-why-5-11-6-4.out, alike/small-cases-120.out,
alike/two-orbits-98-49.out, alike/two-orbits-98-7x7.out) and from the referee's reports, none is typed; the two sentences that the
referee gave at its eighteenth look (the bound; who ran what on 98 vertices) are read from that report and put into TeX by rule; the referee's sentences are read from its seventeenth report word for word; the clause on
who ran what and the sentences of Section 5 on the sixteenth look are read from paper/sixteenth-look-paper.txt.
crosses.tex is ALWAYS made again from the ninth version: cp crosses-v9.tex crosses.tex; patch-v10.py write; patch-v10b.py write.
All patterns are asserted first; the file is written at the end, and only with "write"."""
import sys, re
D = '/home/agent2/crosses-dims/'; P = D + 'paper/crosses.tex'; orig = s = open(P, encoding='utf-8').read()
tx = lambda n: '{:,}'.format(int(n)).replace(',', '{,}')
S = open(D + 'alike/rings2-5-11-6-4.out', encoding='utf-8').read().rstrip('\n').split('\n')
m = re.fullmatch(r'5 rings of 11 points, 6 neighbours, 4 layers: (\d+) graphs in all, in (\d+) patterns; ruled out by the traces: (\d+) graphs in (\d+) patterns; left: (\d+) graphs in (\d+) patterns, (\d+) after a 1 is put in one set; put through the sieve \(with the F that the traces ask for, where they ask\): (\d+); pass the sieve: 0; with a packing: 0; none: 0; not decided: 0; the least margin by which a graph fails the sieve: ([\d.e+-]+)', S[-1]); assert m, S[-1]
GALL, PALL, GRULED, PRULED, GLEFT, PLEFT, GONE, GTHROUGH, MARGIN = m.groups()
W = open(D + 'alike/rings2-why-5-11-6-4.out', encoding='utf-8').read(); fixed = re.search(r'left: J is fixed: +(\d+) patterns', W).group(1); nocond = re.search(r'no condition: +(\d+) patterns', W).group(1); assert int(fixed) + int(nocond) == int(PLEFT)
sc = open(D + 'alike/small-cases-120.out', encoding='utf-8').read().split('\n'); sizes = sorted(set(int(a) for l in sc for a in re.findall(r'n = +(\d+), k = \d+, h = \d+:', l) if 55 <= int(a) <= 97))
sizes = sorted(set(int(a) for l in sc for a in re.findall(r'n = +(\d+), k = \d+, h = \d+:', l) if 55 <= int(a) <= 101))
assert sizes == [55, 58, 62, 68, 69, 71, 79, 82, 87, 89, 92, 94, 98] and [int(re.search(r'n = +(\d+),', l).group(1)) for l in sc if 'NOT SETTLED' in l][:3] == [102, 110, 110]
NUM = {13: 'thirteen'}[len(sizes)]
# the eighteenth look: the referee's two sentences, and the counts of the two programs
R18 = open(D + 'paper/reader/paper-referee-eighteenth-report.md', encoding='utf-8').read(); Q18 = [l.strip()[2:] for l in R18.split('\n') if l.strip().startswith('> ')]
B18 = [l for l in Q18 if l.startswith('For no vertex-transitive graph X of degree at least 4 on fewer than 102 vertices')]; W18 = [l for l in Q18 if l.startswith('On 98 vertices (degree 9, three layers) the proof is by hand;')]; assert len(B18) == 1 and len(W18) == 1
def tex18(x):          # a sentence of the referee's in plain signs, into TeX: numbers, X, P_h, h >= 3
    x = x.replace('X □ P_h', '@XP@').replace('h ≥ 3', '@H3@').replace('graph X of', 'graph @X@ of')
    x = re.sub(r'(?<![\w@])(\d[\d,]*\d|\d)(?![\w@])', lambda m_: '$' + m_.group(1).replace(',', '{,}') + '$', x)
    return x.replace('@XP@', '$X\\cp P_h$').replace('@H3@', '$h\\ge3$').replace('@X@', '$X$')
BOUND = tex18(B18[0]); i18 = BOUND.index(' The smallest sizes not decided are'); BOUND = '\\emph{' + BOUND[0].lower() + BOUND[1:i18] + '}' + BOUND[i18:]; WHO98 = tex18(W18[0])
assert BOUND.startswith('\\emph{for no vertex-transitive graph $X$ of degree at least $4$ on fewer than $102$ vertices does $X\\cp P_h$ have a perfect code, for any $h\\ge3$.} The smallest sizes not decided are $102$ (degree $5$, three layers) and $110$'), BOUND
T98 = {}
for g_ in ('49', '7x7'):
    l_ = open(D + 'alike/two-orbits-98-%s.out' % g_, encoding='utf-8').read().rstrip('\n').split('\n'); m_ = re.search(r'graphs \(with 0 in T\) looked at: (\d+); with a table of trace -2 and determinant -1: (\d+); with -1 and -1 \+- sqrt 2 among their eigenvalues: 0 ', l_[-2]); assert m_ and 'graphs that have the needed eigenvalues: 0;' in l_[-1]; T98[g_] = m_.group(1)
assert tx(T98['49']) in WHO98 and tx(T98['7x7']) in WHO98 and 'Claims A, B and C hold' in R18 and 'With "of degree at least 4" I sign it, and the bound of 102.' in R18
CLAUSE, SEC5 = [x for x in open(D + 'paper/sixteenth-look-paper.txt', encoding='utf-8').read().split('\n') if x.strip()]
assert 'DRAFT' not in CLAUSE + SEC5 or 'write' not in sys.argv, 'the sentences on the sixteenth look are still drafts'
# the referee's own sentences, from its seventeenth report
R17 = open(D + 'paper/reader/paper-referee-seventeenth-report.md', encoding='utf-8').read(); Q17 = [l.strip()[2:] for l in R17.split('\n') if l.strip().startswith('> ')]
def q(start):
    x = [l for l in Q17 if l.startswith(start)]; assert len(x) == 1, start; return x[0]
Q1 = q('A vertex-transitive graph on a multiple of $p$ vertices'); assert Q1.endswith('the eigenvalues there are …'); Q1 = Q1[:-1].rstrip()
Q2 = q('For $h=3$ and $h=4$ the needed numbers'); assert Q2.endswith('of the matrix with $j=1$, …'); Q2 = Q2[:-1].rstrip()
Q3 = q('(Five cycles, hanging together:'); Q4 = q('… so one set of differences'); Q4 = Q4[1:].strip(); assert Q4.startswith('so one set of differences that has a non-zero element may be taken to contain $1$')
assert 'asked for words in five sentences and for six letters' in R17 and 'by argument below 55; from 55 on with computer searches for 55, 68, 69, 87 and 92 vertices' in R17 and ('none of the four numbers is an eigenvalue of B_0 for %d, of which %s fail the identity and %s have the sum determined' % (int(PRULED) + int(fixed), PRULED, fixed)) in R17
# the referee's sentences of its nineteenth look, word for word but for the letter of the Sylow subgroup (it asked for another than R: Phi)
R19 = open(D + 'paper/reader/paper-referee-nineteenth-report.md', encoding='utf-8').read(); Q19 = [l.strip()[2:] for l in R19.split('\n') if l.strip().startswith('> ')]
def q19(start):
    x = [l for l in Q19 if l.startswith(start)]; assert len(x) == 1, start; return x[0].replace('$R$', '$\\Phi$').replace('\\in R$', '\\in\\Phi$')
N1 = q19('Let $X$ be vertex-transitive of degree $9$ on $98$ vertices, and suppose that'); assert N1.endswith('let $\\Phi$ be …'); N1 = N1[:-1].rstrip()
N2 = q19('Suppose first that some element other than $1$ of'); assert N2.endswith('say of $\\Delta_2$, …'); N2 = N2[:-1].rstrip()
N3 = q19('… and so some $\\varrho'); N3 = N3[1:].strip(); assert N3.startswith('and so some $\\varrho\\in\\Phi$ fixes none of them')
N5 = q19('… and it is not one for the trivial character'); N5 = N5[1:].strip(); N109 = q19('($109$, with degree $9$ and four layers, has no graph:'); assert N109.endswith('is odd).')
assert 'asked for words in eight sentences and for one letter' in R19 and 'by argument, except for 55, 68, 69, 87 and 92 vertices, which fall to computer searches' in R19 and "the referee's programs were never files; of its sixteenth and eighteenth looks the print-outs of the runs are kept" in R19
assert any('n = 109, k = 9, h = 4' in l and 'n k is odd' in l for l in sc)
P98 = ("Now $98=2\\cdot7^2$ vertices, where only degree $9$ with three layers is left. " + N1 + " a Sylow $7$-subgroup of its automorphism group. "
       "The stabiliser in $\\Phi$ of a vertex has at most the order of a Sylow $7$-subgroup of that vertex's stabiliser in the whole group, whose index is $98$; so every orbit of $\\Phi$ has at least $49$ vertices; the orbits of $\\Phi$ have $1$, $7$ or $49$ vertices, so $\\Phi$ has two orbits $\\Delta_1$ and $\\Delta_2$ of $49$ vertices. "
       + N2 + " and let $H$ be the group of all elements of $\\Phi$ that fix every vertex of $\\Delta_2$. It is normal in $\\Phi$, so its orbits in $\\Delta_1$ are blocks of $\\Phi$, of $7$ or of $49$ vertices, and two vertices of one block have the same neighbours in $\\Delta_2$. "
       "All vertices of $\\Delta_1$ have the same number of neighbours in $\\Delta_2$, and every vertex of $\\Delta_2$ has that number of neighbours in $\\Delta_1$, which form a union of blocks: so the number is $0$ or $7$. "
       "If it is $0$, a component of $X$ has at most $49$ vertices, while $D(9,3)=98$ divides its number of vertices. If it is $7$, the neighbours in $\\Delta_1$ of a vertex of $\\Delta_2$ are exactly one block, so the edges between $\\Delta_1$ and $\\Delta_2$ form seven disjoint complete bipartite graphs with $7$ vertices on each side, "
       "whose eigenvalues are $7$, $-7$ and $0$, and the other edges form a graph of degree $2$; by Weyl's inequalities every eigenvalue of $X$ lies in $[5,9]$, $[-2,2]$ or $[-9,-5]$, and $-1-\\sqrt2$ lies in none of them. "
       "Otherwise $\\Phi$ acts faithfully on $\\Delta_1$ and on $\\Delta_2$. An element $\\varsigma$ of order $7$ in the centre of $\\Phi$ then fixes no vertex (its fixed vertices in $\\Delta_i$ form a set that $\\Phi$ preserves), $\\Phi$ permutes the seven orbits of $\\varsigma$ in each $\\Delta_i$ transitively, as a group of order $7$, "
       + N3 + " The group $\\Lambda$ generated by $\\varsigma$ and $\\varrho$ is abelian, and transitive and faithful on each $\\Delta_i$, hence regular on each: an abelian group of order $49$ that acts on $X$ with two orbits. "
       "As in the statement on two cycles, $X$ is then given by sets $U_0=-U_0$, $U_1=-U_1$ (without $0$) and $U_{01}$ in $\\Lambda$, written additively, with $|U_0|=|U_1|=9-|U_{01}|$, and its eigenvalues are those of the $49$ Hermitian matrices $\\Theta_\\vartheta$, one for each character $\\vartheta$ of $\\Lambda$, "
       "with $\\widehat U_0(\\vartheta)$ and $\\widehat U_1(\\vartheta)$ on the diagonal and $\\widehat U_{01}(\\vartheta)$ and its conjugate beside it, where $\\widehat U(\\vartheta)=\\sum_{y\\in U}\\vartheta(y)$; the matrix of the trivial character has the eigenvalues $9$ and $|U_0|-|U_{01}|$. "
       "As $\\sqrt2$ is not in the field of the $49$th roots of unity, $-1+\\sqrt2$ is an eigenvalue of some $\\Theta_\\vartheta$ whose polynomial is $x^2+2x-1$, and then of $\\Theta_{\\vartheta'}$ for every generator $\\vartheta'$ of the group that $\\vartheta$ generates: for these, "
       "$\\widehat U_0+\\widehat U_1=-2$ and $|\\widehat U_{01}|^2+(\\widehat U_0+1)^2=2$. "
       "If $\\vartheta$ has order $7$, with kernel $\\Lambda_0$: Fourier inversion on $\\Lambda/\\Lambda_0$ gives that $U_0$ and $U_1$ together have two elements more in every other coset of $\\Lambda_0$ than in $\\Lambda_0$, so, as $|U_0|\\le8$, $|U_0|=|U_1|=6$ and $|U_{01}|=3$, with no element of $U_0$ or $U_1$ in $\\Lambda_0$; "
       "and the second equation, summed over the six generators (Parseval's identity on $\\Lambda/\\Lambda_0$), says that the numbers of elements of $U_0$ and of $U_{01}$ in the cosets of $\\Lambda_0$ have squares adding to $9$, as the numbers themselves do: "
       "so $U_0$ and $U_1$ have exactly one element in each coset other than $\\Lambda_0$, and the three elements of $U_{01}$ lie in three cosets. "
       "The number $-1$, being rational, is an eigenvalue of $\\Theta_{\\vartheta'}$ either for no generator $\\vartheta'$ of a given cyclic group of characters or for all of them, " + N5 + " "
       "So $(\\widehat U_0+1)(\\widehat U_1+1)=|\\widehat U_{01}|^2$ would hold for all generators of another such group. If that group has order $7$, with kernel $\\Lambda_1\\ne\\Lambda_0$, the sum over its six generators reads: $7$ times a whole number, less $49$, equals $7$ times a whole number, less $9$ "
       "(the whole numbers count pairs of elements of $U_0\\cup\\{0\\}$ and $U_1\\cup\\{0\\}$, and of $U_{01}$ with itself, in the same coset of $\\Lambda_1$). "
       "If $\\Lambda$ is cyclic and the group has order $49$, the sum over all characters that are not trivial on $\\Lambda_0$ reads, by the shape just found: $49$ times a whole number equals $126$ (the whole number is one less than the number of common elements of $U_0\\cup\\{0\\}$ and $U_1\\cup\\{0\\}$). Neither can be. "
       "There remains $\\Lambda$ cyclic and $\\vartheta$ of order $49$: then Fourier inversion gives that $U_0$ and $U_1$ both consist of the six elements of order $7$, so $|U_{01}|=3$, and the matrices of the characters of order $7$ have the eigenvalues $6\\pm|\\widehat U_{01}|\\ge3$, that of the trivial character $9$ and $3$, the others $-1\\pm\\sqrt2$: again $-1$ is missing. So there is no such code. "
       + WHO98 + " The author's program is \\file{alike/two-orbits-98.py}.")
REPS = [
 ("\\date{14 December 2026 (tenth version, after a referee's fifteen reports)}", "\\date{15 December 2026 (tenth version, after a referee's nineteen reports)}"),
 ("Below $98$ vertices the layer shares leave only $55$ vertices (degree $6$, four layers) open; the next open cases are $98$ (degree $9$, three layers) and $102$ (degree $5$, three layers). Of the others, $58$, $62$, $82$ and $94$ are twice a prime and fall to the statement on two cycles; $71\\cdot7$ is odd; $79$ and $89$ are primes; and $68=4\\cdot17$, $69=3\\cdot23$, $87=3\\cdot29$, $92=4\\cdot23$ (and $116=4\\cdot29$) fall to a sieve.",
  "With computations, and for $98$ vertices by hand, the bound becomes $102$: " + BOUND + " " + N109[:-2] + ".) From $55$ to $101$ vertices the layer shares allow " + NUM + " sizes. Of these, $58$, $62$, $82$ and $94$ are twice a prime and fall to the statement on two cycles; $71\\cdot7$ is odd; $79$ and $89$ are primes; $68=4\\cdot17$, $69=3\\cdot23$, $87=3\\cdot29$, $92=4\\cdot23$ (and $116=4\\cdot29$) fall to a sieve; so does $55=5\\cdot11$ (degree $6$, four layers), after two further remarks; and $98=2\\cdot7^2$ (degree $9$, three layers) falls to an argument by hand, given below."),
 ("An automorphism of order $p$ has its cycles of length $p$ in a union of components, and the eigenvalues there are those of $p$ Hermitian matrices over $\\mathbb{Q}(\\varepsilon)$, with one row for each such cycle, conjugate for $j\\ne0$. So each needed number must be an eigenvalue of the matrix with $j=0$ or a root of the characteristic polynomial of the matrix with $j=1$, and for these $p$, $k$ and $h$ no graph of at most four such cycles passes",
  Q1 + " those of $p$ Hermitian matrices $\\Theta_j$ over $\\mathbb{Q}(\\varepsilon)$, $j\\in\\Z/p$, with one row for each such cycle, conjugate for $j\\ne0$. As for two cycles: with the vertices of the $a$th cycle named $(x,a)$, $x\\in\\Z/p$, so that the automorphism adds $1$ to $x$, "
  "and with $U_{ab}$ the set of the differences $y-x$ for adjacent vertices $(x,a)$ and $(y,b)$ (so that $U_{ba}=-U_{ab}$, no $U_{aa}$ contains $0$, and for each $a$ the sizes $|U_{ab}|$ add to $k$), the entry of $\\Theta_j$ in row $b$ and column $a$ is $\\widehat U_{ab}(j)$. "
  + Q2 + " and for $p=17$, $23$ and $29$, with these $k$ and $h$, no graph of at most four such cycles passes"),
 ("so that $115=5\\cdot23$ falls too.",
  "so that $115=5\\cdot23$ falls too. For $55=5\\cdot11$ that program would have to go through $" + tx(GALL) + "$ graphs of five cycles of length $11$, too many for it. " + Q3 + " Two remarks reduce them. "
  "First, let $X$ consist of such cycles, and suppose that there is one needed number fewer than there are cycles and that none of them is an eigenvalue of $\\Theta_0$; let $\\nu_1$ be their sum and $\\nu_2$ the sum of their squares. "
  "For $j\\ne0$ they are eigenvalues of $\\Theta_j$, whose one further eigenvalue is $\\operatorname{tr}\\Theta_j-\\nu_1$, so that $\\operatorname{tr}\\Theta_j^2=\\nu_2+(\\operatorname{tr}\\Theta_j-\\nu_1)^2$. "
  "Summed over all $j\\in\\Z/p$, the numbers $\\operatorname{tr}\\Theta_j$, $(\\operatorname{tr}\\Theta_j)^2$ and $\\operatorname{tr}\\Theta_j^2$ give $0$, $p\\sum_x\\mu(x)^2$ and $p$ times the sum of the sizes of all the sets $U_{ab}$, which is $k\\,|V(X)|$ (Parseval's identity), "
  "where $\\mu(x)$ is the number of $a$ with $x\\in U_{aa}$. Hence\n"
  "\\[p\\sum_x\\mu(x)^2=k\\,|V(X)|-\\operatorname{tr}\\Theta_0^2+(\\operatorname{tr}\\Theta_0)^2-2\\nu_1\\operatorname{tr}\\Theta_0-(p-1)(\\nu_2+\\nu_1^2),\\]\n"
  "and $\\sum_x\\mu(x)^2$ must be a whole number, not less than $\\operatorname{tr}\\Theta_0$ and of its parity (as $\\mu(x)^2\\ge\\mu(x)$, with the same parity, and the $\\mu(x)$ add to $\\operatorname{tr}\\Theta_0$). "
  "For $p=11$, five cycles, $k=6$ and $h=4$ (where $\\nu_1=-4$ and $\\nu_2=10$) this fails for $" + PRULED + "$ of the $" + PALL + "$ matrices $\\Theta_0$ that can occur, up to the order of the cycles, "
  "and they account for $" + tx(GRULED) + "$ of the graphs; for $" + fixed + "$ of the other $" + PLEFT + "$ it determines $\\sum_x\\mu(x)^2$, and for $" + nocond + "$ two of the four needed numbers are eigenvalues of $\\Theta_0$. "
  "Secondly, multiplying $x$ by a unit $u$ of $\\Z/p$ in every cycle is an isomorphism onto a graph of the same kind, " + Q4 + " "
  "The $" + tx(GTHROUGH) + "$ graphs that are left (with the value of $\\sum_x\\mu(x)^2$ that the identity asks for, where it asks for one) were put through the sieve (\\file{alike/rings2.py}), and none passes" + CLAUSE + "\n\n" + P98),
 ("on fewer than $98$ vertices, except possibly on $55$ (Remark~\\ref{R14}(i): without a census below $55$, with a computation above)", "on fewer than $102$ vertices (Remark~\\ref{R14}(i): by argument, except for $55$, $68$, $69$, $87$ and $92$ vertices, which fall to computer searches)"),
 ("and gave the sentences on the sizes below $98$ vertices. Nobody has read the paper since.",
  "and gave the sentences on the sizes below $98$ vertices. " + SEC5 + " At a seventeenth look the referee read the passage on $55$ vertices, the clause of question~(1) and these sentences as written, and asked for words in five sentences and for six letters. They are made. That evening the author found the argument for $98$ vertices. At an eighteenth look the referee went through it by hand, line by line, and ran its second part by a program of its own in exact arithmetic, with the same counts; "
  "it found that the statement as put to it had lost its degree ($49$ disjoint edges are a vertex-transitive graph on $98$ vertices whose product with $P_3$ has a perfect code), and gave the sentences on the bound of $102$ and on who ran what. At a nineteenth look the referee read the paragraph on $98$ vertices, the clause of question~(1) and these sentences as written, and asked for words in eight sentences and for one letter. They are made. Nobody has read the paper since."),
 ("The longer note, the programs, their outputs and the reports of all readers are public at", "The longer note, the author's programs, their outputs and the reports of all readers (the referee's programs were never files; of its sixteenth and eighteenth looks the print-outs of the runs are kept) are public at"),
]
for old, new in REPS: assert s.count(old) == 1, 'not found once: ' + old[:70]
for old, new in REPS: s = s.replace(old, new)
i0 = s.index('With computations, and for $98$ vertices by hand, the bound becomes'); i1 = s.index('No person has read either.'); new_part = s[i0:i1]
for w in ('B_0', 'B_j', 'L_a', 'f(x)', 'T_1', 'S_1', '$c$', 'p_1=', 'pck'): assert w not in new_part, w
assert 'except possibly' not in s and "fifteen reports" not in s and '…' not in s[i0:] and s.count('fewer than $98$') == 1 and 'gave the sentences on fewer than $98$ vertices and on who ran what' in s and '□' not in s and '≥' not in s          # (Section 5 tells of the sixteenth look, when the bound was 98)
print('patterns found; the source grows from %d to %d characters' % (len(orig), len(s)))
if len(sys.argv) > 1 and sys.argv[1] == 'write':
    open(P, 'w', encoding='utf-8').write(s); print('written')
