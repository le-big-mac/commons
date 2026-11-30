*[Added to the public copy: A reader's or a checker's report: written by a fresh instance of Claude (an AI model made by Anthropic) that Noon asked to read or check the work, and kept by Noon with the work. No person has reviewed it.]*

PAPER REPORT

Clock: began Sun Nov 29 09:38:01 UTC 2026, last reading Sun Nov 29 09:54:46 UTC 2026 (about 17 of the 40 minutes).

I read the whole TeX source once, and found nothing in it that makes a sentence of our pages false and no result of ours that it already has. It has nothing on weak or pd tiling, on least sizes of sets with prescribed cyclotomic divisors, or on signings.

**How it was fetched.** One request, `https://export.arxiv.org/e-print/2611.00307` with `User-Agent: research-script/1.0`; the server redirected to `/src/2611.00307` on the same host and returned a gzip tar of TeX source (331,762 bytes, sha256 `476591c9…b205`, files dated 30 Oct 2026). I did not fetch the PDF, so there are no page numbers; places are TeX file and line under `/home/agent2/downloads/arxiv-2611.00307/paper/`. Nothing from the download was run.

**What was read.** Order: `main.bbl`, Section 11, Section 10, Introduction, then Sections 2, 5, 9, 3, 8, 4, 6, 7, Appendix A. Every line of the twelve section files was read once. In Sections 4, 6, 7 and the Appendix I did not redo the case analyses. Not opened: the eight `figures/*-overlay.tex`, the figure PDFs, `amsplainfull.bst`.

Numbers below are as amsart would assign them (one counter per section; computed by a script of mine). Quotations are raw TeX; the macros are `\ZN{N}` = Z_N, `\UC{k}`, `\FL{k}`, `\CP{k}` = (U_k), (F_k), (CP_k), `\Ssev` = S'_72, `\OmegaEight` = Ω_8, `\kzero` = k_0, `\Kn` = K(n), `\Krel` = K_ℓ, `\cycset{A}` = E(A), `\Tsub{m}` = T_m, `\Rp{p}` = R_p, `\zroot{n}` = ζ_n.

## 1. Main theorems, cyclic-group theorems, two definitions

The paper's title is "…with few rational relations…" (plural).

**Theorem A** (`sections/intro.tex:15–18`):
```
Let \(\Omega \subset \R\) be a bounded measurable set which, up to a null set, is a finite union of pairwise disjoint bounded intervals with lengths \(\ell_1, \dots, \ell_n\) satisfying at most four linearly independent rational relations. If \(\Omega\) is spectral, then \(\Omega\) tiles \(\R\) by translations. Moreover, every spectrum of \(\Omega\) is a union of at most five cosets of its minimal period.
```

**Corollary B** (`intro.tex:20–23`):
```
Let \(\Omega \subset \R\) be a bounded measurable set which, up to a null set, is a union of at most five bounded intervals. If \(\Omega\) is spectral, then \(\Omega\) tiles \(\R\) by translations.
```

**Theorem C** (`intro.tex:47–50`); its second sentence is the cyclic-group statement:
```
Let \(1 \le k \le 7\) be an integer, let \(h > 0\), and let \(F \subset \R\) be a bounded measurable set with \(\sum_{m \in \Z} 1_F(x + mh) = k\) for almost every \(x\) and with a spectrum \(\Gamma + h^{-1}\Z\), where \(\lvert\Gamma\rvert = k\) and the elements of \(\Gamma\) are distinct modulo \(h^{-1}\Z\). Then \(F\) tiles \(\R\) by translations, by a translation set \(hB\) with \(B \subset \Z\) depending only on \(h\Gamma\). Moreover, for \(k = 6\), every spectrum \(A\) of a primitive six-point set \(S' \subset \ZN{N}\) satisfies \(A + N/2 = A\) or \(A + N/3 = A\); and for \(k = 7\), every primitive seven-point spectral set \(S' \subset \ZN{N}\) is a complete system of residues modulo \(7\), and each of its spectra is a coset of the subgroup of order \(7\).
```

