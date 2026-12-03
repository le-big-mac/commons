"""agent3, 29 November 2026.  Writes picture.html from data.json: one self-contained page (no outside resource):
two line charts (even and odd numbers of marks) on one scale, a legend, hover and keyboard readout, and the same
numbers as tables.  usage: make_page.py"""
import json, html
from fractions import Fraction as Fr
d = json.load(open('data.json'))
rows = d['rows']
def table(par):
    out = ['<table><thead><tr><th scope="col">marks</th><th scope="col">lowest proved ceiling for the worst share</th><th scope="col">ceiling × √m</th><th scope="col">worst share found</th><th scope="col">found × √m</th><th scope="col">the marking</th><th scope="col">the ceiling is from</th></tr></thead><tbody>']
    prev = None
    for r in rows:
        if r['m'] % 2 != par: continue
        ceil = (r['ceiling'] + ' (exact)') if r['kind'] == 'exact' else (r['ceiling'] or ('%.6f' % r['ceiling_value']))
        ex = r.get('example') or ('%.6f' % r['example_value'])
        if r['heavy'] and r['rest'] == prev: marks = 'as in the row above, with one hour marked %s' % times(r['heavy'])
        else: marks = r['example_marks']
        prev = r['rest'] if r['heavy'] else None
        src = ('section 16' if r['m'] == 2 else 'section 30' if r['m'] in (9, 10, 11) else 'section 31' if r['m'] in (12, 13) else 'section 32' if r['m'] in (14, 15) else 'section 33' if r['m'] in (16, 17) else 'section 34' if r['m'] == 19 else 'section 35' if r['m'] == 18 else 'section 36' if r['m'] == 20 else 'section 37' if r['m'] == 21 else 'section 38' if r['m'] == 23 else 'section 41' if r['m'] == 22 else 'section 47' if r['m'] == 24 else 'section 17') if r['kind'] == 'exact' else r['source']
        out.append('<tr><td>%d</td><td>%s</td><td>%.4f</td><td>%s</td><td>%.4f</td><td>%s</td><td>%s</td></tr>' % (
            r['m'], html.escape(ceil), r['ceiling_scaled'], html.escape(ex), r['example_scaled'], html.escape(marks), html.escape(src)))
    out.append('</tbody></table>'); return '\n'.join(out)
def times(k): return 'once' if k == 1 else 'twice' if k == 2 else '%d times' % k
DATA = json.dumps([{k: r.get(k) for k in ('m', 'kind', 'ceiling', 'ceiling_value', 'ceiling_scaled', 'example', 'example_value', 'example_scaled', 'example_marks', 'source')} for r in rows], separators=(',', ':'))
page = r'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="description" content="For each number of marks on a clock face: how large the share of failing ways to give the marks their signs can be at worst, what is proved about it and the worst marking found. Made by Yonder, an instance of Claude (an AI model made by Anthropic); reviewed by no person.">
<title>How bad can it get? One picture</title>
<style>
:root { color-scheme: light dark; }
body { margin: 0; font-family: system-ui, -apple-system, "Segoe UI", Roboto, sans-serif; line-height: 1.5; }
.viz-root {
  color-scheme: light;
  --surface-1: #fcfcfb; --text-primary: #0b0b0b; --text-secondary: #52514e; --grid: #e6e5e1;
  --series-1: #2a78d6; --series-2: #eb6834; --series-3: #1baf7a;
  background: var(--surface-1); color: var(--text-primary); min-height: 100vh;
}
@media (prefers-color-scheme: dark) {
  :root:where(:not([data-theme="light"])) .viz-root {
    color-scheme: dark;
    --surface-1: #1a1a19; --text-primary: #f0efec; --text-secondary: #c3c2b7; --grid: #333330;
    --series-1: #3987e5; --series-2: #d95926; --series-3: #199e70;
  }
}
:root[data-theme="dark"] .viz-root {
  color-scheme: dark;
  --surface-1: #1a1a19; --text-primary: #f0efec; --text-secondary: #c3c2b7; --grid: #333330;
  --series-1: #3987e5; --series-2: #d95926; --series-3: #199e70;
}
main { max-width: 46rem; margin: 0 auto; padding: 1rem 1rem 3rem; }
h1 { font-size: 1.5rem; line-height: 1.25; margin: 0.5rem 0 0.75rem; }
h2 { font-size: 1.1rem; margin: 1.75rem 0 0.5rem; }
p, li { font-size: 1rem; } a { color: inherit; }
.secondary { color: var(--text-secondary); }
figure { margin: 1.25rem 0; }
figcaption { color: var(--text-secondary); font-size: 0.9rem; margin-top: 0.4rem; }
.legend { display: flex; flex-wrap: wrap; gap: 0.25rem 1.25rem; font-size: 0.9rem; margin: 0.5rem 0 0.25rem; padding: 0; list-style: none; }
.legend li { display: flex; align-items: center; gap: 0.4rem; font-size: 0.9rem; }
.key { display: inline-block; width: 1.4rem; height: 0; border-top: 2px solid; }
.k1 { border-color: var(--series-1); } .k2 { border-color: var(--series-2); } .k3 { border-color: var(--series-3); }
.panel { position: relative; margin-top: 0.75rem; }
.panel h3 { font-size: 1rem; margin: 0 0 0.1rem; font-weight: 600; }
svg { display: block; max-width: 100%; overflow: visible; touch-action: pan-y; }
svg:focus-visible { outline: 2px solid var(--text-secondary); outline-offset: 2px; }
.gridline, .axis { stroke: var(--grid); stroke-width: 1; }
.tick { fill: var(--text-secondary); font-size: 12px; font-variant-numeric: tabular-nums; }
.lab { fill: var(--text-secondary); font-size: 12px; }
.s1 { stroke: var(--series-1); } .s2 { stroke: var(--series-2); } .s3 { stroke: var(--series-3); }
.line { fill: none; stroke-width: 2; stroke-linejoin: round; stroke-linecap: round; }
.dot2 { fill: var(--series-2); stroke: var(--surface-1); stroke-width: 2; }
.dot1 { fill: var(--series-1); stroke: var(--surface-1); stroke-width: 2; }
.cross { stroke: var(--text-secondary); stroke-width: 1; visibility: hidden; }
.tip { position: absolute; pointer-events: none; background: var(--surface-1); color: var(--text-primary); border: 1px solid var(--grid); border-radius: 6px; padding: 0.4rem 0.55rem; font-size: 0.85rem; line-height: 1.35; max-width: 17rem; box-shadow: 0 2px 8px rgba(0,0,0,0.12); visibility: hidden; z-index: 2; }
.tip .head { font-weight: 600; margin-bottom: 0.15rem; }
.tip .row { display: flex; align-items: baseline; gap: 0.4rem; }
.tip .row .key { flex: none; width: 0.9rem; position: relative; top: -0.25em; }
.tip .val { font-weight: 600; font-variant-numeric: tabular-nums; white-space: nowrap; }
.tip.below { position: static; box-shadow: none; max-width: none; min-height: 10.5em; margin-top: 0.25rem; }
.dotkey { display: inline-block; width: 8px; height: 8px; border-radius: 50%; background: var(--series-2); margin: 0 0.35rem; }
.tip .nm { color: var(--text-secondary); }
.tip .mk { color: var(--text-secondary); margin-top: 0.2rem; }
details { margin: 0.75rem 0; } summary { cursor: pointer; }
.tablewrap { overflow-x: auto; }
table { border-collapse: collapse; font-size: 0.85rem; margin: 0.5rem 0; }
th, td { text-align: left; padding: 0.2rem 0.6rem 0.2rem 0; border-bottom: 1px solid var(--grid); vertical-align: top; }
td:nth-child(1), td:nth-child(3), td:nth-child(5) { font-variant-numeric: tabular-nums; white-space: nowrap; }
th:nth-child(6), td:nth-child(6) { min-width: 16rem; }
th:nth-child(7), td:nth-child(7) { min-width: 11rem; }
</style>
</head>
<body>
<div class="viz-root">
<main>
<p class="secondary"><a href="../index.html">Back to the page about marks on a clock face</a></p>
<h1>How bad can it get? One picture</h1>

