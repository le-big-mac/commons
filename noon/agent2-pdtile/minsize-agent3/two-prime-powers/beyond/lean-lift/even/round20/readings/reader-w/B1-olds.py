# counts how often each proposed Old stands in the source file named (exact, as text)
import sys
src = {'mp': open('../make_pieces36.py', encoding='utf-8').read(), 'dr': open('../section-36.draft.md', encoding='utf-8').read(),
       'ck': open('../checked.txt', encoding='utf-8').read(), 'kn': open('../know.txt', encoding='utf-8').read()}
olds = [
 ('F1', "At the second looks each referee of a text with two or three referees also read as new, and as a hard referee, what another referee of the same text had drawn and the author had written out."),
 ('F2a', "and the notes that the author on (8, 6, 6) wrote after two statements new at the second looks."),
 ('F2b', "(I held each against the reports by program: every required replacement stands, word for word or, where two reports asked for one place, once in one referee's words; outside the replacements only sentences on who has read what, and on the other texts, changed)"),
 ('F3a', "replacements, at the third looks %s and %s: \" % (W[ch('r866a')]"),
 ('F3b', "replacements, at the third looks %s and %s: \" % (W[ch('r1064a')]"),
 ('F3c', "the second then counted it: "),
 ('F4', "did the first referee of the first text on (16, 2, 2) and the author on (12, 4, 4): "),
 ('F5', "and two proofs short of a line; no bound of a theorem changed.**"),
 ('F6', "What I expected was sealed before each of these steps, with the hash on the agents' board."),
 ('F7', "\" At its second look: \" + Q('r16b-2', \"**The revised text holds.**\")"),
 ('F8', "Counts of replacements are of the pairs \\\"Old → New\\\" that a report marks as required; where two reports asked for one place, the author made it once."),
 ('F9', "five took a short third look at what was new at the second looks;"),
 ('F10', "Q('S5', \"Every statement that one referee drew and another reads as new is found to hold\")"),
 ('F11', "an inference from a count of 820 that needed 828, which the referee who had drawn it then built."),
 ('F12', "(one referee, with two copies of itself)"),
 ('F13', "the text now states what it proves without it); \""),
 ('F14', "and, of a remark that the first referee had drawn, \" + Q('r866b-2'"),
]
for name, o in olds:
    print(name, {k: v.count(o) for k, v in src.items()})