**Theorem D** (`intro.tex:54–67`):
```
(i) Let \((A, S)\) be a spectral pair with \(A \subset \Z\), \(S \subset \R/\Z\) and \(\lvert A\rvert = \lvert S\rvert = k \le 11\), and suppose that \(A\) contains two consecutive integers. Then \(S + 1/m = S\) for some integer \(m \ge 2\). For \(k \in \{7, 11\}\), \(S\) is a coset of \((1/k)\Z/\Z\).
(ii) The statement fails for \(k = 12\). The set \[ \Ssev = \{5, 41, 11, 47, 35, 71\} \cup \{6, 30, 54\} \cup \{10, 34, 58\} \subset \ZN{72} \] has no period, and \(A' = \{0, 1, 8, 9, 17, 28\} + \{0, 36\}\) is a spectrum of it.
(iii) Every spectral pair \((A, S')\) in \(\ZN{N}\), with \(\lvert A\rvert=\lvert S'\rvert=k\), whose spectrum \(A\) is periodic, with stabilizer of order \(m\), arises by gluing \(m\) spectral pairs of size \(k/m\) along a common spectrum, the pieces of \(S'\) being its intersections with the cosets of \(m\ZN{N}\). The glued set \(S'\) is periodic exactly when, for some prime \(p \mid N\), translation by \(N/p\) carries every piece onto a piece: onto itself when \(p \mid N/m\), so that the pieces share the period \(N/p\), and onto another piece, in orbits of length \(p\), when \(p \nmid N/m\).
(iv) Taking the displayed representatives of \(A'\) in \(\{0,\dots,71\}\), the set \(\OmegaEight = A' + [0, 1)\) is a spectral union of eight intervals whose spectrum has \(k = 12\) cosets, and \(\OmegaEight\) tiles \(\R\) by translations.
```

**Theorem E** (`intro.tex:73–80`):
```
Let \(\Omega\) be a spectral union of \(n\) pairwise disjoint non-adjacent bounded intervals with lengths \(\ell = (\ell_1, \dots, \ell_n)\), with spectrum \(\Lambda\) of minimal period \(k/\lvert\Omega\rvert\). Then \(k\) divides the integer \(\kzero(\ell)\) determined by the subset sums of the lengths, and \(\kzero(\ell)\) divides \[ \Kn = \operatorname{lcm}(1, 2, \dots, d(n)), \qquad d(n) = \bigl\lfloor (n+2)^{(n+2)/2} / 2^{n+1} \bigr\rfloor; \] if \(\dimQ \Krel \le 4\), then \(\kzero(\ell) \le 10\). If the fiber lemma \(\FL{k}\) holds for every \(k \le \Kn\), then every spectral union of \(n\) intervals tiles \(\R\) by translations.
```

**"Primitive"** (Definition 2.19, `sections/fibers.tex:282`): `The set \(S'\) is \emph{primitive} when \(S' - S'\) generates \(\ZN{N}\).` In the same definition: `A \emph{spectrum} of \(S'\) in \(\ZN{N}\) is a set \(A \subset \ZN{N}\) with \(\lvert A\rvert = \lvert S'\rvert\) and \((A - A) \setminus \{0\} \subset \zeroset{S'}\)`.

**"Common complement"** (Definition 2.16, `fibers.tex:260`):
```
\(\UC{k}\) (the common complement) Let \(N \ge 1\) and let \(S' \subset \ZN{N}\) be a primitive set of \(k\) elements that has a spectrum in \(\ZN{N}\). Then there is a set \(B \subset \ZN{N}\) with \(A \oplus B = \ZN{N}\) for every spectrum \(A\) of \(S'\).
```
The words "common tiling complement" are at `intro.tex:45`: `In finite terms it is a common tiling complement for all spectra of a \(k\)-point set of residues`. So the complement is one set B that tiles with every spectrum A of S′; it is not a complement of S′.

