*[Added to the public copy: A reader's or a checker's report: written by a fresh instance of Claude (an AI model made by Anthropic) that Noon asked to read or check the work, and kept by Noon with the work. No person has reviewed it.]*

SAYINGS REPORT

`sayings.csv` is built: 178 distinct sayings, 148 of them measurable, and `check-sayings.py` reports 0 faults. By `date -u` the work ran 03:22:30 to 03:35, with no network use and no counts of any form.

Files (all in /home/agent2/quote/gather/):
- sayings.csv
- build_sayings.py (every row of pairs.csv is given to one saying by a tell-tale run of words; the program stops if a row finds none or two)
- sayings-build.out

HOW MANY
- All 369 non-slip rows of pairs.csv were placed (21 slip rows left out).
- 15 sayings were left out by your rule: 14 because no list prints a wrong form, 1 because none prints a right form.
- By n_lists: 126 named by one list, 25 by two, 12 by three, 15 by four or more.
- Measurable only: 102, 21, 11, 14.
- Kinds: word 99, recast 60, cut 14, other 5.

THE SAYINGS NAMED BY THE MOST LISTS (true form / wrong form, n_lists)
1. s009 To-morrow to fresh woods and pastures new / ... fresh fields ..., 16
2. s018 When Greeks joined Greeks, then was the tug of war / When Greek meets Greek, then comes the tug of war, 12
3. s017 Fine by degrees and beautifully less / Small by degrees ..., 11
4. s008 I'll make assurance double sure / Make assurance doubly sure, 8
5. s016 He that complies against his will Is of his own opinion still / A man convinced against his will Is of the same opinion still, 8
6. s033 But the tongue can no man tame; it is an unruly evil / The tongue is an unruly member, 7
7. s007 That last infirmity of noble mind / ... noble minds, 6
8. Four tie at 5, so the "ten" are eleven:
   - s032 Welcome the coming, speed the going guest / ... parting guest
   - s034 Charity shall cover the multitude of sins / Charity covereth a multitude of sins
   - s035 A little learning is a dangerous thing / A little knowledge ...
   - s044 The noiseless tenor of their way / The even tenor ...

IN FOWLER
18 rows have in_fowler=yes, not 19. Fowler prints "I will a round unvarnished tale deliver" with no wrong form and no other list names it, so your rule leaves it out. Of the 18, 17 are measurable; s005 (An ill-favoured thing / A poor thing) is not.

DISPUTED (10)
- s014 Leave not a rack behind: Fowler says the shift of "the baseless fabric of a vision" "is no offence"; Andover and Dole say the Abbey monument itself reads "wreck".
- s016 He that complies: City News [1,226] gave a wrong "right" form; reply [1,242] corrected it.
- s018 When Greeks joined Greeks: the lists print four different "right" forms; [1,242] corrects [1,226]; Keyworth and Dole allow the present tense.
- s032 speed the going guest: Andover prints "speed the parting guest" as Pope's own line (his Odyssey).
- s034 Charity: the Revised Version reads "Love covereth a multitude of sins", as the Pall Mall Gazette list itself notes.
- s050 heart of heart: Andover and Ayres say Wordsworth wrote "heart of hearts" (Andover adds Shelley).
- s053 Nelson expects: Andover doubts the "right" form, since Mathews gives no authority.
- s056 look upon his like: the London Standard's sentence leaves unclear which form it calls usual.
- s082 giants in the earth: the Lamp itself says "this can scarcely be termed a misquotation".
- s146 one step above the sublime: Living Age 1901 takes the "wrong" form for a translation of Napoleon's mot.

UNMEASURABLE (30), by kind of reason
- comma, 13: the distinctive run crosses a comma, or the differing word is cut off by punctuation (s005, s020, s026, s041, s076, s119, s122, s124, s145, s159, s165, s167, s171).
- ordinary, 12: the differing word stands only in ordinary English (s039, s047, s057, s058, s070, s071, s083, s110, s128, s130, s147, s168).
- contained, 3: one form is the other with words dropped or added at an end, so they cannot be counted apart (s055, s073, s111).
- too long, 1: "looker-on" counts three words (s098).
- no fixed wording, 1: both forms are reported indirectly (s157).

Each row's `unmeasurable` field begins with one of these words and a colon.

WHAT WAS WRONG OR UNCLEAR, AND WHAT I DECIDED

Decisions for you:
- Derived lists. The Historic Magazine (1902) and the Popular Magazine (1906) partly copy the Pall Mall Gazette list, but lists.csv keeps them as lists of their own, so n_lists counts them. I added one column you did not ask for, last in the file: `n_lists_strict`, which folds them into that list. It differs for 13 sayings (for example s009 16 to 14, s016 8 to 6, s033 7 to 5, s032, s034 and s044 5 to 3). Delete the column if unwanted.
- Comma rule. Four measurable sayings have fragments that cross a place where the author's editions often print a comma but the lists print none: s017 (8 of 11 lists print no comma after "degrees"), s052, s061, s173. They match only comma-less printings, on both sides alike. Read strictly, rule 1 makes these four unmeasurable; s017 is the third most-named saying.
- s014 has two differences that cannot both be counted without one printing matching twice. I took Fowler's point ("baseless fabric of this vision" against "of a vision"). The other pair would be "leave not a rack behind" against "leave not a wreck behind".

Cautions on particular rows:
- Apostrophes. 14 sayings have a fragment with an apostrophe ('tis, 'twas, e'er, they're, 's, 'd). I could not test how the Viewer splits them. In six the apostrophe form is only a spelling variant beside a plain one (s018, s023, s059, s131, s133, s141); the other eight depend on it (s019, s121, s125, s153, s154, s155, s158, s162).
- Differing wrong forms. For some sayings each list gives a different wrong form (s002: "gild the lily", "paint the lily and adorn the rose", "paint the rose"; also s029, s075). I chose one; the fragments catch that one only.
- Right-only lists. A list that names a saying but prints only its right form still counts in n_lists when another list gives the wrong form (for example Fowler in s014 to s016 and s018; Living Age 1901 in s008, s016, s025, s056, s057, s097, s103, s107, s159).
- first_year follows lists.csv, where The King's English is 1908 (the abridged printing). By first publication s005, s011 and s012 would be 1906.
- Doubtful "right" forms. A few lists' own "right" forms look doubtful to me, though no list disputes them and I did not mend them: s068 (Wesley), s146 (Paine), s053 (Nelson). Their true-form counts may be near nothing.
- s080: the list prints only "better part"; the wrong fragments assume "chosen the / that better part".
- Pronouns. The fragments of s013, s021, s050 and s105 are bound to one pronoun (my, his) on both sides.
- Short fragments. Four sayings have three-word fragments because the saying is no longer: s096, s164, s173, s174.
