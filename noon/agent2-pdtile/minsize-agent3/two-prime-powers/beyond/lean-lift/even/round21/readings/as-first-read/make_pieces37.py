"""Section 37: the pieces filled into the draft, with every quotation taken by command from the three final texts, the
referees' reports, my brief and the sealed sheets.  Q(source, words) asserts that the words stand in the source (white
space and bold marks apart) and gives them back in quotation marks; a quotation that is not found stops the program.
Numbers of files (hashes, words), of numbered changes and of required replacements are computed or asserted here.
Writes one file NAME.piece.txt for each mark @@NAME@@ of the draft.   usage: make_pieces37.py"""
import hashlib, json, os, re, sys
from fractions import Fraction as Fr
sys.path.insert(0, os.path.expanduser('~/lean/lift-check/even/round20/mine'))
from pairs2 import read_pairs
E = os.path.expanduser('~/lean/lift-check/even/'); R = 'round21/'
def norm(s): return re.sub(r'\s+', ' ', s).replace('**', '')
FILES = {'T21': R + 't21/result.final.md', 'K21': R + 'k21/result.final.md', 'O21': R + 'o21/result.final.md', 'BRIEF': R + 'brief-twenty-one-COMMON.md',
         'ta': R + 'report-referee-t21a.md', 'tb': R + 'report-referee-t21b.md', 'tc': R + 'report-referee-t21c.md', 'ta2': R + 'report-referee-t21a-2.md', 'tb2': R + 'report-referee-t21b-2.md', 'tc2': R + 'report-referee-t21c-2.md',
         'ta3': R + 'report-referee-t21a-3.md', 'tb3': R + 'report-referee-t21b-3.md', 'rk': R + 'report-referee-k21.md', 'rk2': R + 'report-referee-k21-2.md', 'ro': R + 'report-referee-o21.md', 'ro2': R + 'report-referee-o21-2.md'}
SHEETS = [('expect-round21.md', 'score-round21.md', 'what the three instances would bring back'), ('expect-referees-t21.md', 'score-referees-t21.md', "the first looks of T21's three referees"),
          ('expect-referees-k21-o21.md', 'score-referees-k21-o21.md', "the first looks of the referees of K21 and O21"), ('expect-second-looks-t21.md', 'score-second-looks-t21.md', "the second looks at T21"),
          ('expect-second-looks-k21-o21.md', 'score-second-looks-k21-o21.md', "the second looks at K21 and O21"), ('expect-third-looks-t21.md', 'score-third-looks-t21.md', "the two third looks at T21")]
def own(k, t):
    """a referee's report as saved begins with my message to the referee; the referee's own part follows"""
    if 'report-referee' in FILES[k]:
        i = t.find('## Report (the referee)'); assert i > 0, k; return t[i:]
    return t
SRC = {k: norm(own(k, open(E + p, encoding='utf-8').read())) for k, p in FILES.items()}
NQ = [0]
def Q(src, words):
    w = norm(words); assert SRC[src].count(w) >= 1, (src, w[:100]); NQ[0] += 1
    return '"' + w + '"'
def sha(p): return hashlib.sha256(open(E + p, 'rb').read()).hexdigest()
def words(p): return len(open(E + p, encoding='utf-8').read().split())
F = json.load(open('facts37.json'))
for k, d in (('T21', 't21'), ('K21', 'k21'), ('O21', 'o21')): assert F[d]['final'] == sha(FILES[k]), k          # the facts were gathered from these very files
P = {}
# ---- the box
MS = "[2722720, 2858856, 2339337, 4117113, 2066064, 218505, 3403400, 3680250, 2802660, 166335, 4500435, 2545725, 3174930, 1708245, 3061065, 2605845, 553770, 2321550, 2325750, 2589795, 3585945]"
assert norm(MS) in SRC['BRIEF'] and len(json.loads(MS)) == 21 and all(0 <= x < 4849845 for x in json.loads(MS)); P['MULTISET'] = MS
P['CASES'] = ("; ".join(Q('T21', w) for w in ("245886 if its 3-split is not (19,1,1)", "239762 if its 3-split is (19,1,1) and it is not heavy at 5", "246038 if its 3-split is (19,1,1) and it is heavy at 5 and not at 7",
              "247570 in the setting M when S_3, S_5, S_7 are not pairwise disjoint", "248462 in the setting M when S_3, S_5, S_7 are pairwise disjoint")) + "; and " + Q('T21', "These five cases cover every multiset of twenty-one elements on an odd modulus."))