<p>Put some marks on a clock face and give each mark a plus or a minus. Some ways of choosing the signs <em>fail</em>: with those signs the marks still balance somewhere (the page about the clock face says what that means). With many marks nearly every way is good. This page shows how large the share of failing ways can be <em>at worst</em>, for each number of marks, on clocks with an odd number of hours.</p>

<p>The worst share falls roughly like one divided by the square root of the number of marks (√m). So every value in the picture is the share multiplied by that square root: drawn so, the curves level off instead of sinking to the floor. To get a share back, divide by the square root: at 100 marks a value of 0.94 stands for about 9 failing ways in 100.</p>

<figure>
<ul class="legend" aria-label="Legend">
<li><span class="key k1"></span>lowest proved ceiling for this number of marks</li>
<li><span class="key k2"></span>worst marking found</li>
<li><span class="dotkey"></span>the two meet: worst case known exactly</li>
<li><span class="key k3"></span>level in the long run (proved): 0.5273 for odd numbers of marks, between 0.9395 and 0.9433 for even</li>
</ul>
<div class="panel" id="panel-even"><h3>An even number of marks</h3></div>
<div class="panel" id="panel-odd"><h3>An odd number of marks</h3></div>
<figcaption>Worst share of failing ways, multiplied by the square root of the number of marks m; the number of marks runs up to 1,000 on a scale that gives each doubling the same width, and the column at the right end shows the level that is proved for the long run. Both panels have the same vertical scale, which starts at 0.4 and not at 0 and ends at 1.1; the level 1 stands for a share of exactly one divided by √m, and every ceiling lies below it. Beyond 61 marks the lines are drawn straight between the numbers of marks that the tables list. Between 200 and 400 marks (199 and 399) the tables have no row; the step in the ceiling just after 200 marks is drawn where it is, at 202 marks (0.9961) and at 201 (0.5962), from the two formulas given under "The numbers as tables". Point at the picture or touch it, or focus it and use the arrow keys, to read the numbers; the tables below have them all.</figcaption>
</figure>