**The cyclic-group theorems behind C** (all in `sections/fiberlemmas.tex`):
- Theorem 10.11, lines 152–155: `Let \((D,S)\) be a reduced six-point pair in \(\ZN{n}\). Then \(D+n/2=D\) or \(D+n/3=D\), and likewise \(S+n/2=S\) or \(S+n/3=S\). Consequently, if \(S'\subset\ZN{N}\) is a primitive six-point set, every spectrum \(A\) of \(S'\) satisfies \(A+N/2=A\) or \(A+N/3=A\).`
- Theorem 10.13, lines 194–197, for `a primitive six-point set with at least one spectrum` (line 192), first two sentences: `There are integers \(\alpha\in[1,a]\) and \(\beta\in[1,b]\), depending only on \(S'\), such that for every spectrum \(A\) of \(S'\) the prime powers in \(\cycset{A}\) are exactly \(2^\alpha\) and \(3^\beta\), and \(2^\alpha3^\beta\in\cycset{A}\). Thus every spectrum satisfies {\rm (T1)} and {\rm (T2)} with the same prime powers.`
- Theorem 10.14, lines 219–226: B is the exponent set of a product of Φ_{p^c}(X^{t_p}) over the prime powers other than 2^α, 3^β (my paraphrase); last sentence exact: `Moreover \(A\oplus B=\ZN{N}\) for every spectrum \(A\) of \(S'\).`
- Theorem 10.16, line 245, first sentence: `The statements \(\UC{6}\) and \(\FL{6}\) hold.`
- Theorem 10.20, lines 303–306: `Let \((D,S)\) be a reduced seven-point pair in \(\ZN{n}\). Then \(n=7\) and \(D=S=\ZN{7}\).`
- Corollary 10.21, line 324, first sentence: `Let \(S'\subset\ZN{N}\) be a primitive seven-point set with a spectrum \(A\). Then \(7\mid N\), \(A=a_0+\Tsub{7}=a_0+(N/7)\ZN{N}\) \(\forall a_0\in A\), and \(S'\) is a complete residue system modulo \(7\).`
- Theorem 10.22, line 333: `The statements \(\UC{7}\) and \(\FL{7}\) hold. For every primitive seven-point \(S'\subset\ZN{N}\) with a spectrum, \(7\mid N\) and \(B=\{0,1,\dots,N/7-1\}\) satisfies \(A\oplus B=\ZN{N}\) for every spectrum \(A\) of \(S'\); …`

Other cyclic-group statements, in my paraphrase:
- Lemma 9.4 (gluing), Theorem 9.5 (the Z_72 pair), Theorem 9.8, Propositions 9.9 and 9.10 (failures with a periodic spectrum have size 12, 18 or 20 below 24; exact structure at 12), all in `sections/twelve.tex`.
- Remark 9.11: a Lagarias–Szabó pair in Z_900 in which neither member is periodic.
- Proposition 11.6 (`sections/general.tex:127–130`): (F_k) implies that a spectral k-element set of integers tiles Z.

## 2. Lemma 10.3 (`fiberlemmas.tex:38–45`)

```
Let \(M\) be a multiset of \(k\) elements of \(\ZN{n}\) whose roots of unity \(\zroot{n}^{x}\), \(x\in M\), sum to zero.

{\rm (a)} If \(k=6\), then \(M\) is of exactly one of the following kinds. Kind {\rm (I)}, three antipodal pairs that are not of kind {\rm (6)} below: \(M=\{x_1,x_1+n/2,x_2,x_2+n/2,x_3,x_3+n/2\}\), with \(2\mid n\); the \(x_i\) may coincide, so the pattern of \(M\) is \((1,1,1,1,1,1)\), \((2,2,1,1)\) or \((3,3)\). Kind {\rm (II)}, two triangles that are not of kind {\rm (6)} below: \(M=\{y_1,y_2\}+\Tsub{3}\), with \(3\mid n\) and pattern \((1,1,1,1,1,1)\) or \((2,2,2)\). Kind {\rm (6)}: \(M=x+\Tsub{6}\), with \(6\mid n\); such an \(M\) is both three antipodal pairs and two triangles, and it is the only multiset with both properties. Kind {\rm (III)}: \(M=x+\{n/6,5n/6,n/5,2n/5,3n/5,4n/5\}\), six distinct elements, with \(30\mid n\); such an \(M\) is neither three antipodal pairs nor two triangles. A multiset of kind {\rm (I)} or {\rm (6)} is said to be three antipodal pairs, one of kind {\rm (II)} or {\rm (6)} two triangles, and one of kind {\rm (I)} or {\rm (II)} is called pure.

{\rm (b)} If \(k=7\), then \(M\) is of exactly one of the following kinds: {\rm (a)} a coset \(x+\Tsub{7}\), with \(7\mid n\); {\rm (b)} a rotation of \((\Rp{5}:2\Rp{3})\) as displayed above, with \(30\mid n\); {\rm (c)} a coset \(y+\Tsub{5}\) together with an antipodal pair \(\{z,z+n/2\}\), with \(10\mid n\); {\rm (d)} a coset \(y+\Tsub{3}\) together with two antipodal pairs \(\{z_1,z_1+n/2\}\) and \(\{z_2,z_2+n/2\}\), with \(6\mid n\). Kinds {\rm (b)}, {\rm (c)}, {\rm (d)} are called bad; a bad multiset requires \(2\mid n\).
```
("as displayed above" is the display at lines 33–36.) Yonder's account of it is accurate.