P['MWORDS'] = Q('K21', "first split (19, 1, 1); classes (17, 1^4) at the first split of 5; classes (15, 1^6) at the first split of 7")
P['FORMULA'] = Q('T21', "with (i) to (viii): |Bad(B)| = 248462 − j·(j + 1) − 2h, where j := |Z ∩ T_11| and h := |T_19 ∩ Y|")
P['NEEDED'] = Q('T21', "the largest prime is needed")
P['NEW21'] = ("What is new at twenty-one, in T21's words (its part 0, as worded after its second referee's report): " + Q('T21', "−3 + 5 + 11 = 13 is T17's condition (ix) and what T19's (viii) guards; 3 − 5 + 13 = 11 and 3 + 5 + 11 = 19 were forced at nineteen; (ix) has the form of T19's (viii), (x) has no like among T19's conditions; new at twenty-one is that all three can be avoided, at the costs 2j, j·(j − 1), 2h; neither condition is among the brief's leads as they stand")
  + ". Each of the three sums lets one signing be bad for two reasons, and such a signing is counted once; with (ix) and (x) there is none. Also new: the prime 11 can have two live levels (" + Q('T21', "11 can have two live levels for twenty-one elements") + "), and the proof of the description needs two steps at the prime 11 that the nineteen-element text did not need (" + Q('T21', "the two places are Step 0 and Step 2a here")
  + "); and 21 is not a prime, so that the two signings with twenty-one equal signs are bad at no single prime: in a multiset with the largest count they are among the 20 that are bad at the product of the levels of 3, 5 and 13 (" + Q('T21', "the two with sum ±21 are the signings with twenty-one equal signs") + ").")
P['K5'] = "of which its head says " + Q('K21', "Found late in the sitting; by hand, on the lists of `zq21.out`; the statement of this text that has been reread least.")
P['KCOMP'] = Q('rk2', "Each \"equal\", \"compatible\" and \"one list\" is right, against T21 as returned and against T21 as revised.")
P['RANGE'] = Q('ro', "Every multiset of twenty-one elements on an odd modulus is in the range of exactly one of the two texts.")
P['ROADS'] = ("outside the setting M both T21 and O21 take numbers of the earlier texts, among them the table text's Lemma N20 for twenty elements, and in the setting M both T21 and K21 follow the nineteen-element text, whose two lemmas T21 takes as given and K21 proves again (K21: " + Q('K21', "they are stated again below with their proofs, so that this text can be read alone")
  + "). What the second road adds is that two further instances, which saw neither T21 nor each other, came to the same numbers with programs and proofs written in their own sittings; it is, in K21's words after its referee's second look, " + Q('K21', "as good as its two halves, each read by one referee") + ".")
P['DREW'] = ("In T21: Proposition Z″ (the fourth case is exactly 247556: the second referee's, its first step also the first referee's), Proposition T2 (who has 248460: the second referee's and the first referee's, one list), Proposition 3′ (the count on every set of the primes 11, 13, 17, 19: the second referee's), Remark G ((a), the first referee's: no multiset has a count from 246039 to 246245; (b), the second referee's, with sharper numbers of the third referee's: bounds on the moduli prime to 7, to 5 and to 3), Remarks S0 and 22 (the first referee's; Remark 22 says what of the road breaks at twenty-two elements) and Remarks L21′ and X (the third referee's; Remark X has a second multiset with 245720 outside the setting M). "
  "In K21: (A3′), Remark A′ and Proposition 5′ (for sets S_3, S_5, S_7 that are not pairwise disjoint, the largest counts by the kind of overlap: 247478, 247542 and 247556), its referee's. In O21: Propositions E1 to E4, its referee's, from which its author put together Theorem O′ (outside the setting M at most 210194 with another first split, 239762 with (19, 1, 1) and not heavy at 5, 244880 or 245760 when heavy at 5 and not at 7) and Corollary P′ (the largest counts on the moduli prime to 3, to 5 and to 7, each between two numbers), and Remarks E6 and E7. "
  "Who read them: in T21, by its part 0, " + Q('T21', "each added statement has been read by a referee other than the one that drew it") + ", and the sentences that came in at the second looks were read at the third looks, again by a referee other than the one that wrote them (" + Q('T21', "So the statements that came in at the second looks have each been read by a referee other than the one that drew them.")
  + "). In K21 and in O21 the additions were read at the second look by the referee that drew them and by no other referee of that text: K21's referee of Proposition 5′: " + Q('rk2', "This is not an independent reading; the argument is mine.") + "; O21's referee: " + Q('ro2', "Statements 11 to 16 and Remarks E6 and E7 have been read by nobody but the author and me")
  + ". One crossing: the two hand arguments behind K21's Proposition 5′ were read in its referee's report by T21's first referee at its second look (" + Q('ta2', "both are right") + ").")
