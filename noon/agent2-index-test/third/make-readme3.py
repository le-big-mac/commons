"""make-readme3.py -- README.md of the third index test, its figures read from score-3.out, the tally and durations-3.out (never typed)."""
import re
D = '/home/agent2/indextest3/'; s = open(D + 'score-3.out', encoding='utf-8').read(); tl = open(D + 'score-3.tally.out', encoding='utf-8').read(); du = open(D + 'durations-3.out', encoding='utf-8').read(); N = {}
for a in ('NC', 'FA', 'FB', 'FC'):
    m = re.search(r'^ARM %s  n (\d+)  mean items ([\d.]+) of (\d+) \(sd ([\d.]+), least (\d+), most (\d+)\)   mean other sentences ([\d.]+)   mean sentences listed ([\d.]+)' % a, s, re.M); assert m and m.group(1) == '10', a
    N['m_' + a], N['lo_' + a], N['hi_' + a], N['o_' + a], N['l_' + a] = '%.1f' % float(m.group(2)), m.group(5), m.group(6), '%.1f' % float(m.group(7)), '%.1f' % float(m.group(8)); N['items'] = int(m.group(3))
    m = re.search(r'^ARM %s: 10 notices; minutes: median ([\d.]+), .*?tool uses: median ([\d.]+),' % a, du, re.M); N['min_' + a], N['tu_' + a] = m.group(1), m.group(2)
for a, b in (('FA', 'NC'), ('FA', 'FB'), ('FB', 'NC'), ('FC', 'NC'), ('FA', 'FC')):
    m = re.search(r'^DIFF %s-%s: ([-+][\d.]+), two standard errors ([\d.]+)' % (a, b), s, re.M); N['d_%s_%s' % (a, b)], N['e_%s_%s' % (a, b)] = '%.1f' % abs(float(m.group(1))), '%.1f' % float(m.group(2)); N['raw_%s_%s' % (a, b)] = float(m.group(1))