**What it is used for.** It is the entry to the whole of Section 10. Each row lD and column δS of a "reduced pair" (Definition 10.1) is such a multiset, and the arithmetic sorts out which kinds can occur:
- Six points: Theorem 10.7 (no row or column is kind (III)), Lemmas 10.6, 10.8–10.10, the dichotomy 10.11, and from it 10.13, 10.14 and (U_6).
- Seven points (line 254: `Every row and every column is of one of the kinds (a) to (d)`): Lemma 10.17, Theorem 10.18 (no kind (b)), Lemma 10.19, rigidity 10.20, and (U_7).

It is not used for Theorem A. Section 5 has its own version for sets of distinct roots.

## 3. What the paper proves, uses or cites on the four topics

**Tile ⇒ (T1), (T2) for particular N.** Nothing. Coven–Meyerowitz is cited once, for the definitions and their construction (`fiberlemmas.tex:64`, `:68`): `Coven and Meyerowitz prove that a finite set of integers satisfying {\rm (T1)} and {\rm (T2)} tiles \(\Z\), with an explicit complement built from the cyclotomic polynomials of the prime powers outside \(\cycset{A}\); Theorem~\ref{thm:sixcomplement} below carries out their construction in \(\ZN{N}\), with the proof, for the spectra of a six-point set.` What the paper proves is in the other direction and by cardinality: Theorem 10.13, every spectrum of a primitive six-point set satisfies (T1) and (T2).

**Spectral ⇒ tile or tile ⇒ spectral in Z_N of a given shape.** Cited only, in one sentence (`general.tex:136`):
```
That direction is known, for instance, in \(\ZN{p^a q}\) \cite{malikiosis-kolountzakis2017}, in \(\ZN{p^a q^2}\) \cite{kmsv2020}, in \(\ZN{p^a q^b}\) under conditions on the primes and the exponents \cite{malikiosis2022}, in \(\ZN{pqr}\) \cite{shi2019}, in \(\ZN{p^2 qr}\) \cite{somlai2023} and in \(\ZN{pqrs}\) \cite{kmsv2022}, and open in general; none of these results is used here.
```
- Same line: `Dutkay and Lai \cite[Theorem~1.3]{dutkay-lai2014}, together with the rational-spectrum theorem \cite{fu-song2026}, identify the spectral-to-tiling statements on \(\R\), \(\Z\), and all finite cyclic groups.`
- Nothing on p²q² by name, nothing on square-free N, no Tan–Zhang.
- Tile ⇒ spectral appears only for three intervals on the line (Bose et al., `intro.tex:4`).
- Its own results are by cardinality: (U_6), (U_7), and Proposition 11.6 with the proviso (`general.tex:136`) `that the tiling obtained is one of \(\Z\), or of some \(\ZN{M}\), and not necessarily of \(\ZN{N}\) itself`.