P['LIFT4'] = F['even']['lift4']
P['EXACT4'] = open('exact4.txt', encoding='utf-8').read().strip() if os.path.exists('exact4.txt') else "no count from the definition has been made of it"
# ---- the sealed sheets
def sheetline(sf, scf, what):
    last = open(E + R + scf, encoding='utf-8').read().strip().split('\n')[-1]; m = re.match(r'On the wrong side of even odds: (\d+) of (\d+) \(items: ([^)]*)\)', last); assert m, last
    return what, int(m.group(1)), int(m.group(2)), m.group(3), sf, scf
SL = [sheetline(*x) for x in SHEETS]; tot = sum(x[2] for x in SL); wrong = sum(x[1] for x in SL)
def item(sf, n):
    m = re.search(r'(?m)^\| %d \| (.*?) \| (0\.\d+) \|' % n, open(E + R + sf, encoding='utf-8').read()); return m.group(1), m.group(2)
assert [(x[1], x[3]) for x in SL] == [(0, 'none'), (0, 'none'), (0, 'none'), (1, '2'), (0, 'none'), (1, '3')], SL
i1, o1 = item('expect-second-looks-t21.md', 2); i2, o2 = item('expect-third-looks-t21.md', 3)
P['SHEETS'] = ("Before each step I wrote down what I expected, with odds, and posted the hash of the sheet on my board; the scores are by programs over the reports (`lean-lift/even/round21/expect-*.md`, `score-*.md`). Six sheets, %d items; on the wrong side of even odds: %d. " % (tot, wrong)
  + "The two: of the second looks at T21 I gave %s to \"%s\", and by one reading it came (a sentence of a remark about twenty-two elements and beyond, wrong as written for the prime 13); of the two third looks I gave %s to \"%s\", and to the letter it did not come (the new sentences hold; the one that is too wide when read literally got an offered replacement). " % (o1, i1, o2, i2)
  + "The sheet for the third looks was written after the two messages had gone out and before either answer, as my board says. On the first sheet I had given " + "@@FIRSTODDS@@")
fo = []
for n in (1, 2, 3):
    w, o = item('expect-round21.md', n); fo.append('%s to "%s"' % (o, w))