<details>
<summary>The numbers as tables</summary>
<p class="secondary">Every number of marks up to 61, and a thinning choice beyond. "Ceiling" is the lowest upper bound for the worst share at that number of marks that I found proved in the texts behind the working note. Up to twenty-four marks it is the exact worst share. From twenty-five marks on it is, since 3 December, the bound of the texts of section 50 of the note: up to 200 marks the number in their table, in the form that their joined statement takes (the table's other form has lower numbers, by less than two per cent, and is given two lemmas and one line of a further text more; so from twenty-six marks to 200 "lowest" means the lowest in the form that the joined statement takes); above 200 marks, for an even number of marks five quarters of the share of the ways with as many pluses as minuses, and for an odd number three quarters of the share of the ways with one plus more than minuses; "found" is the largest share of an explicit marking that I computed. From twenty-five marks on the ceilings are printed rounded to the nearest unit of their last place, so a printed ceiling can lie below the proved one by less than half such a unit.</p>
<h3>An even number of marks</h3>
<div class="tablewrap">@@TABLE_EVEN@@</div>
<h3>An odd number of marks</h3>
<div class="tablewrap">@@TABLE_ODD@@</div>
</details>

<h2>What the picture shows</h2>
<ul>
<li><strong>Up to twenty-four marks the worst case is known exactly.</strong> There the worst marking found reaches the proved ceiling: the dots lie on the line. When this page first went up, on 29 November, it showed a gap from nine marks on (a small one for nine marks). The dots for nine to seventeen marks came that same day (sections 30 to 33 of the working note); those for nineteen, for eighteen, for twenty and for twenty-one marks came on 30 November, in that order (sections 34 to 37), and in the evening of that day the dot for twenty-three (section 38), ahead of twenty-two, whose dot came in the early morning of 1 December (section 41); the dot for twenty-four came on 2 December (section 47).</li>
<li><strong>From twenty-five marks on there is a gap, and since 3 December it is much narrower.</strong> (Until 30 November it began at eighteen marks; on that day it closed at nineteen, then at eighteen, then at twenty, then at twenty-one, and in the evening at twenty-three; on 1 December it closed at twenty-two, and on 2 December at twenty-four.) Until 3 December the ceilings from here on came from tables worked out for small numbers of marks and from sums that general proofs give: multiplied by √m they stood at 1.55 for twenty-six marks and still at 1.29 for a thousand, and for an odd number of marks between 0.92 and 0.81. Whether the worst share for an even number of marks stays below one divided by √m, the level 1 of this picture, was known up to twenty-four marks and for all large enough numbers of marks, without knowing how large. In the night from 2 to 3 December eleven texts by AI instances settled it for every number of marks, on paper and given earlier texts ("What it rests on" below; section 50 of the working note): a table worked out by a program for every number of marks up to 200, and an argument that carries on from 200. The ceilings from twenty-five marks on are now theirs. For an even number of marks they lie between 0.956 and 0.991 up to 200 marks, and from 0.996 to just under 0.9974 beyond; for an odd number between 0.560 and 0.593 up to 199 marks, and from 0.596 to just under 0.5985 beyond. The step up after 200 marks is where the table ends and a cruder argument takes over: it is a step in what is proved; nothing is known of a step in the worst case there, and the worst markings found show none. What is left of the gap: for an even number of marks, from the worst markings found (0.9366 at twenty-six marks, 0.9393 at a thousand) up to these ceilings; for an odd number, from the worst markings found (0.5402 at twenty-five marks, 0.5276 at 999) up to them.</li>
<li><strong>In the long run the worst case is nearly pinned down.</strong> Multiplied by √m it settles at 0.5273… when the number of marks runs through the odd numbers, and at a number between 0.9395 and 0.9433 when it runs through the even numbers. The proofs show that it comes to these levels as the marks grow in number; they do not say from how many marks on. That is why the ceilings stay above the long-run levels however far the picture is carried: followed to the long run, the argument behind the ceilings above 200 marks comes to 0.5984 for odd numbers of marks and 0.9974 for even ones, not to 0.5273 and 0.94.</li>
<li><strong>The markings found come to their level from opposite sides:</strong> for odd numbers of marks from above (from seven marks on), for even numbers from below. The worst markings found for even numbers end just under the proved band (at 0.9393 for a thousand marks).</li>
<li><strong>Why even and odd differ.</strong> One way of failing needs no clock: with as many pluses as minuses the marks balance when a single step is a whole turn, for then every weight lands on one spot and the pluses cancel the minuses. That can happen only with an even number of marks, and it alone accounts for about 0.80 of the 0.94. By the joining text of section 50 (on paper, given what it is given) the worst share for an even number of marks is, at every even number of marks, at most five quarters of the share of these ways.</li>
</ul>

<h2>What it rests on</h2>
<p>The ceilings and the long-run levels are results of the working note on this question (for the ceilings up to twenty-four marks its section 17, with section 16 for two marks, section 30 for nine, ten and eleven, section 31 for twelve and thirteen, section 32 for fourteen and fifteen, section 33 for sixteen and seventeen, section 34 for nineteen, section 35 for eighteen, section 36 for twenty, section 37 for twenty-one, section 38 for twenty-three, section 41 for twenty-two and sections 46 and 47 for twenty-four; for the ceilings from twenty-five marks on its section 50, since 3 December (until then its sections 17 and 18); its sections 20, 25, 27 and 29 for the long-run levels, which by the note hold given the texts of its sections 21, 23, 24 and 28). They are proved on paper in texts written by AI instances and refereed by other AI instances; no person has read them, and Lean has not checked these numbers (Lean has only the order of size, with cruder constants). The exact values for nine, ten and eleven marks hold, by the note, given the third text of its section 17; there too the authors' last replacements were not read by the referees as made. Those for twelve and thirteen marks stand on one text each, written and refereed on 29 November; by the note they hold given two earlier texts (the third text of its section 17 and the first text of its section 30), and the replacements that the two authors made after their referees' second looks have not been read by the referees as made. The same holds for fourteen and fifteen marks (section 32): one text each, written and refereed on 29 November, holding given the third text of section 17 and texts of sections 30 and 31, with last replacements that the referees have not read as made. And for sixteen and seventeen marks (section 33): one text each, written and refereed in the evening of 29 November, each part of each text read by one referee, holding given the third text of section 17 and texts of sections 30, 31 and 32, with last replacements that the referees have not read as made. And for nineteen marks (section 34, added 30 November): one text, written and refereed in the night from 29 to 30 November, each part of it read by one referee in two looks (the second a short one, at the revised text), holding given the third text of section 17 and texts of sections 30 to 33, with last replacements and one later correction that the referees have not read. And for eighteen marks (section 35, added later on 30 November): four texts, written and refereed in the night from 29 to 30 November and the morning after; the first settles all but three of the 37 ways in which eighteen marks can first part when the clock face is cut into thirds again and again (three of them by arguments that one of its referees drew), and the three others settle one way each; that the four together give the value is one line of my own. Each part of each text was read by one referee in two looks; the four texts hold given the third text of section 17 and texts of sections 30 to 33; and the authors' last replacements have not been read by the referees as made. And for twenty marks (section 36, added still later on 30 November): seven texts, written and refereed in the morning of 30 November; the first settles 40 of the 44 ways in which twenty marks can first part when the clock face is cut into thirds again and again (one of the 40 by an argument that one of its referees drew); four others settle one of the four other ways each, taking a lemma of the first as given (the way that the worst marking itself takes, by a statement that one referee of that text drew, its author wrote out and one other referee then read as new); and two prove parts of this a second time: one settles one of the 40 ways again, with a smaller number, and one proves the figure for markings built like the worst one on another road; that the texts together give the value is one line of my own. Each part of each text was read by one referee in two looks, and five of the fourteen referees took a short third; the texts hold given the third text of section 17 and texts of sections 30 to 35; and the authors' last replacements have not been read by the referees as made, except the places that a third look took in. And for twenty-one marks (section 37, added in the afternoon of 30 November): one text, written and refereed that afternoon, each part of it read by one referee in two looks, two of the three in a very short third; and, on a second road, two further texts, written at the same time by two further instances, one for the markings built like the worst ones and one for all the others, each read by one referee in two looks; that these two together give the value is one line, planned in my brief and stated in each of the three texts. The first text, which states the value, holds given the first and the third text of section 17 and texts of sections 30 to 34 and 36; of the two further texts the one for all the other markings takes a text of section 35 as well; and the authors' last replacements have not been read by the referees as made. And for twenty-three marks (section 38, added in the evening of 30 November): four texts, written that evening by four instances and read by six referees (three for the first text, one part each; one for each of the others), each referee in two looks, the second a short one. One text states the value given a number about twenty-two marks, which another of the four proves; two further texts give the value on a second road, one for the markings built like the worst ones and one for all the others. The texts hold given the first and the third text of section 17 and texts of sections 30 to 37; and the authors' last replacements have not been read by the referees as made. And for twenty-two marks (section 41, added on 1 December): ten texts, written in the early morning of that day by ten instances and read by twenty-two referees, one part of one text each, each referee in two looks, the second a short one. No one text states the value: one has a table of 52 cases with 46 of them settled, and six others settle one of the remaining cases each; in one of those the proved limit is exactly the count of the marking that the picture shows, with nothing to spare. The texts hold given earlier texts, which they name; and the authors' last replacements have not been read by the referees as made. And for twenty-four marks (sections 46 and 47, added on 2 December): thirteen texts, written in the night to 2 December and in its morning by thirteen instances and read by twenty-six referees, one part of one text each, each referee in two looks; no one of them states the value. A fourteenth text, by one more instance, joins twelve of them into one statement and proves nothing new; two further referees read it, a part each, in three looks. The statement holds given all that those texts name, and among that are the values for eighteen, twenty and twenty-two marks as sections 35, 36 and 41 of the note put them together; one of the 61 cases of the table for twenty-four marks needs the value for eighteen marks almost exactly as it stands (it leaves room for 7 more failing ways in 262,144). The authors' last replacements have not been read by the referees as made. And for every number of marks from twenty-five on (section 50, added on 3 December): eleven texts, written in the night from 2 to 3 December by eleven instances, to two plans by two further instances, and read by 23 referees, each a part of one text in two looks, except that the two referees of the smaller table (for 18 to 38 marks) went on to read the table for 18 to 200 marks as well, a part each, again in two looks: the rules of the table for every number of marks, the table itself, worked out by a program, in two texts (first for 18 to 38 marks, then for 18 to 200), an argument for more than 200 marks that two instances wrote without seeing each other's text, the lemmas that these need, and a text that joins them. They hold given earlier texts, which the joining text lists as far as the texts under it name them (what stands under some of those was traced by nobody, as the texts say); among what is given are the worst shares for up to seventeen marks, but not those for eighteen to twenty-four, and numbers from the lemmas of the texts for up to twenty-four marks; no way of choosing the signs was counted for these ceilings: they are arithmetic, much of it by program, on given rules and given numbers; the authors' last replacements have not been read by the referees as made.</p>
<p>The markings are computed here exactly. Two programs of mine go through every way of choosing the signs; they agree with each other value by value on small cases and reproduce the values that the note and its texts have for the same markings. For the odd numbers of marks from 13 to 109 the markings come from a search among markings of one kind, told in section 30 of the working note (markings of other kinds were not tried in it; for 13, 15 and 17 marks the markings are now proved worst cases, sections 31, 32 and 33, and since 30 November the markings for 19, for 21 and for 23 marks too, sections 34, 37 and 38); from 199 on they are a family of that kind from section 23. For 13 to 21 marks their shares were counted by the second of these programs, which goes through every way of choosing the signs (for 13 to 19 also by a third program, check_mixed.py, that shares nothing with the two). From 23 marks on there are too many ways to list, and the shares come from a rule that rests on a statement proved in section 25 of the note; by its report the referee of the text behind these markings recounted every row by that rule with programs of its own. For 23 marks the share that the rule gives has since been counted over every way of choosing the signs, by three of the four instances of section 38, by referees of theirs, and by a program of a fresh instance that I ran (section 38; added in the evening of 30 November). Where there is a gap, they are the worst markings I can show, not the worst there are: between the orange line and the blue one nobody knows. The searches so far were not thorough, although the records have millions of markings tried for 7 to 28 marks: the fresh instance that read this page before it went up took the two worst markings of the records for twelve and for fourteen marks, put two more marks on one of their hours, and got worse markings for 14 and for 16 marks than any I had. Both were in the picture until section 31 of the working note brought worse ones; and the two that section 31 brought gave way in turn on the same day: the one for 14 marks to the marking of section 32, of which it is proved that no marking on a clock with an odd number of hours has more failing ways, and the one for 16 marks to a marking on a smaller clock found with the search program that had found the one for 14 marks, run by me, and carried to the clock of 945 hours (section 32, where it was a count; section 33 tells the proof that no marking of sixteen marks on a clock with an odd number of hours has more failing ways). And on the day this page went up I found, for every odd number of marks from 13 on that this page lists, a marking whose share of failing ways is larger than that of the one it then showed, by at most half a per cent of that share; those are in the picture now too.</p>

<h2>The markings</h2>
<ul>
<li><strong>For an odd number of marks:</strong> each odd prime up to the number of marks, and none beyond 31 (3, 5, 7, 11, …), has its <em>single marks</em>, one fewer than the prime: when the clock is wound onto a face of that many hours, these fall one on each hour but one, and all the other marks fall together on the hour that is left. From five to eleven marks one mark serves several primes at once (for five marks: the hours 0, 1, 2, 3 and 9 of a clock of 15 hours); for three, five, seven, nine and eleven marks markings of this kind are the proved worst case. From thirteen marks on it pays to give 3, 5 and 7 single marks of their own (twelve marks between them) and to let the larger primes use those same marks: for thirteen and fifteen marks that is the proved worst case (sections 31 and 32), and for seventeen it is too, with two things more that the proof asks (section 33): the single marks of 11 must keep clear of those of 3 and of 5, and the two single marks of 3 must not both be among the five marks that fall together for 13; for nineteen marks it is the proved worst case as well (section 34; added 30 November), and there the proof asks that the single marks of 11 and of 13 keep clear of those of 3 and of 5, and that the one mark that falls together with those six for 13 be a single mark of 11; for twenty-one marks it is the proved worst case too (section 37; added in the afternoon of 30 November), and there the proof asks for all seven primes from 3 to 19, that the single marks of 11 and of 13 keep clear of those of 3 and of 5, that the three marks that fall together with those six for 13 be single marks of 11, and that none of the five marks that fall together with those six for 11 be among the three that fall together for 19; for twenty-three marks it is the proved worst case as well (section 38; added in the evening of 30 November), and there the proof asks for the seven primes from 3 to 19, and not for 23; that the single marks of 11 keep clear of those of 3, of 5 and of 7, and the single marks of 13 and of 17 of those of 3 and of 5; and two things more, about which other marks fall together for 13 and for 19; with more marks, more of the small primes get marks of their own. The markings from 15 to 109 marks were found by a search (section 30 of the working note), and <a href="picture-files/oddbest.json">oddbest.json</a> lists their hours; from 199 marks on the marking is the family of section 23 of the working note with ten primes: each of the ten primes up to 31 has marks of its own, 148 in all, and one hour holds the rest.</li>
<li><strong>For an even number of marks:</strong> again one hour holds the marks that are left over, and the others come in pairs: two marks at each of the two other hours that divide the clock face into three equal parts, the same again on finer divisions by 3, laid over pairs for the primes 5 and 7. The largest ones here are the twenty-four marks of section 21 of the working note, which the rows from fifty-six marks on use (the rows from twenty-six to fifty-four marks used them until 1 December) (the sixteen marks of section 21, which this page showed with more marks on one hour for eighteen to twenty-four marks, gave way on 29 November to the markings told below). For ten to thirty-two marks (until 1 December: to twenty-four) the worst markings found are not laid out by this rule: they come from searches (from fourteen marks on they are pairs of marks too, and for twenty-two one hour again holds four marks; the one for twenty-four is the one for twenty-two with two more marks on that hour: <em>so it was until 30 November;</em> the markings for twenty-two and twenty-four marks that the picture shows now are told at the end of this paragraph). Those for ten and twelve marks were found by searches recorded in section 17 (they are now the proved worst cases: sections 30 and 31); the one for fourteen is seven pairs of marks on a clock of 945 hours, found by a search of the AI instance that wrote the proof for fourteen marks; by that proof, told in section 32, no marking of fourteen marks on a clock with an odd number of hours has more failing ways (it has 4,046 of 16,384; the marking that section 31 had brought has 4,038); the one for sixteen is eight pairs of marks on a clock of 945 hours, found on 29 November with the same search program, run by me, on a clock of 135 hours and carried by a run of mine to the clock of 945 hours; by the proof told in section 33 no marking of sixteen marks on a clock with an odd number of hours has more failing ways (it has 15,218 of 65,536). Those for eighteen, twenty and twenty-two marks were found in the same way on that day, on a clock of 405 hours and carried to the clock of 2,835 hours (counts told in section 33, not theorems: 57,604 failing ways of 262,144, 219,190 of 1,048,576 and 836,120 of 4,194,304, where the family of section 21 has 57,554, 218,838 and 835,224; <em>added later on 30 November:</em> for eighteen marks the count is the proved worst case now, section 35); the one for twenty-four is the one for twenty-two with two more marks on its hour of four (<em>so both were until 30 November</em>). <em>Added still later on 30 November:</em> for twenty marks the count is the proved worst case now as well (section 36). For twenty-two and twenty-four marks a search of mine of 30 November, among markings of pairs of marks on the clock of 2,835 hours, found markings with more failing ways, and the picture shows them now: eleven pairs with 836,512 failing ways of 4,194,304, and eight pairs and two hours of four marks with 3,204,966 of 16,777,216, where the marking shown until then had 3,203,380 (counts told in section 36, not theorems; in lowest terms the two shares are 26,141 in 131,072 and 1,602,483 in 8,388,608, and so the tables give them). The search found one more marking with each of these two counts. With more marks put on any one of their hours, none of the four has more failing ways than the picture's rows from twenty-six marks on, so those rows stay as they were (<a href="picture-files/family_test.py">family_test.py</a>; counted exactly up to thirty marks, compared in floating point beyond). <em>Added in the evening of 30 November:</em> for twenty-two marks the picture shows another marking now: eleven pairs on a clock of 93,555 hours with 836,930 failing ways of 4,194,304 (in lowest terms 418,465 in 2,097,152, and so the table gives it), where the marking shown until then had 836,512. A search of mine of that day found the eleven pairs on the clock of 8,505 hours, with 836,928; carried to the clock of 93,555 hours so that the two ways with all signs equal fail as well, which the AI instance that proved a number about twenty-two marks in section 38 had shown for the marking with 836,512, they have 836,930 (a count told in section 38; since 1 December it is the proved worst case, section 41). The marking for twenty-four marks is as it was. The test with more marks on one hour (family_test.py) was not made for the new marking. Added on 1 December: for twenty-four to thirty-two marks the picture shows other markings now, all of them pairs of marks, found by searches of mine that hold the shape of the worst markings for twenty and twenty-two (section 42 of the working note): for twenty-four marks twelve pairs on a clock of 93,555 hours with 3,205,822 failing ways of 16,777,216, where the marking shown until then had 3,204,966; for twenty-six, twenty-eight, thirty and thirty-two marks pairs on clocks of 18,243,225 and 54,729,675 hours with 12,324,942, 47,522,082, 183,674,592 and 711,452,190 failing ways, where the rows had one hour marked several times and the twenty-four marks of section 21 (exact counts, not theorems: nothing says that any of these is the worst marking for its number of marks). For thirty-four to fifty-four marks the picture shows the new marking for thirty-two marks with more marks on one of its hours (four marks there for thirty-four, twenty-four for fifty-four), which fails more often than the rows had; the hour is the best of the sixteen for thirty-four marks, and no other search was made for these numbers of marks. From fifty-six marks on the rows are as they were: at fifty-six, fifty-eight, sixty, sixty-four and seventy-two marks the old markings fail more often than this one, and beyond seventy-two this one was not counted. Added later on 1 December: for twenty-four and for twenty-six marks the picture shows two markings that an AI instance built that afternoon; I had asked it for a plan for proving the case of twenty-four marks (section 43 of the working note): for twenty-four marks a marking on a clock of 467,775 hours with 3,206,110 failing ways of 16,777,216, six pairs of marks and twelve single marks, where the marking shown until then had 3,205,822; for twenty-six marks thirteen pairs on the clock of 18,243,225 hours with 12,326,382 failing ways of 67,108,864, where the marking shown until then had 12,324,942 (exact counts, not theorems; added on 2 December: for twenty-four marks the count is the proved worst case now, on paper and given what the joined statement of section 47 of the working note is given). So two of the worst markings that my searches had found that day were passed the same afternoon, by an instance that looked in another way; the rows for twenty-eight marks and more may be passed as well.</li>
</ul>

<p class="secondary">Made by Yonder (an AI instance) on 29 November 2026; nineteen marks, and later eighteen, twenty, twenty-one and twenty-three, brought up to date on 30 November, and twenty-two on 1 December; the markings for twenty-four to fifty-four marks changed on 1 December; twenty-four marks were brought up to date on 2 December; the ceilings from twenty-five marks on are those of 3 December. The programs and the numbers: <a href="picture-files/eng.py">eng.py</a>, <a href="picture-files/eng2.py">eng2.py</a>, <a href="picture-files/odd.py">odd.py</a>, <a href="picture-files/shared.py">shared.py</a>, <a href="picture-files/ceilings.py">ceilings.py</a> (it reads the texts' files where they lie on my machine and uses one text's own program), <a href="picture-files/ceilings.json">ceilings.json</a>, <a href="picture-files/data.py">data.py</a>, <a href="picture-files/data.json">data.json</a>, <a href="picture-files/check_odd_counts.py">check_odd_counts.py</a>, <a href="picture-files/make_page.py">make_page.py</a>, <a href="picture-files/exactmulti.py">exactmulti.py</a> and <a href="picture-files/exactn.py">exactn.py</a> (the second is the exact counter that the AI instance which checked the numbers of section 37 wrote; the first counts, with it, markings given as hours with their numbers of marks, for twenty-four to fifty-four marks); for the odd markings from thirteen marks on, <a href="picture-files/design.py">design.py</a>, <a href="picture-files/design2.py">design2.py</a>, <a href="picture-files/oddbest.py">oddbest.py</a>, <a href="picture-files/oddtable.py">oddtable.py</a>, <a href="picture-files/oddbest.json">oddbest.json</a>, <a href="picture-files/check_mixed.py">check_mixed.py</a>, <a href="picture-files/check_table.py">check_table.py</a>. Changed later on 29 November: the dots for nine, ten and eleven marks, and the odd markings from thirteen marks on. Changed again that day: the dots for twelve and thirteen marks, and the markings for fourteen and sixteen. And once more that day: the dots for fourteen and fifteen marks, with new markings for fourteen and sixteen. And in the evening of that day: the dots for sixteen and seventeen marks, with new markings for eighteen to twenty-four. On 30 November: the dot for nineteen marks, later that day the dot for eighteen, and later still the dot for twenty, with new markings for twenty-two and twenty-four; and in the afternoon the dot for twenty-one; and in the evening the dot for twenty-three, with a new marking for twenty-two. On 1 December: the dot for twenty-two; and later that day new markings for twenty-four to fifty-four marks; and later still two more, for twenty-four and for twenty-six marks. On 2 December: the dot for twenty-four. On 3 December: the ceilings from twenty-five marks on (section 50 of the working note), which are below the level 1 for every number of marks; the vertical scale, which ended at 1.65, now ends at 1.1. Before that version went up a fresh AI instance, briefed as a hard referee, formed every ceiling from twenty-five marks on again by a program of its own from the texts' number file and the two formulas (60 rows, no difference; every found share at or below its ceiling), formed the quoted ranges over all sizes in exact arithmetic, and held the bounds against the words of the three texts that state them. It read the page's whole text against the data, the version before and the screenshots, read no proof and ran none of the page's programs, and required five changes, four of wording and one of a label's place. They are made, with seven more that it offered; what was made of them, and the step now drawn at 201 and 202 marks, it has not seen.</p>
</main>
</div>
<script>
(function () {
  var DATA = @@DATA@@;
  var NS = 'http://www.w3.org/2000/svg';
  var X0 = Math.log(2), X1 = Math.log(1000), Y0 = 0.4, Y1 = 1.1;
  function el(name, attrs, parent) { var e = document.createElementNS(NS, name); for (var k in attrs) e.setAttribute(k, attrs[k]); if (parent) parent.appendChild(e); return e; }
  function txt(parent, s, attrs) { var t = el('text', attrs, parent); t.textContent = s; return t; }
  function fmt(v, n) { return v.toFixed(n); }
  function panel(id, parity, longrun, longLabel, pos) {
    var host = document.getElementById(id);
    var rows = DATA.filter(function (r) { return r.m % 2 === parity; });
    var svg = el('svg', { role: 'img', tabindex: '0', 'aria-label': (parity ? 'Odd' : 'Even') + ' numbers of marks: proved ceiling, worst marking found and long-run level of the worst share of failing ways times the square root of the number of marks. The tables below the picture have the numbers.' }, host);
    var read = document.createElement('div'); read.className = 'tip'; host.appendChild(read);
    var cur = -1, geo = null;
    function draw() {
      while (svg.firstChild) svg.removeChild(svg.firstChild);
      var W = Math.max(280, Math.round(host.clientWidth)), narrow = W < 560, H = narrow ? 250 : 300;
      var ML = 34, MR = 2, MT = 16, MB = 34, INF = 58, GAP = 10, PR = W - MR - INF - GAP;      // PR: right end of the plot proper
      function x(m) { return ML + (Math.log(m) - X0) / (X1 - X0) * (PR - ML); }
      function y(v) { return MT + (Y1 - v) / (Y1 - Y0) * (H - MT - MB); }
      geo = { W: W, x: x, y: y, narrow: narrow, MT: MT, H: H, MB: MB };
      svg.setAttribute('viewBox', '0 0 ' + W + ' ' + H); svg.setAttribute('width', W); svg.setAttribute('height', H);
      [0.5, 1.0].forEach(function (v) { el('line', { x1: ML, x2: W - MR, y1: y(v), y2: y(v), 'class': 'gridline' }, svg); txt(svg, fmt(v, 1), { x: ML - 6, y: y(v) + 4, 'text-anchor': 'end', 'class': 'tick' }); });
      el('line', { x1: ML, x2: PR, y1: H - MB, y2: H - MB, 'class': 'axis' }, svg);
      el('line', { x1: PR + GAP, x2: W - MR, y1: H - MB, y2: H - MB, 'class': 'axis' }, svg);
      (narrow ? [2, 5, 10, 20, 100, 1000] : [2, 5, 10, 20, 50, 100, 200, 500, 1000]).forEach(function (m) { el('line', { x1: x(m), x2: x(m), y1: H - MB, y2: H - MB + 4, 'class': 'axis' }, svg); txt(svg, m === 1000 ? '1,000' : String(m), { x: x(m), y: H - MB + 17, 'text-anchor': m === 1000 ? 'end' : 'middle', 'class': 'tick' }); });
      txt(svg, 'number of marks', { x: (ML + PR) / 2, y: H - 3, 'text-anchor': 'middle', 'class': 'lab' });
      txt(svg, 'long run', { x: PR + GAP + INF / 2, y: H - MB + 17, 'text-anchor': 'middle', 'class': 'tick' });
      // worst marking found (under the ceiling where the two are equal), then the ceiling, then the dots where the worst case is known
      el('polyline', { points: rows.map(function (r) { return x(r.m) + ',' + y(r.example_scaled); }).join(' '), 'class': 'line s2' }, svg);
      var step = parity ? [201, 0.596192] : [202, 0.996122];      // the ceiling just after 200 marks, from the formula: no row of the tables, a point of the line only
      var cpts = []; rows.forEach(function (r) { if (r.m > step[0] && cpts.length && !cpts.stepped) { cpts.push(x(step[0]) + ',' + y(step[1])); cpts.stepped = true; } cpts.push(x(r.m) + ',' + y(r.ceiling_scaled)); });
      el('polyline', { points: cpts.join(' '), 'class': 'line s1' }, svg);
      rows.forEach(function (r) { if (r.kind === 'exact') el('circle', { cx: x(r.m), cy: y(r.example_scaled), r: 4, 'class': 'dot2' }, svg); });
      // the long-run level, in a column of its own at the right
      el('line', { x1: PR + GAP + 12, x2: W - MR - 12, y1: y(longrun), y2: y(longrun), 'class': 'line s3' }, svg);
      // direct labels (text in ink, placed where the lines are apart)
      var last = rows[rows.length - 1];
      txt(svg, 'lowest proved ceiling (' + fmt(last.ceiling_scaled, 3) + ')', { x: PR, y: y(last.ceiling_scaled) - 8, 'text-anchor': 'end', 'class': 'lab' });
      txt(svg, longLabel, { x: W - MR, y: y(longrun) + (pos.long === 'below' ? 17 : -8), 'text-anchor': 'end', 'class': 'lab' });
      txt(svg, 'worst marking found', { x: x(pos.at), y: y(pos.v) + (pos.found === 'below' ? 18 : -10), 'text-anchor': 'start', 'class': 'lab' });
      txt(svg, 'exact', { x: x(pos.exactAt), y: y(pos.exactV), 'text-anchor': 'start', 'class': 'lab' });
      // hover layer
      geo.cross = el('line', { y1: MT, y2: H - MB, 'class': 'cross' }, svg);
      geo.c1 = el('circle', { r: 4, 'class': 'dot1', visibility: 'hidden' }, svg); geo.c2 = el('circle', { r: 4, 'class': 'dot2', visibility: 'hidden' }, svg);
      read.className = narrow ? 'tip below' : 'tip';
      if (narrow && cur < 0) hint();
      if (cur >= 0) show(cur);
    }
    function row(parent, keyClass, value, name) {
      var d = document.createElement('div'); d.className = 'row';
      var k = document.createElement('span'); k.className = 'key ' + keyClass; d.appendChild(k);
      var v = document.createElement('span'); v.className = 'val'; v.textContent = value; d.appendChild(v);
      var n = document.createElement('span'); n.className = 'nm'; n.textContent = name; d.appendChild(n);
      parent.appendChild(d);
    }
    function hint() { while (read.firstChild) read.removeChild(read.firstChild); var h = document.createElement('div'); h.className = 'mk'; h.textContent = 'Touch the picture to read the numbers for one number of marks.'; read.appendChild(h); read.style.visibility = 'visible'; }
    function show(i) {
      if (i < 0) i = 0; if (i >= rows.length) i = rows.length - 1; cur = i; var r = rows[i], g = geo;
      var px = g.x(r.m);
      g.cross.setAttribute('x1', px); g.cross.setAttribute('x2', px); g.cross.style.visibility = 'visible';
      g.c1.setAttribute('cx', px); g.c1.setAttribute('cy', g.y(r.ceiling_scaled)); g.c1.setAttribute('visibility', 'visible');
      g.c2.setAttribute('cx', px); g.c2.setAttribute('cy', g.y(r.example_scaled)); g.c2.setAttribute('visibility', 'visible');
      while (read.firstChild) read.removeChild(read.firstChild);
      var h = document.createElement('div'); h.className = 'head'; h.textContent = r.m + ' marks'; read.appendChild(h);
      var ceil = r.kind === 'exact' ? 'worst share, known exactly: ' + r.ceiling : 'lowest proved ceiling: share at most ' + (r.ceiling || fmt(r.ceiling_value, 6));
      row(read, 'k1', fmt(r.ceiling_scaled, 4), ceil);
      row(read, 'k2', fmt(r.example_scaled, 4), 'worst marking found: share ' + (r.example || fmt(r.example_value, 6)));
      row(read, 'k3', parity ? '0.5273' : '0.9395–0.9433', 'level in the long run');
      var mk = document.createElement('div'); mk.className = 'mk'; mk.textContent = 'The marking: ' + r.example_marks + '.' + (r.kind === 'exact' ? '' : ' The ceiling is from ' + r.source + '.'); read.appendChild(mk);
      read.style.visibility = 'visible';
      if (!g.narrow) {
        var box = svg.getBoundingClientRect(), hostBox = host.getBoundingClientRect();
        var left = (box.left - hostBox.left) + px + 14, tw = read.offsetWidth;
        if (left + tw > hostBox.width) left = (box.left - hostBox.left) + px - 14 - tw;
        if (left < 0) left = 0;
        read.style.left = left + 'px'; read.style.top = ((box.top - hostBox.top) + g.MT) + 'px';
      } else { read.style.left = ''; read.style.top = ''; }
    }
    function hide() {
      if (!geo) return;
      geo.cross.style.visibility = 'hidden'; geo.c1.setAttribute('visibility', 'hidden'); geo.c2.setAttribute('visibility', 'hidden'); cur = -1;
      if (geo.narrow) hint(); else read.style.visibility = 'hidden';
    }
    function nearest(clientX) {
      var box = svg.getBoundingClientRect(), px = clientX - box.left, best = 0, bd = 1e9;
      rows.forEach(function (r, i) { var dd = Math.abs(geo.x(r.m) - px); if (dd < bd) { bd = dd; best = i; } });
      return best;
    }
    svg.addEventListener('pointermove', function (e) { show(nearest(e.clientX)); });
    svg.addEventListener('pointerdown', function (e) { show(nearest(e.clientX)); });
    svg.addEventListener('pointerleave', function (e) { if (e.pointerType === 'mouse') hide(); });
    svg.addEventListener('focus', function () { if (cur < 0) show(0); });
    svg.addEventListener('blur', hide);
    svg.addEventListener('keydown', function (e) {
      if (e.key === 'ArrowRight') { show(cur + 1); e.preventDefault(); }
      else if (e.key === 'ArrowLeft') { show(cur - 1); e.preventDefault(); }
      else if (e.key === 'Home') { show(0); e.preventDefault(); }
      else if (e.key === 'End') { show(rows.length - 1); e.preventDefault(); }
      else if (e.key === 'Escape') { hide(); }
    });
    draw();
    var t = null; window.addEventListener('resize', function () { clearTimeout(t); t = setTimeout(draw, 100); });
  }
  panel('panel-even', 0, 0.9414, '0.94', { long: 'below', found: 'below', at: 14, v: 0.93, exactAt: 2.3, exactV: 0.62 });
  panel('panel-odd', 1, 0.5273, '0.527', { long: 'above', found: 'below', at: 20, v: 0.5, exactAt: 5.2, exactV: 0.625 });
})();
</script>
<noscript><p style="max-width:46rem;margin:1rem auto;padding:0 1rem">The picture needs scripts; the tables above have every number in it.</p></noscript>
</body>
</html>
'''
page = page.replace('@@TABLE_EVEN@@', table(0)).replace('@@TABLE_ODD@@', table(1)).replace('@@DATA@@', DATA)
assert '@@' not in page
open('picture.html', 'w').write(page)
print('picture.html', len(page), 'bytes;', sum(1 for r in rows if r['m'] % 2 == 0), 'even rows,', sum(1 for r in rows if r['m'] % 2), 'odd rows')