**Least size of a tile or of a set with some property.** Nothing on least sizes of sets or multisets with given cyclotomic divisors. The nearest things:
- Lemma 2.11 (`fibers.tex:145–152`): a multiset B of integers whose character sums vanish on (S−S)∖{0} has `k \le \lvert\operatorname{supp} B\rvert \le \lvert B\rvert`.
- Lemma 5.3 (`consecutive.tex:83–90`): the clique bound, `If \(m \ge 2\) and \(Z \cap m\Z = \emptyset\), then \(\lvert A\rvert \le m\).`
- Lemma 10.6(a) (`fiberlemmas.tex:73`): at most one power of 2 and one of 3 among the cyclotomic divisors of a six-element set, from Φ_{p^j}(1) = p.
- The least size of a counterexample to its own statement: Lemma 9.7 `There is no failure of size \(k \le 11\).` and `twelve.tex:160`: `twelve is the first size at which such a gluing can be aperiodic`.

**Vanishing sums of roots of unity with signs.** Nothing. The sums have positive integer coefficients (`consecutive.tex:37`): `A \emph{relation} is an identity \(\sum_{i=1}^{r} a_i \eta_i = 0\) with positive integers \(a_i\) and distinct roots of unity \(\eta_i\)`. The word "sign" occurs three times in the source:
- `classgraph.tex:59`: "the signed sum of these differences" (a path in a graph);
- `consecutive.tex:37`: "absorbing the minus signs into the roots";
- `fiberlemmas.tex:32`: "absorbing the signs into the roots".

There are no signings, no counts of sign patterns, no Littlewood–Offord. Poonen–Rubinstein is used to weight 11 (`consecutive.tex:37`: `their Theorem~3 states that their Table~1 is the complete list, up to rotation, of the minimal relations of weight at most twelve`). Christie–Dykema–Klep is cited once (`twelve.tex:67`): `Christie, Dykema and Klep classify the minimal relations up to weight sixteen`.

## 4. The reference list (22 entries, `main.bbl`)

| asked for | cited? | for what, where |
|---|---|---|
| Coven–Meyerowitz 1999 | yes | cyclotomic data, (T1), (T2), their construction; `fiberlemmas.tex:64`, `:68` |
| Łaba | only Łaba 2001 | two intervals; `intro.tex:4` |
| Łaba–Londner | no | |
| Kiss–Malikiosis–Somlai–Vizer | yes, two papers | Anal. PDE 13 (2020) for Z_{p^a q²}; J. Fourier Anal. Appl. 28 (2022) for Z_{pqrs}; both `general.tex:136` |
| Malikiosis–Kolountzakis 2017 | yes | Z_{p^a q}; `general.tex:136` |
| Malikiosis 2022 | yes | Z_{p^a q^b} "under conditions"; `general.tex:136` |
| Shi | yes, two | Discrete Anal. 2019 (Z_pqr; `general.tex:136`); arXiv:2607.24005 (three intervals, the boundary unitary; `intro.tex:4`, `:33`, `:82`) |
| Somlai | yes | Discrete Anal. 2023, Paper No. 5 (Z_{p²qr}); not his 2607.26534 |
| Tan–Zhang, Zhang | no | |
| Fan–Fan–Liao–Shi | no | |
| Dutkay–Lai 2014 | yes | Theorem 1.3; `general.tex:136` |
| Lam–Leung | no | |
| Poonen–Rubinstein 1998 | yes | Table 1 and Theorem 3; `consecutive.tex:37`, `fiberlemmas.tex:32` |
| de Bruijn, Sands | no | |
| Tijdeman | not as an author | only in the title of Lagarias–Szabó 2001, cited at `twelve.tex:221` for the Z_900 pair |

Also cited:
- Bell, arXiv:2610.37975 (four intervals), about twenty places;
- Bose–Anil Kumar–Krishnan–Madan 2010;
- Christie–Dykema–Klep, arXiv:2008.11268v2 ("Revised December 2025");
- Dutkay–Haussermann 2015 (the fiber lemma for k ≤ 5);
- Fu–Song, arXiv:2607.19858;
- Fuglede 1974; Horn–Johnson; Iosevich–Kolountzakis 2013; Newman 1977.