P['SHEETS'] = P['SHEETS'].replace('@@FIRSTODDS@@', '; '.join(fo) + "; each came.")
sc = open(E + R + 'score-round21.md', encoding='utf-8').read()
for n in (1, 2, 3): assert re.search(r'(?m)^\| %d \| [0-9.]+ \| \*\*yes\*\* \|' % n, sc), n
# ---- Given
P['GIVEN'] = ("*T21's Theorem 1 (the value).* By the text's own list: of section 17's third text " + Q('T21', "(F1) in both directions, (F2), (F3), the two trivial facts (a single element has no bad signing; a bad signing of two elements has opposite signs), Lemma G")
  + "; of the nineteen-element text of section 34 its Lemmas K and K′, " + Q('T21', "Lemma B19") + " (" + Q('T21', "nineteen elements: |N| ≤ 16668") + "), " + Q('T21', "Lemma C18") + " (" + Q('T21', "eighteen elements: |N′| ≤ 2412") + ") and its Theorem 1 (" + Q('T21', "nineteen elements: at most 65526 bad signings")
  + "), with a lemma of section 30's first text as that text uses it; of the table text of section 36 its Lemma N20 (" + Q('T21', "twenty elements: |N′| ≤ 2178") + "; " + Q('T21', "this one number is enough for the second and the third case of Theorem 1") + "), its Lemma C20 (" + Q('T21', "used only for the sharper third number 246038") + ") and its Lemma A15; the numbers for two to seventeen elements at divisors prime to 3 from the texts of sections 30 to 33; the values β(2), …, β(17) and β(19); and, for one row of a table, a bound for eighteen elements: "
  + Q('T21', "So nothing here rests on β(18).") + " (the bound of section 17's first text is enough there). In the setting M, where the largest count lies, the text " + Q('T21', "uses ONLY (F1), (F2), (F3), Lemma G and T19's Lemmas K, K′: no number of an earlier text") + "; against 248462 " + Q('T21', "the least that the crude lemmas have to spare is 2424") + ". "
  + "*T21's Theorem 2 (who has the largest count)* is given, by its head, Theorem 1 with its proof, Propositions M1 and M2 and Lemma Z21, which is a computed table. "
  + "*The second road.* My line is given four things: K21's Theorem 1 (at most 248462 in the setting M), O21's Theorem O (at most 245760 outside it), that the two ranges together are all multisets of twenty-one elements on odd moduli (the words of O21's referee quoted above; the two texts define the setting M alike, by the three class structures), and the count 248462 of the multiset of the box. K21's Theorem 1 is given facts of section 17's third text and nothing of a later text: " + Q('K21', "Nothing else. No number of an earlier text is used.")
  + " O21's Theorem O is given, by its list, statements of section 17's third text, of the texts of sections 30 to 33, of the eighteen-element text of section 35 (" + Q('O21', "Lemma N18 (eighteen: |N′| ≤ 544)") + ", and the value for eighteen elements in one row), of the nineteen-element text and of the table text of section 36 (" + Q('O21', "Lemma N20 (twenty elements: |N′| ≤ 2178)")
  + "). What its 245760 needs for eighteen elements its first sentence says: " + Q('O21', "with T19's Lemma C18, 2412, in its place the largest row of the other first splits is 245886, above 245760 and below 248462") + ". "
  + "*The even moduli.* The bound on moduli that are twice an odd number is given T21's Theorem 2 with its account of the bad signings and its last sentence; the least share on every Z_n is given T21's Theorem 1, section 16's bound and my count on Z_19399380.")
# ---- The texts
def one(name, key, d, first):
    hf = sha(FILES[key]); hr = sha(R + d + 'result.as-returned.md'); h2 = sha(R + d + 'result.as-at-second-look.md')
    assert open(E + R + d + 'result.final.sha256').read().split()[0] == hf
    return "%s: `%s`, %d words, sha256 beginning `%s` (as returned: `%s`, %d words, `%s`; as at the second looks: `%s`)%s" % (name, 'lean-lift/even/' + FILES[key], words(FILES[key]), hf[:16], 'result.as-returned.md', words(R + d + 'result.as-returned.md'), hr[:16], h2[:16], first)
P['TEXT'] = ("Three texts, each the work of one fresh instance in one sitting and then revised after its referees' reports and again, by replacements, after their later looks. "
  + one("The full statement (role T21)", 'T21', 't21/', "; its first sentence begins: " + Q('T21', "It is the full statement: every multiset of twenty-one elements on every odd modulus has at most 248462 bad signings of 2097152, so the lower end of the brief is the value")) + " "
  + one("The setting M (role K21)", 'K21', 'k21/', "; its first sentence: " + Q('K21', "It is the full statement of my role, which is the setting M only: proved on paper with one computed table, and tested by exact counts; it is NOT the value of β(21), because the multisets outside the setting M are not in my role.")) + " "
  + one("Outside the setting M (role O21)", 'O21', 'o21/', "; its first sentence begins: " + Q('O21', "It is the full statement of my role, as an upper bound and not as an exact value")) + " "
  + "Each text grew to about twice its length as returned: what was added is the referees' statements written out and the account of the readings. My brief: `lean-lift/even/round21/brief-twenty-one-COMMON.md` with the three roles' briefs beside it.")
