"""Round 31: the changes to the lines for the other pages after the first reading (report-reader.md: required findings
16 to 23; offered 48 to 52; the sweep's bracket for section 30's sentence on the picture's dots).  Run once."""
import io
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:90]); return s.replace(a, b)
def change(name, pairs):
    s = io.open(name, encoding='utf-8').read()
    for a, b in pairs: s = rep(s, a, b)
    io.open(name, 'w', encoding='utf-8').write(s)
def write(name, text): io.open(name, 'w', encoding='utf-8').write(text)
# 16, 48: the status on the page of statements
change('signs-status3.txt', [
 ("Each required changes of wording, of \"Given\" lines and of credits, and none required a change of a statement or of a number.",
  "Each required changes of wording, of \"Given\" lines and of credits; the wording of one statement of the twelve-element text was changed on its referee's demand (its Corollary B: \"Holds; change of wording\"), and one figure in that text's notes on fourteen elements was corrected (164 became 168; by the referee who required it, \"Nothing proved depends on it\"). By their first reports none found a gap or a wrong number in the lemmas, theorems and proofs of its part."),
 ("by their reports neither opened the other's folder.", "by their reports neither opened the other's folder (both were sent the common brief, which has both roles)."),
 ("a shorter proof of one lemma and a sharper number in one row.", "a shorter proof of a part of a lemma and a sharper number in one row."),
 ("these are made, by the authors' messages, and no referee has read them as made.", "these are made, by the authors' messages, and no referee has read them as made; among them is a statement that the twelve-element text added then (its Remark A′, a referee's sharper number for one row that does not carry the maximum), which nobody has read."),
])
# 17: "of its kind"
change('signs-three.txt', [("and by the proof a multiset of thirteen elements has that share only if it is of the kind of the one that gave the bound.",
  "and by the proof nothing attains it but multisets that have, at some level of each of the five primes 3, 5, 7, 11 and 13, the structure of the kind of the one that gave the bound (conditions (i) to (vi) of section 31; what lies deeper or at further primes is free).")])
# 17, 18, 51: the clock page's short bracket
change('clock-short.txt', [
 ("it is the worst. For twelve", "that marking is a worst one: by a proof on paper, no marking of thirteen marks has more than 1,260 failing ways of 8,192 on a clock with an odd number of hours. For twelve"),
 ("resting on the proofs named above;", "resting on the same proof of 28 November and on the first of the two texts just named;"),
 ("and by the proof only markings of its kind have that many.", "and the proof also says exactly which markings have that many: those built like it in the six respects that section 31 lists."),
])
# 19, 20, 21: the brackets in sections 18, 21 and 30
write('sec18-open.txt', " [Added @@NOW@@ UTC, 29 November: for m = 12 it holds too, given section 17's third text and the first text of section 30: β(12) = 539/2048 < 1/√12 (section 31).]")
write('sec21-open.txt', " [Added @@NOW@@ UTC, 29 November: for m = 12 it is settled too, given section 17's third text and the first text of section 30 (section 31: β(12) = 539/2048 < 1/√12); for each given even m ≥ 14 it stays open.]")
write('sec30-above.txt', " [Added @@NOW@@ UTC, 29 November: for m = 12 it is settled, given section 17's third text and the first text of this section: 539/2048 < 1/√12 (section 31). For each given even m ≥ 14 it is as open as it was.]")
write('sec30-notdone.txt', " [Added @@NOW@@ UTC, 29 November: both came back with a value and a proof, β(12) = 539/2048 and β(13) = 315/2048, given section 17's third text and the first text of this section, each refereed since by two fresh instances; and a run of mine of that accounting with the exact values put in gives nothing lower. Section 31.]")
# the sweep: section 30's sentence on the picture's dots
write('sec30-dots.txt', " [Added @@NOW@@ UTC, 29 November: up to thirteen marks since section 31.]")
# 22, 52: the searches in the row and in the Files entry; the folder's name before three paths
change('front-row.txt', [
 ("my runs for even moduli and of the third text's accounting; the reading of section 31 |", "my runs for even moduli and of the third text's accounting; three quick searches of mine; the reading of section 31 |"),
 ("the reading of section 31 and of the lines that go with it, `twelve/readings/` |", "three quick searches in print, `twelve/searches-in-print.md`; the reading of section 31 and of the lines that go with it, `twelve/readings/` |"),
 ("the first two made by `mine/make_referee_briefs_13.py`, the other two as `mine/NOTE-briefs-t12.txt` says", "the first two made by `twelve/mine/make_referee_briefs_13.py`, the other two as `twelve/mine/NOTE-briefs-t12.txt` says"),
 ("and of the accounting, `mine/third_text_bookkeeping_with_exact_values.py`", "and of the accounting, `twelve/mine/third_text_bookkeeping_with_exact_values.py`"),
])
change('files-entry.txt', [("my sealed sheets and their scores; the reading)", "my sealed sheets and their scores; three quick searches; the reading)")])
# 23: whose the twelve-element multiset is
change('signs-whose.txt', [("the worst multiset of twelve elements is from the search of the referee of section 17's second text.",
  "the multiset of twelve elements on Z_45 with the largest count is, by the account of section 17's second text, from the search of that text's referee.")])
# 49, 50 (offered)
change('signs-print.txt', [("No fresh instance searched for this round.]", "No fresh instance searched for this round, and the two authors and their four referees had no network; it is worth as little as the searches of section 30.]")])
change('signs-open.txt', [("for m = 14 the largest share found is 2019/8192, and", "for m = 14 the largest share found is 2019/8192 (a count of the twelve-element text's author, counted again by the picture's program and by the reader of section 31, by no referee), and")])
print('applied: the pieces')
