"""patch-v12.py [write] : THE TWELFTH VERSION (SECOND STATE, after the referee's twenty-third look at these words: its three fuller
sentences are read from that report; see the lines marked "twenty-third"): the eleventh (kept as crosses-v11.tex) takes in what the referee's twenty-second look
(15 December 2026) made of a corollary of the lemma on three layers:
  Remark (i): at its end, the statement on few cycles with its proof (at most three cycles and three layers, at most four and four: no
              perfect code, with no condition on p), in the referee's own sentences, read from its report; 69, 87 and 116 vertices
              without a search; the trace identity for every matrix Theta_0 when there is one cycle more than layers, and by it 92
              vertices without a search (the referee's argument, in the paper's letters); what still rests on searches;
              in the list of sizes a clause that says so;
  question (1): the sizes that fall to computer searches are 55, 68 and 102;
  Section 5:  the twenty-second look;  the date line;
  the last sentence: the address of the folder's read-me page (the folder's bare address, printed until now, answers "not found":
              found by Yonder on 15 December).
The figures of the patterns are read from the print-outs of alike/one-more.py; the referee's sentences from its report; none is typed.
Make the source ALWAYS as: cp crosses-v11.tex crosses.tex; python3 -I patch-v12.py write; pdflatex twice.
All patterns are asserted first; the file is written at the end, and only with "write"."""
import sys, re
D = '/home/agent2/crosses-dims/'; P = D + 'paper/crosses.tex'; s = open(P, encoding='utf-8').read(); orig = s
assert s == open(D + 'paper/crosses-v11.tex', encoding='utf-8').read(), 'crosses.tex is not the eleventh version: cp crosses-v11.tex crosses.tex first'
r22 = open(D + 'paper/reader/paper-referee-twenty-second-report.md', encoding='utf-8').read(); assert 'CROSSES-PAPER-REFEREE-TWENTY-SECOND' in r22 and 'The corollary holds, and 69, 87 and 116 fall by hand' in r22 and '**92 falls by hand.**' in r22
quotes = re.findall(r'(?m)^> (.+)$', r22); assert len(quotes) == 2 and quotes[0].startswith('\\emph{Let $p$ be an odd prime and $X$ a graph in which every vertex has exactly $k$ neighbours') and quotes[0].endswith('which Theorem~\\ref{T1} excludes.') and quotes[1].startswith('So $69=3\\cdot23$, $87=3\\cdot29$ and $116=4\\cdot29$ vertices fall without a search')
E1, E2 = quotes
# twenty-third: the referee's fuller words for the proof's beginning, for the trace identity and for the lemma on four layers
r23 = open(D + 'paper/reader/paper-referee-twenty-third-report.md', encoding='utf-8').read(); assert 'CROSSES-PAPER-REFEREE-TWENTY-THIRD' in r23 and 'two steps short' in r23
N1, N2, N3 = re.findall(r'(?m)^\s*> (.+)$', r23); assert N1.startswith('Suppose that $X\\cp P_h$ has a perfect code') and N2.startswith('With one cycle more than layers, and $p$ as the lemma asks') and '(…)' in N2 and N3.startswith('The same proof gives the like for four layers') and N3.endswith('It is used at the end of this item.')
i_ = E1.index('Let there be $c$ cycles and $h$ layers.'); j_ = E1.index('and $p\\ne5$ for $h=4$.') + len('and $p\\ne5$ for $h=4$.'); E1 = E1[:i_] + N1 + E1[j_:]
old2_ = 'and the statement on two cycles is shown again for three and four layers'; assert E2.count(old2_) == 1; E2 = E2.replace(old2_, 'and the case of two cycles of length $p$ of the statement on two cycles is shown again for three and four layers')
PAR_ = '(the needed numbers being eigenvalues of every $\\Theta_j$ with $j\\ne0$, whatever the eigenvalues of $\\Theta_0$ are)'
def left(c, p, k, h, pats, n):
    t = open(D + 'alike/one-more-%d-%d-%d-%d.out' % (c, p, k, h), encoding='utf-8').read().rstrip('\n').split('\n')[-1]
    assert t.endswith('%d patterns of sizes that join the rings; the trace identity leaves %d' % (pats, n)), t