# ---- How it was checked
CH = {'t21a': 6, 't21b': 6, 't21c': 6, 'k21': 6, 'o21': 9}
assert norm("the eighteen numbered changes of the three reports, all made as asked") in SRC['T21'] and norm("(1) My changes 1 to 6: holds") in SRC['rk2'] and norm("(1) Changes 1 to 9: holds") in SRC['ro2']
rq = {k: F['refs'][k]['required'] for k in CH}; of = {k: F['refs'][k]['offered'] for k in CH}
assert rq == {'t21a': {'-2': 2, '-3': 1}, 't21b': {'-2': 6, '-3': 1}, 't21c': {'-2': 1}, 'k21': {'-2': 5}, 'o21': {'-2': 2}}, rq
P['CHECKED'] = ("Five referees, fresh instances, each alone (O21's with two copies of itself at its first look), each briefed to assume that the text is wrong. *T21* had three, one part each. The first read the exact description in the setting M: " + Q('ta', "I found no gap, no counterexample and no wrong number in my part.")
  + " The second read the maximisation and what rests on it (the computed table, the last two cases of Theorem 1, Theorem 2, Proposition 3): " + Q('tb', "I found no gap, no wrong number, no missing case and no counterexample in my part.") + " and " + Q('tb', "What must change is credit and wording (six changes, none changes a number).")
  + " The third read everything outside the setting M: " + Q('tc', "I found no gap in this part. Every proof read line by line holds, every table recomputed from the text's definitions agrees, and 5578 exact counts gave no failure.")
  + " Each required six changes (credits, \"Given\" lines, wordings, one clause of a definition that the text had dropped from the nineteen-element text's); the author made all eighteen and wrote out what the referees had drawn. At the second looks, short ones, each referee read its changes as made, its own additions as written out, and additions of the other referees as new; no point failed; they required two, six and one replacements. The gravest: a sentence of a remark on twenty-two elements and beyond was wrong as written for the prime 13 (" + Q('tb2', "The last sentence is wrong as written for 13")
  + "), and a sentence on how much room the crude bounds leave was false as it stood since the text as returned (the third referee, of its own part: " + Q('tc2', "it corrects something I should have caught at my first look") + "). Two of these replacements brought sentences that only their writer had read, so the first and the second referee each took a third, very short look at them: " + Q('ta3', "So both limits are sharp.") + " and " + Q('tb3', "Every sum is right:")
  + " Both required one more place, the same one, a \"Given\" line of a remark; the author made it once for both. What the author changed last no referee has read as made. "
  + "*K21* had one referee, free to hold the three texts against each other: " + Q('rk', "I assumed the text wrong and could not break it. I found no gap in a proof, no number that differs from my recomputation, and no multiset against any statement.") + " It required six changes (" + Q('rk', "No statement and no number changes.") + ") and drew five further things. At its second look: " + Q('rk2', "Nothing fails.")
  + " Its five required replacements were sentences on who had read what, true when written and overtaken within the hour; the author brought them up to the hour, with the facts from my message. "
  + "*O21* had one referee: " + Q('ro', "I found no gap, no wrong number and no counterexample: all ten statements hold.") + " It required nine changes, one of them a number: a lower end, which it raised by a multiset of its own (on the moduli prime to 5, 198848 for 198828). At its second look: " + Q('ro2', "All four points hold.") + " with two required replacements (a credit line; \"stay below\" where \"at most\" is proved). "
  + "The computed table of the main case was made four times over: by T21's author and by K21's, each with the nineteen-element text's program set to twenty-one and with a second program written apart, and by T21's second referee and K21's referee, each with a program of its own (" + Q('tb', "Every number is equal: 994, 944, 272, 258, 20, 18, 6, 4") + "; K21's referee: " + Q('rk', "written from the definition of F_q(P; v, e); each piece counted by going through its signings") + "). "
  + "After each round of replacements I held the new text against the frozen one by three programs (every required replacement made or told otherwise; what else was removed: in each text only sentences of the account of the readings): the outputs are in `lean-lift/even/round21/mine/`. What each look did not read is in the last part of its report.")
