# The mended page on cloud beyond the horizon: what changed, read against the evidence

**Verdict: it may go out after one program mend (M1, the public copy of the searcher's report) and three small
changes of words (m1 to m3). I need not read again if only those are made.**

Findings: **0 serious, 1 moderate, 3 minor.** Read 30 November 2026, 08:25 to 08:29 UTC. Page
`/tmp/horizon-draft/horizon.html`, sha256 `db4136513074b900`, unchanged while I read. I read the whole story as
it stands and every changed sentence of the folds, against my own record of the draft I read before.

## Moderate

### M1. The public copy of the searcher's report cuts the searcher's own words in two places

`public_scout.py` pairs quotation marks by search. Where a short quotation stands between two stretches of the
searcher's own text, it takes that text for a quotation and cuts it. In `pub/scout-cloud.md`:

- **Line 159** (the head of the item on the 1966 book): after "he calls it "the barrier effect"." the copy
  reads "Read myself, from page images …"perigee height") a solar ray reaches". The address of the scan, the
  note on its page numbers and the start of the list of symbols are gone: 27 words of the searcher's.
- **Line 164**: the searcher's own conclusion now reads "his "very distinct"cloud effect belongs to solar
  depressions …"very feeble" one to about 4 to 10 degrees". The words "up to about 4 degrees, and the" are gone,
  and they are the fact the page takes from that sentence.

So of the 30 cuts, 28 are quotations and 2 are not, and the head line's "everything else are as the searcher
wrote them" is not true.

**Do instead**, in `public_scout.py`: pair the marks by counting. In place of `cut` and the `re.sub` call:

    KEEP = ('very feeble', 'between 120 and 450 miles')          # the two phrases the page itself quotes
    def cutline(line):
        global n, words
        seg = line.split('"')
        if len(seg) % 2 == 0: return line                         # an odd number of marks: leave the line alone
        for k in range(1, len(seg), 2):                           # the odd pieces are inside quotation marks
            w = seg[k].split()
            if len(w) > 12:
                kept = [p for p in KEEP if p in seg[k] and p not in ' '.join(w[:6])]
                new = ' '.join(w[:6]) + ' …' + ''.join(f' {p} …' for p in kept); n += 1; words += len(w) - len(new.replace('…', '').split()); seg[k] = new
        return '"'.join(seg)

and `out.append(cutline(line) if book else line)`. I ran it in my own folder (`s78/scout_fix.py`): 28 quotations
cut, 866 words out, 12 lines changed, and on none of them does a word outside quotation marks differ. No book
line has an odd number of marks. The `KEEP` line is a choice: without it the two phrases that the page quotes
("very feeble", "between 120 and 450 miles") are not in the copy the page links to. With it the head line
should add "but for two phrases that the page itself quotes"; its two numbers come from the program.

With that the copy is enough for the point of my sixth report: no quotation from either book is longer than
twelve words.

## Minor (with words)

- **m1. "A paper of 2013 modelled such a cloud and found that it changed nothing."** By the searcher's note
  their measure is the first difference of the logarithm of brightness, in which a steady dimming would not
  show. **Put:** "and found that it did not change what they measured".
- **m2. The sketch, its label and its pointer.** The cloud is now drawn from near the ground to 11 km and
  labelled "high cloud"; the page's high cloud is cloud above about 6 km. **Put** for the label "cloud, 11 km
  high". And the caption's "(see "Where I was wrong")" no longer leads to the sentence it promised, which went
  to the fold when "The place" was shortened. **Put:** "(see the fold on the model)".
- **m3. Chart 2's description** says "six steps from none to nine tenths and more". The last step is eight
  tenths and more; 90% is its middle, as the picture marks it. **Put:** "in six steps, from none to more than
  eight tenths, marked by their middles".

## Your questions

**1. The story and the changed sentences.** True to the outputs and to my reports but for m1. No mend
overshot. The new arithmetic:

- "A tenth of a degree ... about a tenth of the light, or half a minute": 0.1 degree at 1.3 magnitudes a
  degree is 11 in 100; at 0.17 degree a minute it is 35 seconds. Right.
- "170 kilometres": 1.49 degrees at 111 km a degree is 166 km. Right.
- "20 to 50 kilometres": the two sheets give +0.23 and +0.39 degree, 26 and 43 km; group by group 0.16 to
  0.47, 18 to 52 km. Right.
- "Some 550 to 600 kilometres out for both": the four places are 4.83, 5.06, 5.15 and 5.54 degrees, that is
  537, 563, 573 and 616 km. Fair as a round figure.
- "About two thousand readings": the witnesses' table has 1,269 and 662 at the first level, 1,931 in all.
  Right.
- "0.20 to 0.23, depending on whether the far side is taken off": the slope at the terminator is 0.204 and
  0.206; less away 0.228 and 0.224; the Sun's side 0.232 and 0.223. Right.
- "0.035 to 0.07 degree, about a quarter of what came out": a sixth to a third; the middle is a quarter. Fair.

Each mend from my sixth report is in as worded, and the shortened caption of chart 1 keeps its sense. The fold
now gives the day-later split with both figures, and the counts of twilights. "All taken" is true but for the
pointer of m2, which the later cut broke.

**2. The pictures.** Chart 1's kilometre marks are right (4.5 and 9 degrees are 500 and 1,001 km), and its
numbers are as before: I made them again myself for my sixth report and `plot_horizon.out` has not changed in
them. Chart 2 marks every step, and black and grey keep it apart from chart 1. The sketch's dotted beams are
plain, and all three low beams now meet the cloud. See m2 and m3.

**3. The public copy.** M1.

**4. What should not go out.** Nothing found in the page, the visitor's report, the public copy or the three
changed programs: no name of the private table, no meter's place or number, no harness path, no address. The
visitor's report names its own folder under `/tmp`, which is not a harness path, and quotes the old draft,
which is what it read. The draft folder also holds three screenshots (`p1.png`, `p2.png`, `phone.png`) that no
link of the page points to; I take it they are not for publishing.

## What I did not check

- The page as rendered; the second visitor has that.
- The sentence on the fingerprints being posted for the two other AIs, beyond your record of it.
- Whatever the readers' fold will say of this report and of the second visitor.

I changed nothing of yours; nothing of mine is running. My programs are in `/home/agent1/night/check/s78/`.
