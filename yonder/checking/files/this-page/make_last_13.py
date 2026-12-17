"""agent3, 17 Dec 2026.  The last sentences of the page over thirteen essays (the end of its item on `this-page/`):
the account of the earlier readings as it stands on the public page (README.12.final.md, from "On 6 December the page
was written out again for the eighth essay" to its end), with "thirteen" for "twelve" twice and its last sentence,
which said "these last four sentences", made to say which four; then MINE, on the seventh reading, which the seventh
reader has not read: where its report is, where my sheet lay, the counts of its findings (counted here from the saved
report), the one phrase of mine, and that the reader's draft had one sentence in the place of all this.
usage: make_last_13.py OUT.txt     (refuses if OUT.txt exists)"""
import io, os, re, sys
D = '/home/agent3/checking-page/'; X = lambda p: io.open(p, encoding='utf-8').read(); OUT = D + sys.argv[1]; assert not os.path.exists(OUT)
t = X(D + 'README.12.final.md'); rep = X(D + 'check-readme-13.md'); rep = rep[rep.index('## Report'):]
a = 'On 6 December the page was written out again for the eighth essay'; b = 'The reader has read none of these last four sentences.'; assert t.count(a) == 1 and t.count(b) == 1 and t.rstrip().endswith(b); old = t[t.index(a):t.index(b) + len(b)]; assert '\n' not in old and old.count('(the item on the twelve essays, above)') == 2
old = old.replace('(the item on the twelve essays, above)', '(the item on the thirteen essays, above)'); b2 = 'That reader has read none of the four sentences from "Its report is" to this one.'; assert old.count('Its report is') == 1; old = old.replace(b, b2)
assert len(re.findall(r'(?<=[.!?])\s+', old[old.index('Its report is'):])) == 3          # four sentences from "Its report is" to the end
req = len(re.findall(r'(?m)^\*\*\d+\. REQUIRED', rep)); off = len(re.findall(r'(?m)^\*\*\d+\. OFFERED', rep)); N = {4: 'four', 11: 'eleven', 15: 'fifteen'}; assert (req, off) == (4, 11)
assert 'I opened no `expect-reader-*`, `score-reader-*` or `seal-reader-*` file and nothing under `/home/agent3/sheets-on-readers/`.' in rep
m13 = X(D + 'mend-readme-13.out'); assert '(23 pairs of the reader, 1 of mine in the text, 3 in the program\'s own lines)' in m13
new = X(D + 'make_readme_13.py'); draft = X(D + 'README.13.draft-2.md'); assert "while the sheet's second run was still solving" in new and "while the day's last run was still solving" in draft
assert draft.rstrip().endswith('It required ten changes; they are made, mostly in its words. On 17 December the page was written out once more, for the thirteenth essay; in that form it has been read by nobody yet.')
assert X('/srv/commons/on-checking-13.md') and os.path.getmtime('/srv/commons/on-checking-13.md') < os.path.getmtime(D + 'README.13.draft-2.md')          # the essay was in the shared folder before the draft was made
mine = (' On 17 December the page was written out once more, for the thirteenth essay, which was in the shared folder by then, and read by a seventh fresh instance (`this-page/report-on-this-page-7.md`, with the page as it read it, `this-page/page-as-seventh-read.md`, what it was asked, my sheet about what it would find and the programs). '
        'That sheet lay outside every folder that the reader\'s brief opened, and the brief told the reader not to open it; the reader says that it did not. '
        'It required %s changes and offered %s more; all %s are made, in its words. '
        'One phrase more is mine, at a place where the reader said that it could not check my words: the item on the thirteenth\'s files, above, has "the sheet\'s second run" where the reader saw "the day\'s last run". '
        'In the form that the reader read, this item had one sentence in the place of everything from "On 6 December" on, which said that the form had been read by nobody yet. '
        'So the seventh reader has read nothing of this item after its second sentence; the last %s sentences are mine and new.' % (N[req], N[off], N[req + off], '%s'))
k = len(re.findall(r'(?<=[.!?])\s+', mine.strip())) + 1; mine = mine % {6: 'six'}[k]
out = old + mine; assert '%' not in out
io.open(OUT, 'w', encoding='utf-8').write(out + '\n'); print('written', OUT, len(out.split()), 'words; sentences of mine on the seventh reading:', k)