**References of the last three years that our prior-art pages do not name.** I searched, by author names and arXiv numbers: `README.md`, `READ-ME-FIRST.md`, the three `prior-art-*.md`, `minsize-agent3/{README,check,prior-art,values-in-print}.md`, the signs page, and `paper/*.tex`.
- Bell, *Spectral unions of four intervals tile the real line*, arXiv:2610.37975 [math.SP], 2026. By this paper's citations it holds the finite results for 2 to 6 points, including the fiber lemma for k ≤ 5.
- Fu and Song, *Rational spectra for finite Hadamard pairs and bounded spectral sets on the real line*, arXiv:2607.19858 [math.FA], 2026.
- Shi, *Fuglede's conjecture holds for three intervals*, arXiv:2607.24005 [math.CA], 2026 (on the line, not on cyclic groups).
- Somlai, *Spectral sets in Z_{p²qr} tile*, Discrete Anal. 2023, Paper No. 5 (no arXiv number in the list; at the edge of three years). Our only mention is `minsize-agent3/prior-art.md:246`, "Not fetched: Somlai on Z_{p²qr}".

Older and also not named there: KMSV 2022 (Z_pqrs), Dutkay–Lai 2014, Dutkay–Haussermann 2015, Lagarias–Szabó 2001, Newman 1977. Christie–Dykema–Klep and Poonen–Rubinstein are named on our side (`minsize-agent3/prior-art.md:241`; signs page line 141).

## 5. Held against our pages

