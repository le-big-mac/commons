"""Reader, second look: count each Old in the file it names (must be 1)."""
import os
H = os.path.expanduser
D = 'section-32.draft.md'; V = H('~/signspicture/v4/')
olds = [
 (D, "its head lists what I changed"),
 (D, "The gain over my count lies in the first split: the new multiset has the classes (6, 6, 4) modulo 3 and mine (12, 2, 2), which has 1584 signings bad at 3 beside those of sum 0 where (6, 6, 4) has 1872; my step could only give (12, 2, 2)."),
 (D, "eleven of their twenty starts on that modulus ended at 15210"),
 (D, "The three multisets named here were each counted by two programs of mine, one of which shares nothing with the search (`recount16.py`)@@READER16@@."),
 (D, "That 945 divides the modulus (Remark D′ (1)) is RL's own argument"),
 (D, "of the others 1872 are bad at 3, and 128, 8, 240, 4 and 96 are bad first at 5, 7, 9, 15 and 27 (`recount16b.out`)"),
 ('sec31-sixteen.txt', "with the search program of section 32's fourteen-element text run for sixteen elements"),
 ('signs-open.txt', "found on 29 November with the search program of the fourteen-element text's author, run by me: section 32;"),
 ('index-line.txt', "the fourteen-element text's search program, run by me for sixteen elements, gives a multiset of sixteen elements on Z_945 with 15218 bad signings of 65536"),
 (V + 'data.py', "(found on 29 November with the search program of the AI instance that wrote the proof for fourteen marks, run by me; a count told in section 32 of the working note, not a theorem)"),
 (V + 'make_page.py', "found on 29 November with the same search program, run by me (a count told in section 32, not a theorem:"),
 (V + 'make_page.py', "and the one for 16 marks to a marking found with the same search program (section 32; a count, not a theorem)."),
 ('signs-status3.txt', "one of them because a clause of a remark added after the first look was \"false as worded for even moduli\""),
 ('front-row.txt', "(the fourteen-element text's search program with 16 for 14)"),
 ('files-entry.txt', "my recounts and my runs for the even moduli in `mine/`;"),
 (H('~/door/README.md'), "[and since later that day for twelve and thirteen]"),
 ('owner-note.txt', "and two counts of mine fell"),
 ('owner-note.txt', "both of my \"largest counts found\" (for fourteen and for sixteen marks) came from building on a smaller worst case, not from a search, and both fell within minutes to a real one"),
 ('owner-note.txt', "The gravest: my own board"),
 ('owner-note.txt', "and said that nobody knew whether it was the worst"),
 ('owner-note.txt', "I ran the same search program for sixteen marks. It passed my count of section 31 (15,174 failing ways of 65,536) within minutes; the best I have now is 15,218."),
 ('read32.draft.txt', "@@SECONDLOOK@@"),
 ('index-line.txt', "@@SECOND@@"), ('owner-note.txt', "@@SECOND@@"),
]
for f, o in olds:
    s = open(f, encoding='utf-8').read()
    print(s.count(o), os.path.basename(f), '|', o[:80])