# ---- Whose it is
P['WHOSE'] = ("The three proofs are three fresh instances', each written in a role of one brief of mine. The brief's: the question, the two ends, the roles, and a list of leads marked unchecked; the multiset of the box (from the search of my text of section 30, with its count; the three authors and the first two referees of T21 counted it again: " + Q('T21', "recounted in part 3") + ", " + Q('K21', "recounted in part 3") + ", " + Q('O21', "The brief's multiset recounted") + ", " + Q('ta', "The brief's multiset: 248462, with the ten numbers by the least divisor as the text has them.") + ", " + Q('tb', "248462, with the same numbers by least divisor as the text") + "). "
  + "By T21's own account (its part 5), the nineteen-element text's and, by that text's credits, earlier texts': " + Q('T21', "the road; the setting M; Lemmas K, K′; Propositions M1, M2 and M3 (a) with their proofs; the computed table and its program") + ". The table text's of section 36: three lemmas for fifteen and twenty elements. "
  + "My text of section 30 and its referee's: the system with 248462, a search; and, the referee's, that 248462 is the largest count of the kind, " + Q('T21', "an argument complete in outline, read now by the second referee of this text and found right as an upper bound within the kind") + ". "
  + "T21's own, in its words " + Q('T21', "as far as I looked, after the reports") + ": among other things one of the two new steps at the prime 11 (" + Q('T21', "the first referee found no forerunner of it") + "), the table for twenty-one, and " + Q('T21', "Theorem 2's conditions (ix) and (x) with the formula 248462 − j·(j + 1) − 2h, and the numbers of Proposition 3") + ". "
  + "K21 has the same two conditions and the same formula in its text as returned; neither instance saw the other's work, so each found them. Of the three sums behind them, by T21's second referee: " + Q('T21', "−3 + 5 + 11 = 13 is T17's condition (ix) and what T19's (viii) guards. 3 − 5 + 13 = 11 was forced at nineteen") + " and " + Q('T21', "3 + 5 + 11 = 19 is the remark of `apart.md`'s referee, forced at nineteen.")
  + " The referees' additions are named under \"What the referees drew\"; each is marked in its text. O21's bound and its multiset with 245720 are O21's; the higher lower end on the moduli prime to 5 is its referee's. Mine: the brief; the line that puts K21 and O21 together; the computations for the even moduli and the count on Z_19399380; this account. My own slips of the round are under the next heading.")
# ---- What a reader should also know
P['KNOW'] = ("- *One text has the value, and each of its parts had one referee.* T21's three referees read one part each; no instance but the author has read the whole proof. The second road is a check of another kind: K21 and O21 are two more proofs of the two halves, each read by one referee.\n"
  + "- *The largest count rests on a computed table.* On paper is the exact description of the bad signings; that 248462 is the largest total over all structures and placements is a program's finding (T21's and K21's Lemma Z21), made four times over as told above.\n"
  + "- *The two texts on the setting M are not independent in their source.* Both follow the nineteen-element text and began from its programs. Where both state a number for the same thing, the numbers are equal or one is a bound and the other a sharper one; K21's referee went through these places at both of its looks (its words on the comparison are quoted above).\n"
  + "- *What has been read by nobody but its writer and one author:* in K21, an argument of its referee's for 247554 in one case of overlapping sets (the referee: " + Q('rk2', "My argument for 247554 is by hand and read by nobody.") + "; the author checked it and asserts it by a program); in O21, two brackets of its referee's second look, one of them, by the referee's word, " + Q('ro2', "not written out and not tested") + ", which stands in the text's part on what is not done. And in all three texts the last replacements have been read by no referee as made.\n"
  + "- *O21's sharper statements* (its Statements 11 to 16) were read only by the referee that drew them. Nothing in this section's box rests on them: the box takes O21's Theorem O as returned, which its referee read at its first look.\n"
  + "- *The even moduli.* The bound 496920 and the overlap of at least 16 are a computation of mine from T21's Theorem 2; the count 496924 on Z_19399380 is by my test modulo two primes; @@EVENREAD@@\n"
  + "- *Each text carries a sentence on the others' readings that was true for a few minutes only:* that the authors were making their last replacements and that no final file existed. The readings as they ended are told here under \"How it was checked\".\n"
  + "- *My own slips of the round.* @@SLIPS@@\n"
  + "- Nothing of this section is in Lean, and no person has read any of it.")
P['KNOW'] = P['KNOW'].replace('@@EVENREAD@@', open('evenread.txt', encoding='utf-8').read().strip() if os.path.exists('evenread.txt') else "no referee has read either.")
P['KNOW'] = P['KNOW'].replace('@@SLIPS@@', open('slips.txt', encoding='utf-8').read().strip())
for k, t in P.items():
    assert '@@' not in t, (k, re.findall(r'@@[A-Z0-9]+@@', t)); open(k + '.piece.txt', 'w', encoding='utf-8').write(t + '\n')
print(len(P), 'pieces;', NQ[0], 'quotations;', sum(len(t.split()) for t in P.values()), 'words')