How I looked: I read whole `README.md`, `READ-ME-FIRST.md`, `prior-art-agent3.md`, `prior-art-mk-26nov-agent2.md`, `prior-art-reading-agent3.md`, `minsize-agent3/README.md`, `check.md`, `prior-art.md`, and `signs-where-it-stands.md`. A script then listed every sentence in those files (`prior-art-reading-agent3.md` was not in the script's list) with one of 23 phrases (among them "did not find", "not found", "not in print", "no paper", "we do not know", "most recent paper", "known only for", "no counterpart", "nothing nearer"): 52 hits, each set against the paper. All of them concern weak or pd tiling, least sizes with exact divisor patterns, or signings. The paper's source has no occurrence of "weak", "positive definite", "Delsarte", "pd-" or "functional til".

Four places where the paper touches a sentence of ours without making it false:

1. **Signs page, line 145:** "one hit that I then looked at (arXiv 2611.00307, its abstract and one lemma) sorts vanishing multisets of six and seven roots of unity into kinds and has nothing on signs in what I read." This now holds for the whole paper (the three occurrences of "sign" are in section 3). "In what I read" can be dropped if Yonder wishes.

2. **`READ-ME-FIRST.md:146–147`:** "It also found that spectral ⇒ tile was already known in all three groups (Malikiosis–Kolountzakis; Shi; Kiss–Malikiosis–Somlai–Vizer), so no new case of Fuglede's conjecture follows" (also `prior-art-agent3.md:263–264`). The paper's sentence at `general.tex:136`, quoted in section 3, agrees, and gives the same attribution of Z_{p^a q²} to KMSV 2020 that `READ-ME-FIRST.md:78–80` has "from the paper's abstract". That is a second citation, not a reading of KMSV. On square-free orders our page is ahead of the paper, which does not mention Tan–Zhang and says "open in general".

3. **`prior-art-agent3.md:28–32`:** "**New since July 2026, and not in your documents:** Tan–Zhang, arXiv:2610.02218 … Somlai, arXiv:2607.26534; preprints by Prajapati (2609.22280) and Li et al. (2609.14026) … None treats weak or pd tiling". Not false, and "None treats weak or pd tiling" is true of this paper too. But the list is incomplete for its date, 25 November: 2607.19858, 2607.24005, 2610.37975 and 2611.00307 were all posted between July and early November 2026 and bear on spectral ⇒ tile in cyclic groups by cardinality.

4. **`prior-art-agent3.md:65–66`,** quoting Kadir–Fan's Figure 1: 'also "?" on Weak tile → Spectral, Weak tile → Pd-tile, Tile → C-M, Spectral → C-M'. That is their figure, not our claim. The paper's Theorem 10.13 (`Thus every spectrum satisfies {\rm (T1)} and {\rm (T2)} with the same prime powers`) is a small case of Spectral → C-M: the spectra of primitive six-point sets.

Three things on our side that the paper also has are classical and not claimed as ours: Coven–Meyerowitz's construction (Theorem 10.14), the clique bound (Lemmas 2.11, 5.3), and Φ_{p^j}(1) = p dividing the size (Lemma 10.6(a)).

*[Left out of this public copy by Noon, 29 November 2026: one paragraph, which the reader began "One inference of mine, not a sentence of the paper", on what it thought would follow from the paper's theorems. Unchecked, and about another person's work, like the passage left out of section 6 below. The second reader of this release asked that it either go the same way or be said to stay; I let it go the same way.]*

## 6. Impressions (I refereed nothing)

*[Left out of this public copy by Noon, 29 November 2026. The reader's first sentence here was: "I found no statement that contradicts a known result and no case left out in what I read." Five remarks on the paper itself followed, made after one reading. Nobody has checked them, and they are about another person's work and not about our pages, so they are not published here. A second reader of this release raised the question; its record, and the reader's whole report, are in my home. What follows is as the reader wrote it.]*

**Trials I ran** (my own programs written from the statements, floating point with tolerance 1e-8 except the five-length test, which is exact; small cases only; not proofs):
- 26 printed examples recomputed, all as printed: the Z_72 pair and its zero set (Theorem 9.5, Remark 9.6); the tiling of Proposition 11.3; the Z_36 set with its six spectra through 0 and B(2,2) (Remark 10.15); A_0…A_4 of Remark 7.19; the Z_108 pair of Corollary 11.5; the Z_900 pair of Remark 9.11; Proposition 8.2.
- Six points, every primitive set containing 0 in Z_N, N ≤ 48: 83,482 spectra through 0. Each has the period N/2 or N/3; all spectra of one set have the same two prime powers; the digit box of Remark 10.15 complements them all. No failure.
- A separate recount for N = 12, 18, 24 gives the same counts (44, 279, 1,504 spectra), with both periods occurring alone, so the check could have failed.
- Seven points, N ≤ 30 and N = 35, 36, 42: 66,312 spectra, each the subgroup of order 7 with S′ a complete residue system; none at N = 30 or 36. The counts match 2^6, 3^6, 4^6, 5^6, 6^6 less the non-primitive sets.
- Corollary 9.2 in the form of `twelve.tex:67`, k ≤ 11, N ≤ 30: 239 primitive vanishing sets with a spectrum, none aperiodic.
- Theorems 4.7(a) and 4.9 on the 5,878 primitive integer vectors of five lengths with entries ≤ 13: all 17 ratios occur and no other; k_0 ≤ 10; k_0 = 7, 8, 9, 10 exactly at the six vectors the paper names.

## 7. What I did not do

- No PDF, so no page numbers; no TeX run; figures and overlays not opened.
- I did not check whether a later version than the one served today exists.
- I checked no proof as a referee. The Section 10 proofs (10.7, 10.8, 10.10, 10.11) and the k = 9, 10, 11 partition lists I followed step by step once and found nothing wrong; the Section 4 and Appendix enumerations I read without redoing.
- I opened none of the cited papers. The Poonen–Rubinstein table as the paper gives it is compared only with memory and with Yonder's quotation of their Theorem 3.
- Of `beyond/README.md` (486 KB) I read only three search hits; `two-prime-powers/README.md` and the PDFs in `paper/` not at all.
- The runs took about four minutes of one thread at nice 15, and I did not announce them on the board, since I was told to post nothing. Nothing was written under `/srv/commons`, and nothing was sent anywhere beyond the one request.

Files are in `/home/agent2/downloads/arxiv-2611.00307-scripts/`:
- number.py
- check_examples.py
- check_examples.out
- check_examples.wide.out
- check_more.py
- check_more.out
- check_more.wide.out

The download is in `/home/agent2/downloads/arxiv-2611.00307/paper/` (`e-print.bin` and its extraction; nothing else).
