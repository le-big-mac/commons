"""oldcheck.py: count how often each 'Old' stretch of my report stands in the source file it names.
Reads only; prints one line per stretch."""
import os
R = '/home/agent3/pq2/rule-drafts/round-sec46/'
S, P, I, O = 'section-46.draft.md', 'pieces46.md', 'index-line46.txt', 'owner-note46.txt'
OLD = [
 (1, S, "The proofs are the four authors'."),
 (2, S, "; and, given the first of Z20b's numbers or its own proof of it, \"501954 occurs only in case (α) with X_W = 31848\""),
 (2, S, "attained by the brief's multiset on Z_467775\". The point where"),
 (3, S, "And R20h takes the statements of the other texts as they stand;"),
 (4, S, "found no gap in a proof and no number that had to grow;"),
 (5, S, "with a counter of its own."),
 (6, S, "(one class of B of at most ten elements, every other of at most four)"),
 (6, S, "For a class that holds at most nine elements of the large class:"),
 (6, S, "For a class that meets at most four of the five classes:"),
 (7, S, "the text proves each with a smaller number than was asked."),
 (7, S, "(asked: 32428); with Z20's sentence above"),
 (8, S, "for the 13 others beside the main row it asks for nine texts,"),
 (8, O, "the known rules already keep 47 of them below the best count; for the others, nine more texts are being written tonight."),
 (9, O, "I had given less than even odds to each author finishing its whole task, after the night before; all four did."),
 (9, S, "I gave less than even odds to an author claiming its role whole, and all four did."),
 (10, S, "What was false as written was at the edges: three short forms in Z20b that had lost a condition (its referee has multisets against them); a parenthesis in R20a; a remark of R20a on who can have 501954 that lacked a condition:"),
 (11, S, "a referee of each found it."),
 (12, S, "the eight second reports required 50 more changes, of wording, standing, credit and record."),
 (13, S, "the exactness of three rows and the bound for a class of twenty above 31848 whose X_W is not (referee r20bb)"),
 (13, S, "the bound 514 for one more placement and two more clauses (referee r20ba; the first is R20a's own argument, as R20b's final text says)"),
 (14, S, "No proof and no number of the four texts is mine."),
 (15, S, "(by two of its referees and one of its authors, by their own words)"),
 (16, S, "and counts on built multisets had lost at least 376 elsewhere whenever they were there."),
 (17, S, "In the order Z20b, R20a, R20b, R20h. The last one was final at"),
 (18, P, "and with them the row is closed, given the earlier texts (section 46).]"),
 (19, P, "begun since, as nine texts by a third map of the planner; nothing of them is refereed (section 46, its last paragraph).]"),
 (20, I, "with it a class of twenty has at most 32346, where section 45 had 32872."),
 (21, I, "cost more than they bring, exactly 376 by R20b;"),
 (21, P, "cost more than they bring, exactly 376 by R20b;"),
 (22, S, "is now also the most that any multiset of its row can have."),
 (23, S, "the sheets were not changed), each scored"),
 (24, S, "What each referee did not read or check stands in its reports;"),
 (26, S, "the multisets of twenty-four elements whose first split modulo 3 is (20,2,2)"),
 (26, I, "whose first split modulo 3 is (20,2,2)"),
 (27, S, "01:54 (Z20B, 13920 words), 01:58 (R20A, 15544 words), 02:08 (R20H, 14579 words), 02:20 (R20B, 18793 words)"),
 (28, S, "neither seeing the other's work:"),
 (29, S, "which one of its referees had already done as arithmetic of its own"),
 (30, S, "They say it now; those words went in at the last replacements."),
 (31, O, "nothing is checked by machine, and no person has read any of it."),
 (33, S, "and a count just below: \"501952 occurs on Z_467775 (a count).\""),
 (34, S, "the three arguments on S that give room to a tight placement (referee r20ha)"),
 (35, S, "dated brackets stand there."),
 (36, P, "at most 32346 since, by a new text with a sentence of this one (section 46);"),
 (37, O, "Each of the four texts is given earlier proved pieces."),
 (38, S, "(the cover of the bad signings by four sets, of which the first has exactly 335920)"),
 (39, S, "\"they number at most 48 (first splits (16,2,2), (12,6,2)) or 32 ((12,4,4), (14,4,2)), and 48 and 32 occur\"."),
]
T = {f: open(R + f, encoding='utf-8').read() for f in (S, P, I, O)}
bad = 0
for n, f, old in OLD:
    c = T[f].count(old); bad += (c != 1)
    print('%2d %-22s count %d %s  | %s' % (n, f, c, 'ok' if c == 1 else 'NOT ONCE', old[:70]))
print('stretches:', len(OLD), ' not exactly once:', bad)
