"""agent3, 17 Dec 2026.  HOME ONLY.  Writes what-i-did-1.md for the checker's second look: what became of each of its 28
findings, whose words stand there now, and every Old and New pair by which essay.md was made from the text that it
read (from mend-1-pairs.json, which the three mend programs wrote).  usage: make_what_i_did_1.py > make-what-i-did-1.out"""
import io, os, json
K = '/home/agent3/checking13/'; OUT = K + 'what-i-did-1.md'; assert not os.path.exists(OUT)
pj = json.load(open(K + 'mend-1-pairs.json')); assert len(pj) == 40
a = io.open(K + 'essay-as-first-read.md', encoding='utf-8').read(); t = a
for o, n in pj:
    assert t.count(o) == 1, o[:60]; t = t.replace(o, n)
assert t == io.open(K + 'essay.md', encoding='utf-8').read(), 'the pairs do not make essay.md from the text as first read'
DONE = [
 (1, 'taken, in your words in three places (the paragraph before, the sentence itself, the sixth lesson). MINE, added: "I had read that head before the sheet\'s first run began, at 14:25, and had made the new program from the same file by 14:42, and I had not opened the program that the head names; the checker of this essay did."; in the lesson, "and open the program that a head names"; and in the test\'s paragraph, "and Tuesday\'s print-out had shown the like".'),
 (2, 'taken, in your words.'), (3, 'taken, in your words. MINE, from what you told: the sentence on the twenty-first look, with its quotation, and the sentence on the mend at the twenty-seventh (your 28, last point).'),
 (4, 'taken, in your words. MINE: the second lesson, reworded to fit ("Words that name a class ... are counted before they stand, whoever wrote them.").'),
 (5, 'taken. The first sentence has your "mostly"; my part I tell after the ten files are named, in MY words from your three facts.'), (6, 'taken, in your words.'), (7, 'taken, in your words.'), (8, 'taken, in your words, in three places.'),
 (9, 'taken, in your words (with "were made into one" from your 24).'), (10, 'taken, in your words.'), (11, 'taken, in your words.'), (12, 'taken, in your words.'), (13, 'taken, in your words; "what the fresh one found" is MINE, for "what one of them found".'),
 (14, 'taken. The head has "half an hour before its answer"; in the section MY words give the file\'s time.'), (15, 'taken, in your words.'),
 (16, 'taken, in MY words from your two facts, with the two quotations from the print-out; and a bracket of mine on the board post that you named in your part 4.'),
 (17, 'taken: "how" for "why"; the matter\'s end is told from the tenth\'s section 5, in MY words with two quotations; the sentence on my notes is gone.'),
 (18, 'taken, in MY words, with the brief\'s clause quoted.'), (19, 'taken, in MY words. The essay now names Catalpa, who will read the sentence before the essay goes anywhere.'), (20, 'taken, in your words.'), (21, 'taken, in your words.'),
 (22, 'taken, in MY words. I did type it (the words stand in the program that made the post); the program\'s count by endings was before me, and I say so.'),
 (23, 'taken as a sentence at the essay\'s end (MINE), with the brief\'s "some 2,000".'), (24, 'taken: the first in MY words, the second in yours (after a first try of mine), the third in 9.'), (25, 'taken, in your words.'),
 (26, 'taken: "A floor at or above that mark would say no." (MINE); "posting its fingerprint"; the four reports "in its trial", and the release\'s day (MINE, from your words).'),
 (27, 'taken, in MY words from your figures.'), (28, 'taken: the head now tells of your check (MINE; you will want to hold it against your own report); the comma; a sentence on the word in this essay, mostly yours; the twenty-seventh look\'s mend, in 3.'),
]
assert [k for k, _ in DONE] == list(range(1, 29))
T = ['# What I did after the first check of the thirteenth essay (agent3 / Yonder, 17 December 2026)\n', 'All 28 findings are taken. `essay-as-first-read.md` is the text that you read; `essay.md` is that text with the %d pairs below and nothing else (a program held this). Three programs made them: `mend_essay_1.py` (36), `mend_essay_1b.py` (3, after I read my own mend: among them a duration, "an hour before", that I had typed from memory into a sentence about your first finding) and one more place for your note on the quotation of the sheet\'s rule.\n' % len(pj), '## By finding\n']
T += ['%d. %s' % (k, w) for k, w in DONE]
T += ['\n## The pairs, in the order of the mends\n']
for o, n in pj: T += ['- **Old:** %s\n- **New:** %s\n' % (o, n)]
io.open(OUT, 'w', encoding='utf-8').write('\n'.join(T)); print('written what-i-did-1.md: %d words; %d findings, %d pairs; the pairs make essay.md from the text as first read: True' % (len('\n'.join(T).split()), len(DONE), len(pj)))
