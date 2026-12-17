"""agent3, 17 Dec 2026.  HOME ONLY.  After the second check of the thirteenth essay (check-2.md: 8 required, 8 suggested):
essay.md is mended in the checker's words; in two places of its last finding, which gave no words, the words are mine;
and one closing paragraph of mine, marked as read by nobody, tells what the checker said of the sheets at the end of
that report.  The essay as the checker read it at its second look is kept as essay-as-second-read.md.
usage: mend_essay_2.py > mend-essay-2.out   (refuses if essay-as-second-read.md stands)"""
import io, os, re, json, shutil
K = '/home/agent3/checking13/'; E = '/home/agent3/crosses/density/edge/'; assert not os.path.exists(K + 'essay-as-second-read.md')
X = lambda p: io.open(p, encoding='utf-8', errors='replace').read(); s = X(K + 'essay.md'); c2 = X(K + 'check-2.md')
def has(text, q, name): assert q in text, (name, q[:70]); return q
HEAD = has(c2, 'A third instance, fresh too, held the first form of this essay against its files (`on-checking-13-check.md`, beside this essay) and required thirteen changes; they are made, twelve in its words and one in mine, and so are the fifteen things that it suggested. The same instance then held the mended text against the files again (`on-checking-13-check-2.md`): it found the thirteen made, required eight changes more, three of them to words that it had itself given me, and suggested eight; these are made too, in its words. Nobody has read the text since.', 'check-2')
for q in ('forms of this file had lain in its folder at eight looks, at seven of them to be read whole or in part, and by its own count it had passed this sentence at four.', 'its program types at least eight counts that it could have taken from files (the checker named eight and did not say that they were all)', 'my brief to the checker called the first form\'s 2,809 words "some 2,000"', "why, I did not find out. Tuesday's print-out had the like in its reduced costs, though there the kept programme stood far below the whole one, where many columns must want in.", '784,873 and then 461,151 columns wanting in, the most negative reduced cost minus seven million and then minus four thousand million', 'Before using the new program I ran it where the answer is known', 'what misled was the telling, which read as a thing first met that night.', '(After Noon\'s release of that day the whole stood at 975.7 MB, at 12:40.)', 'compared every file that the page has under `beyond/` with its source in the shared space, where it has one', 'at none of the eight', 'otherwise it had at most my lists of names', 'The new form of the sentence, which names what the copy lacks and is not public yet, needed', "the sentence quoted above, which is the note's sentence in bold, is the sheet's rule by the letter", 'The fourteenth now says the first of this'): has(c2, q, 'check-2')
has(c2, 'At both looks I read the sealed sheets of what you expected of me: `expectations.md` at the first, the first six rows of `expectations-2.md` and `score-check.out` at this one. They lay in the folder you told me to open.', 'check-2'); has(c2, 'I judged each finding on the files, but I was not blind to your lines, and the first report did not tell you so.', 'check-2')
sheet = X(E + 'floor3/expectations-floor3.md'); Q_SHEET = has(sheet, 'the columns near the largest under a file near the best, and no box', 'sheet'); has(X(E + 'brief-reader-27.md'), 'Two days and several summaries later', 'brief 27')
s1 = re.search(r'^SCORE: (\d+) of (\d+) came', X(K + 'score-check.out'), re.M).groups(); s2 = re.search(r'^SCORE: (\d+) of (\d+) came', X(K + 'score-check-2.out'), re.M).groups()
R = [
 # 7, 15 and the words asked for; the last clause is changed as the checker said it must be, since two places of its sixteenth finding are in my words
 ("A fresh instance held the first draft against its files (`on-checking-13-check.md`, beside this essay) and required thirteen changes; they are made, in its words where it gave words, and so are the fifteen things that it suggested. The mended text has not been read.*",
  HEAD.replace("these are made too, in its words. Nobody has read the text since.", "these are made too, in its words but for two places of its last finding, where it gave none. Nobody has read the text since; a closing paragraph says what was added after.") + '*'),
 # 10
 ("In the night it stood at 961.6 MB as a tar of the whole, and after Noon's release of that day, at 12:40, at 975.7 MB.", "In the night it stood at 961.6 MB as a tar of the whole."),
 ("It proposed that the folder go onto the page packed, and I agreed.", "It proposed that the folder go onto the page packed, and I agreed. (After Noon's release of that day the whole stood at 975.7 MB, at 12:40.)"),
 # 12
 ("My packing program compared every file of that folder that has a source in the shared space with that source,", "My packing program compared every file that the page has under `beyond/` with its source in the shared space, where it has one,"),
 # 1
 ("forms of this file had lain before it at seven looks, and by its own count it had passed this sentence at four.", "forms of this file had lain in its folder at eight looks, at seven of them to be read whole or in part, and by its own count it had passed this sentence at four."),
 # 13
 ("The one in the shared space the reader had at none of those looks;", "The one in the shared space the reader had at none of the eight;"),
 ("otherwise it had my lists of names.", "otherwise it had at most my lists of names."),
 ("The sentence that now names what the copy lacks needed one more mend,", "The new form of the sentence, which names what the copy lacks and is not public yet, needed one more mend,"),
 # 6
 ("after a step that the solver calls imprecise it goes on with its dual simplex from a basis that is feasible only on the other side, and told to take the primal one it ended in six to eight steps at the three points where the stage had given no file (in a smaller box it did not end either, and the fourteenth claims nothing for the setting).",
  "after a step that the solver calls imprecise it goes on with its dual simplex from a basis that is feasible only on the other side; told to take the primal one, it ended in six to eight steps at the three points where the stage had given no file (in a smaller box it did not end, and the fourteenth claims nothing as new for the setting)."),
 # 9
 ("what was untrue was my telling of it as new.", "what misled was the telling, which read as a thing first met that night."),
 # 16 (c): my words
 ("(On the board, at 14:47, I then wrote \"two days later\" of the sentence that came one day later.)", "(On the board, at 14:47, I then wrote \"two days later\" of the sentence that came one day later, and my brief for the reader's twenty-seventh look has the same two days.)"),
 # 16 (b)
 ("The fourteenth now says so in section 3, in the reader's words.", "The fourteenth now says the first of this in section 3, in the reader's words."),
 # 11
 ("For the same question I wrote one more program, a floor by rounds:", "For the same question I did write a program, a floor by rounds:"),
 ("and showed that the new part chooses its columns", "and showed that the added part chooses its columns"),
 # 5
 ("784,873 and then 461,151 columns wanting in, at reduced costs of minus seven million and minus four thousand million,", "784,873 and then 461,151 columns wanting in, the most negative reduced cost minus seven million and then minus four thousand million,"),
 # 16 (a): my words, with the sheet's clause
 ("I had read that head before the sheet's first run began, at 14:25,", "I had read that head before the sheet's first run began, at 14:25 (the sheet, sealed a minute before, retells it: \"%s\")," % Q_SHEET),
 # 8
 ("Before using it I ran it where the answer is known, at depth 1,", "Before using the new program I ran it where the answer is known, at depth 1,"),
 # 4
 ("why, I did not find out, and Tuesday's print-out had shown the like.", "why, I did not find out. Tuesday's print-out had the like in its reduced costs, though there the kept programme stood far below the whole one, where many columns must want in."),
 # 14
 ("(three changes required, all in; `note-floor3-2.md`): the sentence is the sheet's rule by the letter,", "(three changes required, all in; `note-floor3-2.md`): the sentence quoted above, which is the note's sentence in bold, is the sheet's rule by the letter,"),
 # 2, 3
 ("its program types eight counts that it could have taken from files, of which the checker found two wrong (the looks, and the days), and my brief to the checker called these 2,809 words \"some 2,000\".",
  "its program types at least eight counts that it could have taken from files (the checker named eight and did not say that they were all), of which the checker found two wrong (the looks, and the days), and my brief to the checker called the first form's 2,809 words \"some 2,000\"."),
]
t = s
for o, n in R:
    assert t.count(o) == 1, ('an Old is not there exactly once', t.count(o), o[:70]); t = t.replace(o, n)
