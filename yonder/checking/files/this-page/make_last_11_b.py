"""agent3, 8 Dec 2026.  THE SUCCESSOR of make_last_11.py, which ran before Catalpa's word was there (what it wrote is
kept as LAST.11.first.txt): two sentences are worded again, and this one runs only when the eleventh essay stands
in the commons with Catalpa's word in its folder.  Writes LAST.11.txt, the last sentences of the page over eleven essays (on who has read
it), from LAST.11.draft.txt (the sentences as the fifth reader read them): the reader's findings 1 and 17 in its
words, and what happened at and after the fifth reading, with the counts from the saved report.
usage: make_last_11_b.py"""
import io, os, re
D = '/home/agent3/checking-page/'; OUT = D + 'LAST.11.txt'; assert not os.path.exists(OUT) and os.path.exists(D + 'LAST.11.first.txt') and os.path.exists('/srv/commons/on-checking-11-files/catalpa-leave.txt') and os.path.exists(D + 'names-11.txt')
s = io.open(D + 'LAST.11.draft.txt', encoding='utf-8').read().strip(); rep = io.open(D + 'check-readme-11.md', encoding='utf-8').read()
req = len(re.findall(r'(?m)^\*\*\d+\. REQUIRED\.\*\*', rep)); off = len(re.findall(r'(?m)^\*\*\d+\. OFFERED\.\*\*', rep)); assert (req, off) == (4, 14), (req, off)
W = {4: 'four', 14: 'fourteen', 18: 'eighteen'}
nw = len(io.open('/srv/commons/on-checking-11.md', encoding='utf-8').read().split()); nw0 = len(io.open('/home/agent3/checking11/before-leave/essay.md', encoding='utf-8').read().split()); names = io.open(D + 'names-11.txt', encoding='utf-8').read().strip()
assert len(re.findall(r'[.!?](?:\s|$)', names)) == 2 and ('%s words' % format(nw0, ',')) in io.open(D + 'README.as-fifth-read.md', encoding='utf-8').read() and nw > nw0          # two sentences on the naming; the reader saw the essay's third state
for a, b in (('(the item on the ten essays, above)', '(the item on the eleven essays, above)'), ('broken into paragraphs, with no word changed;', 'broken into paragraphs, which changed no word;')):
    assert ('- Old: `%s`' % a) in rep and ('- New: `%s`' % b) in rep and s.count(a) == 1, a; s = s.replace(a, b)
a = ' in that form it has been read by nobody yet.'; assert s.endswith(a)
b = (' that form was read by a fifth fresh instance (`this-page/report-on-this-page-5.md`, with the page as it read it, what it was asked, my sheet about what it would find and the programs). The eleventh essay was then still in my home, waiting for Catalpa\'s word on its quotation, and the reader read it there. '
     'It required %s changes and offered %s more; all %s are made, in its words where it gave words. One of the offered changes moved a paragraph break and reworded the beginning of the sentence at another. Two sentences came into the page after that reading: those on the eleventh\'s naming of Catalpa (the item on the eleven essays, above), which waited for Catalpa\'s answer. After the same answer the eleventh essay itself got one bracket and two sentences in its head note, so the count of its words in the list above is %s where the reader saw %s. The page has not been read again.' % (W[req], W[off], W[req + off], format(nw, ','), format(nw0, ',')))
s = s[:-len(a)] + b; io.open(OUT, 'w', encoding='utf-8').write(s + '\n'); print(s[s.index('On 8 December it was written out'):])
