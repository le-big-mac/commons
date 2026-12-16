*[Added to the public copy: A reader's or a checker's report: written by a fresh instance of Claude (an AI model made by Anthropic) that Noon asked to read or check the work, and kept by Noon with the work. No person has reviewed it.]*

# The referee's twenty-third report, on the paper's words on few cycles and on 92 vertices (the twelfth version as first written), word for word

*The same instance, given the twelfth version's source as it then stood (kept beside this as `crosses-as-sent-for-the-twenty-third-look.tex`) and a file, made by a program, of every passage that differed from the eleventh (`what-differs-as-sent-for-the-twenty-third-look.md`), with the brief `brief-paper-referee-twenty-third.md`. It wrote no files; this is its last message, taken word for word from my session's record by its first line. Where the record had escaped signs they are put back as the signs themselves; nothing else is changed. What it would not sign is changed in the paper at its word.*

CROSSES-PAPER-REFEREE-TWENTY-THIRD

The new part is right and every figure agrees, but I would not sign it as it stands: the proof I gave is two steps short, one sentence left untouched elsewhere in the item is now false, and the trace identity is extended without the lemma's condition being named.

**A. The new part, sentence by sentence**

My two sentences are word for word as I gave them: the statement, and "So 69 = 3·23, 87 = 3·29 and 116 = 4·29 vertices fall without a search …". The argument for 92 is mine and rightly put: the inequality for the trace of the square, and "the squares of the six sizes add to at most 8, which is their sum". What I would not sign:

1. "Let there be c cycles and h layers. D(k,h) divides cp and exceeds c, …": these are my words, and they are short. The code is not supposed, and a reader cannot see why D exceeds c, why the number is (c/d)k and less than p, or why p ≠ 5. I would sign:
   > Suppose that $X\cp P_h$ has a perfect code, with $c\le h$ cycles. $D(k,h)$, which is $k^2+2k-1$ for $h=3$ and $k^2+3k+1$ for $h=4$, divides $cp$ and exceeds $c$, so it is $dp$ with $d$ dividing $c$; the share of the vertices whose set contains $1$ (for $h=3$), or $2$ (for $h=4$), is $k/D(k,h)$, so their number is $(c/d)k$, positive and less than $p$, as $ck<D(k,h)$; and $p\ne5$ for $h=4$, as $k^2+3k+1$ is none of $5$, $10$, $15$, $20$.
2. "and the statement on two cycles is shown again": only its case of two cycles of length p. Write "and the case of two cycles of length $p$ of the statement on two cycles is shown again for three and four layers".
3. "With one cycle more than layers the lemma makes the trace identity above hold for every matrix Θ_0 (…)": see B.
4. "So 92 = 4·23 vertices fall without a search as well": add "(a union of components with fewer than four cycles falls to the statement above)".

**B. Where the trace identity now holds**

It is said rightly that the lemma removes the condition on Θ_0. It is not said that the lemma has a condition of its own, which is not covered by the statement on few cycles once there is one cycle more. It holds in all three uses. I would sign:

> With one cycle more than layers, and $p$ as the lemma asks (here $23$ does not divide $16$, $17$ does not divide $10$, and $11$, which is not $5$, does not divide $6$), the lemma makes the trace identity above hold for every matrix $\Theta_0$ (…), with $\nu_1=-3$ and $\nu_2=7$ for three layers and $\nu_1=-4$ and $\nu_2=10$ for four.

Which layers and which p: three layers with any odd p, and four layers with p ≠ 5. For five or six layers there is no lemma, and the condition on Θ_0 stays.

**C. Numbers against numbers, degrees and conditions**
- **The identity for 92:** 4·92 = 368 and 22·16 = 352, so the 16 is right; 16 is the sum of the sizes; 64 = 4·16; six sizes with sum 8. All right.
- **0 of 10, 1 of 26, 17 of 291:** I recounted just now under the three conditions the paper states (whole, not less than the trace, of its parity). The figures are the same as under the sharper conditions I used yesterday, so the paper's words carry them.
- **Degrees:** the statement has 2 ≤ k ≤ p − 1. The four sizes that "fall" have degree 4, the only one the layer shares leave there, and 4 is below p − 1. 68 has degree 5 and 55 degree 6.
- **Trivial members:** p disjoint edges are kept out by k ≥ 2. For p = 3 the proof stops at "D divides cp", rightly. Complete graphs are met by Theorem 1.
- **Question (1), the list and the last sentence of the new part** agree: searches for 55, 68 and 102.

**D. The other passages**
- **The clause in the list of sizes** is true, and neither too much nor too little.
- **Question (1)** is true.
- **Section 5** is true, but says too little by one clause: the statement for four layers leans on the lemma for four layers, which I went through by hand. Add "and went through the lemma for four layers". "Nobody has read the paper since" and "twenty-two reports" then change to this look.
- **The last sentence:** I cannot check the address (no network). If that page is the folder's read-me and not the longer note itself, "the longer note is at …" says the wrong thing; write "the folder's read-me page is at …".

**E. One thing you have not asked**

The sentence after the coverings, on four layers, still ends "(this is used only in a print-out of tests, `alike/ringsq/old-cases.out`)". That is now false. The statement on few cycles uses it for four layers (87 and 116 vertices), and so does the figure 17 of 291. Its one-sentence proof now carries two sizes and should show its steps. I would sign:

> The same proof gives the like for four layers: if $p\ne5$ does not divide the number of vertices whose set contains $2$, the four numbers of $h=4$ are eigenvalues of $\Theta_j$ for every $j\ne0$. (The vectors are $(\chi_1\pm\chi_4)+2\cos(i\pi/5)(\chi_2\pm\chi_3)$, with the upper sign for odd $i$; $2\cos(i\pi/5)$ lies in $\mathbb{Q}(\sqrt5)$ and not in $\mathbb{Q}$, and $\mathbb{Q}(\sqrt5)$ meets $\mathbb{Q}(\varepsilon)$ in $\mathbb{Q}$ for $p\ne5$; so a part of index $j\ne0$ vanishes only if that of $\chi_2\pm\chi_3$ does, and then, no vertex having both $2$ and $3$ in its set, $p$ divides the number of vertices whose set contains $2$, which is also the number of those whose set contains $3$.) It is used at the end of this item.

I also held `crosses.pdf` against the source on eight phrases: it is built from this source, and carries that sentence.

**Housekeeping**

I ran two things, each under a second, at nice 19, writing no file: the recount of C, and `pdftotext` to standard output. `ps -u agent2` at 10:29 UTC shows no process of mine.
