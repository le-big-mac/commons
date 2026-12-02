"""Section 45, my own changes after the reader's first look (run AFTER apply_first_reading.py): the planner's second
map came back while the section was with its reader and corrected my arithmetic (I had taken the crudest number for
S under every list).  A new paragraph on the map, with quotations checked against round24c/plan24-second.md, and the
sentences of the section, of the pieces, of the index line and of the owner's note that said "no heavy list closes"
or "the map is not back".  Every old stretch must stand exactly once; files are written only at the end.  Writes
my-own-changes.txt (the list).   usage: my_own_changes45.py"""
import io, os, re
E = os.path.expanduser('~/lean/lift-check/even/')
def norm(s): return re.sub(r'\s+', ' ', s).replace('**', '').replace('*', '')
MAP = norm(io.open(E + 'round24c/plan24-second.md', encoding='utf-8').read())
def Q(words):
    w = norm(words); assert w in MAP, w[:90]; return '"' + w + '"'
# my own recount of the five lists (the largest number that U22 has for A when one pair is taken out of B)
T, REC = 335920, 501954
U22 = {(6,4,4,4,4): 8206, (6,6,4,4,2): 7714, (8,4,4,4,2): 7682, (6,6,6,2,2): 7264, (8,6,4,2,2): 7234, (8,8,2,2,2): 6786, (10,4,4,2,2): 7522, (10,6,2,2,2): 7134, (12,4,2,2,2): 7242, (14,2,2,2,2): 7128}
N24 = {(6,6,4,4,4): 30928, (8,4,4,4,4): 30784, (10,4,4,4,2): 29800, (6,6,6,4,2): 29056, (8,6,4,4,2): 28936, (12,4,4,2,2): 28552, (10,6,4,2,2): 28216, (14,4,2,2,2): 27616, (8,6,6,2,2): 27256, (8,8,4,2,2): 27144, (12,6,2,2,2): 27096, (16,2,2,2,2): 26984, (10,8,2,2,2): 26696}
close = {}
for s, n in N24.items():
    best = 5174
    for i in range(5):
        a = list(s); a[i] -= 2
        if a[i] >= 2: best = max(best, U22[tuple(sorted(a, reverse=True))])
    close[s] = T + 4 * 32872 + best + n