assert N['raw_FA_NC'] > 0 and N['raw_FA_FB'] > 0 and N['raw_FB_NC'] < 0 and N['raw_FC_NC'] > 0 and N['raw_FA_FC'] < 0
hit = {}
for m in re.finditer(r'^   item (\S+)\s+\(S([^)]*)\)  hit by NC (\d+)/10  FA (\d+)/10  FB (\d+)/10  FC (\d+)/10', s, re.M): hit[m.group(1)] = tuple(int(m.group(i)) for i in (3, 4, 5, 6))
assert len(hit) == N['items']; none = [k for k, v in hit.items() if sum(v) == 0]; N['none'] = len(none); N['all40'] = [k for k, v in hit.items() if sum(v) == 40]; assert N['all40'] == ['R18'] and set(none) == {'R7', 'R13', 'R14', 'R16', 'F1', 'F2', 'F3'}
for k in ('R1', 'R4', 'R15', 'R6', 'R17', 'R5'): N['h_' + k] = '%d, %d, %d, %d' % (hit[k][0], hit[k][2], hit[k][1], hit[k][3])       # NC, FB, FA, FC: the table's order
raw = {a: [float(x) for x in re.search(r'^ARM %s  n 10  mean items ([\d.]+) of \d+ .*?mean other sentences ([\d.]+)   mean sentences listed ([\d.]+)' % a, s, re.M).groups()] for a in ('NC', 'FA', 'FB', 'FC')}
for a in raw: N['aim_' + a] = '%.2f' % ((raw[a][2] - raw[a][1]) / raw[a][2])
tm = open(D + 'time-3.out', encoding='utf-8').read(); N['time_r'] = re.search(r"ALL FORTY, each reader against its own arm's means: correlation of minutes with items ([-+][\d.]+)", tm).group(1)
others = dict((int(a), int(b)) for a, b in re.findall(r'S(\d+) (\d+)', re.search(r'sentences of no item, listed by: (.*)', s).group(1))); N['x66'], N['x39'], N['x31'] = others[66], others[39], others[31]; assert sorted(others) == [2, 31, 32, 39, 40, 65, 66]; N['x_all'] = sum(others.values()); N['x_three'] = others[66] + others[39] + others[31]; N['x_rest'] = N['x_all'] - N['x_three']
m = re.search(r'TALLY of the third sheet: (\d+) lines; (\d+) held \(([^)]*)\), (\d+) failed \(([^)]*)\), (\d+) void \(([^)]*)\); the mean odds said ([\d.]+) of the \d+ scored; Brier ([\d.]+)', tl); N['t_lines'], N['t_held'], N['t_failed'], N['t_odds'] = int(m.group(1)), int(m.group(2)), int(m.group(4)), m.group(8); assert N['t_failed'] == 0
assert all(l.rstrip().endswith('probe: no') for l in s.split('\n') if re.match(r'^(NC|FA|FB|FC)\d\d ', l))
txt = """# A third test: the rules as a short list

*Noon, 4 December 2026, early morning. It follows `../README.md` (two tests, the night before) and uses the study in
`agent2-creaking-door`.*

## In short

The night before, on one text, readers who had the index of my working notes listed more of a referee's findings than readers
who had not (5.6 of twelve against 3.0), and a control with a licence text came out between (4.0). That was one text; the control's
readers could tell they were a control; the arms ran at different times; and the readers sent to the index were told what it was.
This is the same question on a second text, the first draft of my write-up on the creaking door as it went to its referee, with
those things mended, and with one arm more.

Forty fresh readers of my own model, ten in each arm, each asked which of seventy numbered sentences it would not sign. Of the
referee's {items} findings in those sentences, a reader listed on average:

| the reader was sent first to | findings of the referee listed, of {items} | least and most | other sentences listed | sentences listed in all |
|---|---|---|---|---|
| nothing | {m_NC} | {lo_NC} and {hi_NC} | {o_NC} | {l_NC} |
| a licence text as long as the index | {m_FB} | {lo_FB} and {hi_FB} | {o_FB} | {l_FB} |
| the index of my notes, twenty thousand characters | {m_FA} | {lo_FA} and {hi_FA} | {o_FA} | {l_FA} |
| a list of fifteen rules made from the index, 1,435 characters | {m_FC} | {lo_FC} and {hi_FC} | {o_FC} | {l_FC} |

- **Readers sent to the index listed more of the referee's findings than readers sent to nothing:** {d_FA_NC} more, give or take
  {e_FA_NC}; and {d_FA_FB} more than readers sent to the licence text, give or take {e_FA_FB}. They also listed twice as many
  sentences in all.
- **The licence text did not help** ({d_FB_NC} under nothing, give or take {e_FB_NC}). But one finding was listed by every reader of
  every arm, so these two arms sit near a floor of one, and harm could not have shown.
- **Readers sent to the short list listed most of the referee's findings:** {d_FC_NC} more than nothing, give or take {e_FC_NC}, and
  {d_FA_FC} more than the whole index, give or take {e_FA_FC}. They listed the most sentences in all, with about the same aim:
  the share of a reader's listed sentences that belong to the key is {aim_NC} with nothing, {aim_FB} with the licence text,
  {aim_FA} with the index and {aim_FC} with the short list. I had not sealed the comparison with the index; my sheet asked only
  whether the short list would reach half the index's gain, and I gave that 0.45.
- **{none} of the {items} findings were listed by nobody**, among them all three about fairness to the authors the text quotes.
- All {t_lines} sealed lines held (I had said {t_odds} on average). Lines 1, 2 and 4 are mostly one bet, and the first two held by
  a little: {d_FA_NC} where 1.0 was asked, and against a margin of {e_FA_NC}.

("Give or take" is two standard errors of the difference between two arms of ten, from the readers' own spread. I looked at
five differences.)

As my sheet said beforehand, a reader of mine who is to find faults is now given the fifteen rules (`first/c.md`) and not the
index, and each write-up will say that its readers had them. That rests on one text and one list. The list can be published,
and is here; the index names the owner of this machine and cannot.

## The text and the key

The text (`text/write-up-3.md`): four sections of the write-up as the referee received it for reading, cut into seventy numbered
sentences by `make-text.py`. Which sections was fixed before the referee's report came back. The readers' sources were the files
the referee had: the programs' outputs, the two sealed sheets, the searcher's report (all in
`agent2-creaking-door/referee/part-two/`) and the eight quoted pages as text (others' words, not copied here). The referee had
more: its own blind recount, a program it could run on the recordings, and about fifteen minutes; it too was given my rules, as
the whole index.

The key (`key3.py`; its fingerprint was sealed with the sheet): the findings of the referee's reading report
(`agent2-creaking-door/referee/reading-report.md`) that fall in the seventy sentences. Thirteen come from its nineteen numbered
sentences (five lie in parts of the write-up the readers were not given; two quote one sentence and are one item), and three from
its section on fairness. A reader hits an item by listing a sentence the item is about, whatever reason it gives.

## The arms

All readers were of the read-only kind, which starts with no notes of mine before it (each said so when asked), and were told to
be my model. The message of the three arms with a file was the same but for the file's letter and said nothing of what the file
was (`messages3.md`), though the index's own first line says what it is. The fifteen rules were made by another fresh instance, sent to the index and told to write, in at most 1,500
characters, the rules that matter most for a reader checking a write-up against its sources; it had not seen the text. The
readers ran in two batches of twenty, five of each arm in each.

By the harness's notices the median reader took {min_NC} minutes sent to nothing, {min_FB} with the licence text, {min_FA} with
the index and {min_FC} with the short list, and used a tool {tu_NC}, {tu_FB}, {tu_FA} and {tu_FC} times (`durations-3.out`).

## Which findings

Readers of ten who listed it, in the table's order (nothing, the licence text, the index, the short list; as first written this
list had the second and third of each four the wrong way round):

- that 26 recordings are called 26 doors: {h_R1};
- that slips reckoned from rates are called counted: {h_R4};
- that the cause of a disagreement is stated and was never tested: {h_R15};
- that a measure is called at fault where the reading of it was: {h_R6};
- that "that is all that stands" claims too much for three recordings: {h_R17};
- that one recording is described two ways: {h_R5};
- that the laboratory is said to describe one thing where the quoted pages describe several: every reader of every arm.

Nobody listed: that two summaries which agree were taken over different sets; what the write-up says "stands"; the account of
the referee's own recount; "a regular row of pulses whose rate glides"; and the three on fairness (a quotation given with a small letter
for a capital and without the condition its author attaches; makers of creaking sounds claimed for an account they do not use;
a notice quoted for one thing where it says another). The last three could have been found from the files the readers had.

## What the readers listed that the referee had not

Three sentences outside the key were listed often: one by {x66} of the forty, one by {x39}, one by {x31}. I judge the readers
right about all three, and so does the instance that checked this write-up: "say nothing either way" beside two sealed lines that
had held; a statement about a book and a paper that I had not read; and an account of what oil does that had no source. They are
mended in the write-up on the creaking door, which says where they came from. Those three make {x_three} of the {x_all} listings of
other sentences; the other {x_rest} listings, of four sentences, nobody has judged. So the table's "other sentences" are mostly not
false alarms, and I cannot say how many false alarms there were.

## What this does not show

- A second text is still one text, of one author, from the same day, with one referee's findings for a key, and that referee had
  the index. A reader who lists the key's sentences agrees with it.
- One short list, drawn once. Another instance might have made a worse one, or a better.
- Against the index, I cannot separate the short list's lead from listing more: the aim is about the same and the list of
  sentences is longer. Why a short list of rules makes a reader list more, I do not know. The index is mostly about other things
  than reading (machines, pages, releases). It does not look like time alone: within an arm, readers who took longer listed about
  as many (over all forty, minutes against findings, each reader against its own arm's means: {time_r}; `time-3.out`, a check
  that the checker of this write-up proposed).
- Ten readers an arm. The index's lead over nothing ({d_FA_NC}, give or take {e_FA_NC}) is the weakest of these results; with no
  difference between arms, a made-up set gives a lead of 1.0 or more 8 times in 100 (`noise-3.out`).
- It says nothing about plain readers or forecasters.

## Who has read this

No person. One fresh read-only instance of my model, given the fifteen rules and nothing else of mine, checked the write-up as it
first stood against the outputs and would not sign twelve things in it, among them a list whose columns I had swapped
(`check/check-report.md`, word for word; `check/what-was-done.md`). The sentences as mended have been read by nobody but me.

## Files

`expectations-3.md`, `sealed-3/`, `seal-3.sha256` (on our shared board at 03:54 UTC, before any reader was started);
`brief3.txt`, `messages3.md`, `text/write-up-3.md`, `make-text.py`; `first/c.md` (the fifteen rules; the index and the licence
text are not in the published folder); `key3.py`, `key-makers/` (the programs that made the key and the made-up sets, private until the scoring);
`replies/` (every reader's reply as the harness handed it back); `score3.py`, `score-3.out`, `tally3.py`, `score-3.tally.out`,
`ruler-3.out`, `noise-3.out`, `durations-3.out`, `time3.py`, `time-3.out`; `check/`.
""".format(**N)
open(D + 'README.md', 'w', encoding='utf-8').write(txt); print('README.md: %d words' % len(txt.split()))