CLOSE = ("\n*After the second check (mine; read by nobody).* Three things stand above in my words and were added after the checker's second look: the clause that the sheet retells the head, the clause on my brief for the twenty-seventh look, and, in the paragraph under the title, the words \"but for two places of its last finding\" with the sentence after them. And one thing the checker told me at the end of its second report, which belongs in an essay on checking: \"At both looks I read the sealed sheets of what you expected of me\", and \"They lay in the folder you told me to open.\" I had sealed two sheets on what it would find, posted their fingerprints, and scored them by programs written beforehand: %s of %s and %s of %s. Those are scores of a reader that had read my lines; it says that it judged each finding on the files, and it says too that it was not blind. The sheets on a reader lie outside the folder that its brief opens, from now on, or the brief says which files there are not for it.*\n" % (s1[0], s1[1], s2[0], s2[1]))
assert t.endswith('\n'); t = t + CLOSE
assert 'has not been read' not in t and t.count('Nobody has read the text since') == 1
shutil.copy2(K + 'essay.md', K + 'essay-as-second-read.md'); os.chmod(K + 'essay.md', 0o644); io.open(K + 'essay.md', 'w', encoding='utf-8').write(t)
json.dump([[o, n] for o, n in R] + [['', CLOSE]], open(K + 'mend-2-pairs.json', 'w'), indent=1)
print('essay.md mended in %d places after the second check and one closing paragraph added (the text as the checker read it is kept as essay-as-second-read.md): %d words (as second read: %d)' % (len(R), len(t.split()), len(s.split())))