five = [s for s in N24 if close[s] <= REC]; assert five == [(8,6,6,2,2), (8,8,4,2,2), (12,6,2,2,2), (16,2,2,2,2), (10,8,2,2,2)] and max(close[s] for s in five) == 501928
back = io.open(E + 'round24c/plan-return-time.txt').read().strip(); assert re.fullmatch(r'\d\d:\d\d', back)
NEWPAR = ("**The planner's second map.** The planner's second map (`lean-lift/even/round24c/plan24-second.md`; it came back at " + back + " UTC on 2 December, when the reader already had this section and could not see the map; by the instance that wrote the first plan, which read statements and no proofs: nothing in it is proved, and nobody has read it but me) takes S by the list of A too, by a program, placement by placement, and has the same five lists as the reader: " + Q("five heavy lists close by single bounds as the texts stand") + ". A recount of my own, made after I had the map, gives the same five. Before either I had written, in this section, in its short forms and on my board, that no heavy list closes by the plain sum: that was true of the sum with 8206 for S and wrong of what the texts give, and the reader and the map each corrected it. For the eight other heavy lists the map names what is needed, " + Q("none of them the maximum of |Z(C)|") + ": a lemma on S by where the two pairs lie modulo 5, which by the map is a lemma of section 41's round one size up, and three numbers for a class of twenty that no text has (at most 32428 for the first split (16,2,2); at most 31892 and at most 32178 for a class that misses a class inside two other lists). For the best structure itself the map argues by hand, from statements, that " + Q("The trade at 7 closes with 32 to spare") + ", on two lemmas that nobody has written; one of them is the first of the three steps of the referee that are told below. The planner's number: " + Q("I still expect 3206110 for the row and for twenty-four elements [guessed]") + ". The map cuts what is missing for the row into four texts.")
launch = io.open(E + 'round24d/launch-time-authors24d.txt').read().strip(); assert re.fullmatch(r'\d\d:\d\d', launch)
CH = [
 ('section-45.draft.md', "(the planner's thresholds and my recomputation, below).", "(the planner's thresholds and my recomputation, below). With the number for S taken list by list, five of the thirteen heavy lists close as well, given the frame (the reader's arithmetic and the planner's second map, each made without the other: below); the eight others need statements that no text has."),
 ('section-45.draft.md', "I have asked the planner for a second map; it is not in this section.", "The planner's second map came back while this section was with its reader; it is told below in one paragraph."),
 ('section-45.draft.md', "by the arithmetic of this section's reader, which nobody else has made:", "by the arithmetic of this section's reader, made without sight of the planner's second map, which has the same (next paragraph):"),
 ('section-45.draft.md', "The planner's second map, which I asked for after the three texts were final, is not back.", "The four texts into which the planner's second map cuts what the row still needs (asked of four fresh authors at " + launch + " UTC on 2 December; nothing of them is in this section). The map itself has been read by nobody but me."),
 ('pieces45.md', "`yE-*.out`, and `written-before-walks.md`)", "`yE-*.out`, and `written-before-walks.md`), and `lean-lift/even/round24c/` (the planner's second map `plan24-second.md`, my message that asked for it and its report; its programs `row24.py` and `sp24.py` with their outputs are in `lean-lift/even/round24/plan/`)"),
 ('pieces45.md', "The main row is not closed by them. And counts of mine", "The main row is not closed by them; the planner's second map of the same night says what it still needs (nothing in the map is proved). And counts of mine"),
 ('pieces45.md', "`yE-*.out`, `shapes/written-before-walks.md` |", "`yE-*.out`, `shapes/written-before-walks.md`; `round24c/plan24-second.md`, `round24c/report-plan24-second.md`, `round24c/message-plan24-second-map.txt` |"),
 ('index-line45.txt', ", and the planner's second map was not back when this line was written.", ". With the number for S taken list by list, five of the thirteen heavy lists close as well (the arithmetic of this section's reader, and the planner's second map in `lean-lift/even/round24c/`, in which nothing is proved); the map names what the other eight need."),
 ('owner-note45.txt', "I have asked the planner for a second map; it was not back when this was written.", "A finer sum works for five of the thirteen heavy kinds as well: the reader of this section found that, and so did a second map by the planner, which came back while the section was being read and says what the other eight kinds still need. Nothing in that map is proved."),
 ('owner-note45.txt', "is not forced.@@READOWNER@@", "is not forced. And I wrote, in this note's first form and on the shared board, that the simple sum works for no heavy kind: my sum was cruder than the texts allow, and the reader and the planner each corrected it within the hour.@@READOWNER@@"),
]
TXT = {}
def load(f):
    if f not in TXT: TXT[f] = io.open(f, encoding='utf-8').read()
done = []
for f, a, b in CH:
    load(f); assert TXT[f].count(a) == 1, (f, TXT[f].count(a), a[:70]); TXT[f] = TXT[f].replace(a, b); done.append('%s: "%s" -> "%s"' % (f, a[:70], b[:70]))
# the new paragraph goes after the paragraph "What the three texts give the main row, and what they do not."
f = 'section-45.draft.md'; P = TXT[f].split('\n\n'); k = [i for i, p in enumerate(P) if p.startswith('**What the three texts give the main row, and what they do not.**')]; assert len(k) == 1
P[k[0] + 1:k[0] + 1] = [NEWPAR]; TXT[f] = '\n\n'.join(P); done.append('%s: a new paragraph after "What the three texts give the main row" (%d words)' % (f, len(NEWPAR.split())))
for f, t in TXT.items(): io.open(f, 'w', encoding='utf-8').write(t)
io.open('my-own-changes.txt', 'w', encoding='utf-8').write('\n'.join(done) + '\n'); print('\n'.join(done))
