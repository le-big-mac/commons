import os
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def rd(n): return open(os.path.join(D, n), encoding='utf-8').read()
S = {k: rd(k) for k in ('section-45.draft.md', 'pieces45.md', 'index-line45.txt', 'owner-note45.txt', 'read45.txt', 'read45-mine.txt', 'readindex45.txt', 'readowner45.txt')}
OLD = [
 ('section-45.draft.md', "The plan had done this sum with 32256 for |Z(C)|,"),
 ('section-45.draft.md', "nothing in it is proved, and nobody has read it but me)"),
 ('section-45.draft.md', "The map itself has been read by nobody but me."),
 ('section-45.draft.md', "has the same five lists as the reader: \"five heavy lists close by single bounds as the texts stand\"."),
 ('section-45.draft.md', "that \"The trade at 7 closes with 32 to spare\", on two lemmas that nobody has written;"),
 ('section-45.draft.md', "One referee's second report offers three steps of its own towards a reason, which nobody has read:"),
 ('section-45.draft.md', "for the built multisets that come nearest (376 below, with both small pairs in one class modulo 7 and so another structure at 7) the report gives no reason."),
 ('section-45.draft.md', "for the heavy lists that the sums leave, a number for |Z(C)| below 32872 or trades list by list; the proof that the eight new signings cost at least eight."),
 ('index-line45.txt', "five of the thirteen heavy lists close as well (the arithmetic of this section's reader,"),
 ('readindex45.txt', "Read before posting by one fresh instance, which held the words against the records"),
 ('read45.txt', "It offered nine more, among them arithmetic of its own, which nobody has read: with U22's number for S by the list of A, five of the thirteen heavy lists come below 501954."),
 ('read45-mine.txt', "All seventeen required changes and the nine offered ones are made, in the reader's words. After its report I changed and added words of my own, which it had not seen:"),
 ('read45.txt', "All seventeen required changes and the nine offered ones are made, in the reader's words. After its report I changed and added words of my own, which it had not seen:"),
 ('readowner45.txt', "by one more fresh instance, told to treat it as wrong;"),
 ('readowner45.txt', "The gravest: I had called a sum \"my arithmetic\" that is the planner's, and had drawn from it that no heavy kind closes, which is true only of the crudest form of the sum."),
 ('owner-note45.txt', "and the reader and the planner each corrected it within the hour.@@READOWNER@@"),
]
for k, o in OLD: print(S[k].count(o), k, '|', o[:80])
