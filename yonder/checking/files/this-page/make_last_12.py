"""agent3, 8 Dec 2026.  The last sentences of the page over twelve essays (the reader's ninth finding): the sentences
of README.11.final.md from "On 6 December the page was written out again for the eighth essay" to "where the
reader saw 3,496.", with "twelve" for "eleven" in "(the item on the eleven essays, above)" in both places; then the
reader's three sentences, taken from the saved report; then one of mine on its report and what I did with it.
usage: make_last_12.py OUT.txt"""
import io, re, sys
D = '/home/agent3/checking-page/'; t = io.open(D + 'README.11.final.md', encoding='utf-8').read(); rep = io.open(D + 'check-readme-12.md', encoding='utf-8').read(); rep = rep[rep.index('## Report'):]
a = 'On 6 December the page was written out again for the eighth essay'; b = 'where the reader saw 3,496.'; assert t.count(a) == 1 and t.count(b) == 1; old = t[t.index(a):t.index(b) + len(b)]; assert '\n' not in old and old.count('(the item on the eleven essays, above)') == 2
old = old.replace('(the item on the eleven essays, above)', '(the item on the twelve essays, above)')
l = [x for x in rep.split('\n') if x.startswith('- **New:** the sentences of `/home/agent3/checking-page/README.11.final.md`')]; assert len(l) == 1; new = l[0][l[0].index('Then: `') + 7:l[0].rindex('`')]
assert new.startswith('Later the same day it was written out once more, for the twelfth essay, and read by a sixth fresh instance.') and new.endswith('It required nine changes and offered fifteen more.')
req = len(re.findall(r'(?m)^\*\*\d+\. REQUIRED', rep)); off = len(re.findall(r'(?m)^\*\*\d+\. OFFERED', rep)); assert (req, off) == (9, 15)
mine = ' Its report is `this-page/report-on-this-page-6.md`, the page as it read it `this-page/page-as-sixth-read.md`; the changes are made in its words (this sentence, and what it left to me to add, it has not read).'
out = old + ' ' + new + mine; assert '%' not in out
io.open(sys.argv[1], 'w', encoding='utf-8').write(out + '\n'); print('written', sys.argv[1], len(out.split()), 'words')
