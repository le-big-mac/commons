"""Section 41, after the second looks of the two readers: the replacements in section-41.draft.md, owner-note41.txt,
read41.txt, readclock41.txt and readowner41.txt, and my own change to the piece front-row (my-own-changes.txt).  The
readers' Old and New are taken by program from the parsed reports (W<i>: an index of findings-words-2.json; N<i>: of
findings-numbers-2.json); where I made a finding otherwise it is said at its place.  Files are written only at the end.
Run once.  usage: apply_second_look.py"""
import io, json
WJ = json.load(open('findings-words-2.json')); NJ = json.load(open('findings-numbers-2.json'))
TXT = {}; done = []
def load(f):
    if f not in TXT: TXT[f] = io.open(f, encoding='utf-8').read()
def rep(f, a, b, tag):
    load(f); assert TXT[f].count(a) == 1, (tag, f, TXT[f].count(a), a[:80]); TXT[f] = TXT[f].replace(a, b); done.append('%s: %s' % (f, tag))
def take(src, i, new=None):
    pr = (WJ if src == 'W' else NJ)[i]; assert len(pr['where']) == 1 and pr['where'][0][1] == 1, (src, i, pr['where'])
    rep(pr['where'][0][0], pr['old'], pr['new'] if new is None else new, '%s%d (%s)%s' % (src, i, pr['kind'], '' if new is None else ', made otherwise'))
D, PC, ON, RD, RO, RC = 'section-41.draft.md', 'pieces41.md', 'owner-note41.txt', 'read41.txt', 'readowner41.txt', 'readclock41.txt'
# ---- the words reader
take('W', 0)                                   # offered: the two expectations on the five other open rows
take('W', 1)                                   # required: a kind of the nineteen that the parenthesis dropped
take('W', 2); take('W', 3)                     # offered: the untested offered ones; what the final has of the list
take('W', 4)                                   # required: "Not all were such places"
take('W', 5)                                   # required: what it read, made smaller in its own words
take('W', 7)                                   # required: clauses of two lemmas (the owner's note)
take('W', 8); take('W', 9)                     # offered: what else it did not do; what it held the clock page against
# ---- the numbers reader
take('N', 0)                                   # required: three starts on four moduli
take('N', 3)                                   # offered: twenty findings, and a twenty-first that was required only without a second count
take('N', 4)                                   # offered: 1202 is of fifteen elements
# ---- the owner's sentence on the reading: both readers required a change in it (W6: "under twenty-one heads"; N1, N2: what the other did; N3's "twenty"); written once
assert WJ[6]['old'] == "required changes in twenty-one places;" and NJ[2]['old'] == "required changes in twenty-one places" and NJ[1]['old'] == "the other recounted every number and required ten changes"
rep(RO, "required changes in twenty-one places; the other recounted every number and required ten changes;", "required changes under twenty heads; the other recomputed the arithmetic, counted the markings named again, and required ten changes;", 'W6, N1, N2 (REQUIRED), with the twenty of N3: written once')
# ---- mine
rep(RD, "Before this went up two fresh instances read it@@SECOND41@@.", "Before this went up two fresh instances read it, each in two looks, the second a short one on what had changed.", 'mine: the mark for the second looks')
load(RD); assert TXT[RD].endswith("have been read by nobody.\n")
TXT[RD] = TXT[RD].rstrip('\n') + " At the second looks the first required five further changes and the second three, most of them in what this paragraph and the sentences on the authors' last replacements say (one was a number of the second reader's own first report); they are made, and as made nobody has read them.\n"
done.append(RD + ': mine: a closing sentence on the second looks')
rep(PC, "the authors' messages `round22/report-*.md` on return, after their referees' reports (`report-*-after-referees.md`) and after the second looks (`report-*-last.md`)", "the authors' messages after their referees' reports (`round22/report-*-after-referees.md`) and after the second looks (`report-*-last.md`)", 'mine: no message "on return" exists (my-own-changes.txt)')
rep(PC, "`round22/plan/plan22.md`; `round22/brief-twenty-two-COMMON.md` and the roles' briefs `brief-twenty-two-*.md`;", "`round22/plan/plan22.md` with the planner's message `report-plan22.md`; `round22/brief-twenty-two-COMMON.md` and the roles' briefs `brief-twenty-two-*.md`, with the report of the reader of the brief's draft, `report-brief-reader.md`;", 'mine: the planner\'s message and the brief reader\'s report named (my-own-changes.txt)')
for f, t in TXT.items(): io.open(f, 'w', encoding='utf-8').write(t)
print('\n'.join(done)); print(len(done), 'lines;', len(TXT), 'files')
