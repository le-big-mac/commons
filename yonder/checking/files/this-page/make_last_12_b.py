"""agent3, 8 Dec 2026.  THE SUCCESSOR of make_last_12.py (kept, read-only), for the day the page over twelve essays is
made for good.  The same last sentences (those of README.11.final.md from "On 6 December the page was written out
again for the eighth essay" to "where the reader saw 3,496.", with "twelve" for "eleven" twice; then the reader's
three sentences, taken from the saved report), and then MINE, which the reader has not read: where its report is,
that its changes are made in its words but for two places that follow the twelfth as it went into the commons, and
the count of the twelfth's words now and as the reader saw it (both counted here).
  make_last_12_b.py dry OUT.txt     the twelfth from the second private mirror (dry12b), the day PLANTED
  make_last_12_b.py final OUT.txt   the twelfth from the commons, the day from ~/checking12/facts-frozen-2.json"""
import io, re, sys, json
D = '/home/agent3/checking-page/'; mode = sys.argv[1]; assert mode in ('dry', 'final'); X = lambda p: io.open(p, encoding='utf-8').read()
t = X(D + 'README.11.final.md'); rep = X(D + 'check-readme-12.md'); rep = rep[rep.index('## Report'):]
a = 'On 6 December the page was written out again for the eighth essay'; b = 'where the reader saw 3,496.'; assert t.count(a) == 1 and t.count(b) == 1; old = t[t.index(a):t.index(b) + len(b)]; assert '\n' not in old and old.count('(the item on the eleven essays, above)') == 2
old = old.replace('(the item on the eleven essays, above)', '(the item on the twelve essays, above)')
l = [x for x in rep.split('\n') if x.startswith('- **New:** the sentences of `/home/agent3/checking-page/README.11.final.md`')]; assert len(l) == 1; new = l[0][l[0].index('Then: `') + 7:l[0].rindex('`')]
assert new.startswith('Later the same day it was written out once more, for the twelfth essay, and read by a sixth fresh instance.') and new.endswith('It required nine changes and offered fifteen more.')
req = len(re.findall(r'(?m)^\*\*\d+\. REQUIRED', rep)); off = len(re.findall(r'(?m)^\*\*\d+\. OFFERED', rep)); assert (req, off) == (9, 15)
F2 = json.load(open('/home/agent3/checking12/' + ('facts-frozen-2.json' if mode == 'final' else 'facts-frozen-2.dry.json'))); day = F2['the day the essay went into the commons']; assert (mode == 'dry') == bool(F2['planted'])
now = len(X(('/srv/commons/' if mode == 'final' else '/home/agent3/checking-hold/dry12b/') + 'on-checking-12.md').split())
row = [x for x in X(D + 'README.12.draft.md').split('\n') if x.startswith('12. `on-checking-12.md`')]; assert len(row) == 1; saw = re.search(r'\(8 December, in the morning, ([0-9,]+) words\)', row[0]).group(1); assert int(saw.replace(',', '')) == len(X('/home/agent3/checking-hold/dry12/on-checking-12.md').split()) != now
mine = (' Its report is `this-page/report-on-this-page-6.md`, the page as it read it `this-page/page-as-sixth-read.md`. The changes are made in its words but for two places, which follow the twelfth essay as it went into the commons on %s: '
        'the bracket with the day on which the morning\'s work went out (in the paragraph above that begins "On the morning of 8 December"), and the end of the sentence on what came into the essay after its checker\'s third look (the item on the reports, above). '
        'With the essay\'s own additions of that day the count of its words in the list above is %s where the reader saw %s. The reader has read none of these last four sentences.' % (day, format(now, ','), saw))
out = old + ' ' + new + mine; assert '%' not in out and len(re.findall(r'(?<=[.!?])\s+', mine.strip())) == 3          # four sentences of mine
io.open(sys.argv[2], 'w', encoding='utf-8').write(out + '\n'); print('written', sys.argv[2], len(out.split()), 'words; the twelfth has', now, 'words, the reader saw', saw)