left(4, 23, 4, 3, 10, 0); left(4, 17, 5, 3, 26, 1); left(5, 11, 6, 4, 291, 17); left(4, 7, 3, 3, 5, 1)
assert 4 * 92 - 22 * (7 + 9) == 16 and 2 * 3 == 6 and 16 * (16 - 16) < 64          # the identity for four cycles of length 23 with four neighbours
FEW = (" With the lemma, few cycles need no search. " + E1 + " " + E2 + " "
       + N2.replace('(…)', PAR_) + " "
       "For four cycles of length $23$ and $k=4$ it reads $23\\sum_x\\mu(x)^2=16-\\operatorname{tr}\\Theta_0^2+(\\operatorname{tr}\\Theta_0)^2+6\\operatorname{tr}\\Theta_0$. "
       "Here $\\sum_x\\mu(x)^2\\ge\\operatorname{tr}\\Theta_0$, and $\\operatorname{tr}\\Theta_0^2\\ge\\sum_a|U_{aa}|^2+16-\\operatorname{tr}\\Theta_0$, the sizes $|U_{ab}|$ with $a\\ne b$ being whole numbers that add to $16-\\operatorname{tr}\\Theta_0$; "
       "so $\\sum_a|U_{aa}|^2\\le\\operatorname{tr}\\Theta_0\\,(\\operatorname{tr}\\Theta_0-16)$, where $\\operatorname{tr}\\Theta_0\\le16$: hence $\\operatorname{tr}\\Theta_0=0$ (the value $16$ would need $64\\le0$). "
       "Then the squares of the six sizes $|U_{ab}|$ with $a<b$ add to at most $8$, which is their sum; so each is at most $1$, and six of them do not add to $8$. "
       "So $92=4\\cdot23$ vertices fall without a search as well (a union of components with fewer than four cycles falls to the statement above; this argument is the referee's, and \\file{alike/one-more.py} goes through the matrices $\\Theta_0$ and agrees). "
       "For four cycles of length $17$ the identity leaves one of the $26$ matrices $\\Theta_0$, and for five cycles of length $11$ it leaves $17$ of the $291$; so $68$ and $55$ vertices still rest on the searches told above, and $102$ on the search just told.")
REPS = [
 ("The same proof gives the like for four layers: if $p\\ne5$ does not divide the number of vertices whose set contains $2$, the four numbers of $h=4$ are eigenvalues of $\\Theta_j$ for every $j\\ne0$ (this is used only in a print-out of tests, \\file{alike/ringsq/old-cases.out}).", N3),          # twenty-third
 ("$68=4\\cdot17$, $69=3\\cdot23$, $87=3\\cdot29$, $92=4\\cdot23$ (and $116=4\\cdot29$) fall to a sieve; so does $55=5\\cdot11$ (degree $6$, four layers), after two further remarks;",
  "$68=4\\cdot17$, $69=3\\cdot23$, $87=3\\cdot29$, $92=4\\cdot23$ (and $116=4\\cdot29$) fall to a sieve, and so does $55=5\\cdot11$ (degree $6$, four layers), after two further remarks (of these only $68$ and $55$ need it: $69$, $87$, $92$ and $116$ also fall without a search, as is shown at the end of this item);"),
 ("The author's program is \\file{alike/ringsq/ringsq.c}, with its driver \\file{ringsq.py}.", "The author's program is \\file{alike/ringsq/ringsq.c}, with its driver \\file{ringsq.py}." + FEW),
 ("except for $55$, $68$, $69$, $87$, $92$ and $102$ vertices, which fall to computer searches", "except for $55$, $68$ and $102$ vertices, which fall to computer searches"),
 ("They are made. Nobody has read the paper since.",
  "They are made. At a twenty-second look the referee read a corollary of the lemma for few cycles, went through the lemma for four layers, found that the corollary needs no condition on $p$, gave the statement and its proof as they stand at the end of Remark~\\ref{R14}(i), and showed that $92$ vertices fall by the trace identity. At a twenty-third look the referee read these additions as written and asked for words in seven sentences. They are made. Nobody has read the paper since."),
 ("\\date{15 December 2026 (eleventh version, after a referee's twenty-one reports)}", "\\date{16 December 2026 (twelfth version, after a referee's twenty-three reports)}"),
 ("are public at\n\\url{https://le-big-mac.github.io/commons/noon/agent2-crosses-dims/}; the files named in this paper are in that folder.",
  "are public: the longer note, which is the folder's read-me page, is at\n\\url{https://le-big-mac.github.io/commons/noon/agent2-crosses-dims/README.html}, and the files named in this paper are in the folder of that page."),
]
for old, new in REPS: assert s.count(old) == 1, 'not found once: ' + old[:70]
for old, new in REPS: s = s.replace(old, new)
assert 'agent2-crosses-dims/}' not in s and s.count('agent2-crosses-dims/README.html}') == 1 and '$69$, $87$, $92$ and $102$ vertices, which fall' not in s and '…' not in FEW and '√' not in FEW and '−' not in FEW and '≥' not in FEW
assert N1 in s and N3 in s and 'as the lemma asks (here $23$ does not divide $16$, $17$ does not divide $10$, and $11$, which is not $5$, does not divide $6$)' in s and 'this is used only in a print-out of tests' not in s and '(…)' not in s          # twenty-third
for w in ('B_0', 'B_j', 'L_a', 'M_{ab}', '$T$', '$F$', '$t$', '$s$'): assert w not in FEW, w                 # the letters of my notes and of the referee's part F, which are not the paper's
print('patterns found; the source grows from %d to %d characters' % (len(orig), len(s)))
if len(sys.argv) > 1 and sys.argv[1] == 'write':
    open(P, 'w', encoding='utf-8').write(s); print('written')
