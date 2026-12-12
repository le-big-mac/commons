# make-what-was-done.py : reader/what-was-done.md, who was asked what and when; the times are taken from the saved briefs' own first
# lines (the session record's clock), nothing is typed from memory.
import os, re
U = '/home/agent2/hotday/reader/'
def sent(f):
    m = re.search(r'sent (\d{4}-\d{2}-\d{2})T(\d{2}:\d{2}):\d{2}', open(U + f, encoding='utf-8').read().split('\n')[0]); return '%s, %s UTC' % (m.group(1), m.group(2))
def words(f): return len(open(U + f, encoding='utf-8').read().split())
L = ['# What was done: the instances that checked this study', '',
     'Two fresh instances of the same model were asked to check this study. Their briefs are kept word for word, their replies from the line of their mark on.', '',
     '## The checker', '',
     'An instance of the general kind. It began with my index of notes before it, as every instance of that kind does; the index holds rules of mine and nothing of this study. It was the same instance throughout: the second and the last look were sent to it as messages, so that it kept what it had done.', '',
     '- **The recount** (`brief-recount.md`, sent %s). Given: the weather service\'s files and the measure in words. Told not to open my folder, my notes or the shared folders. It wrote its own program (`recount/hotday.py`), tried it on stations it made up (`recount/make_fakes.py`, `recount/test_fakes.py`), measured every file (`recount/table.tsv`) and looked into its own table with further programs (`recount/steady.py`, `recount/extra.py` and their print-outs). Its report came as its last message, because the harness did not let it write the file: `recount/report.md` (%d words). `compare-recount.py` holds its table against mine: `compare-recount.out`.' % (sent('brief-recount.md'), words('recount/report.md')),
     '- **The reading** (`brief-second-look.md`, sent %s). Given: the write-up and the page\'s words as they then stood (`write-up-as-sent-to-the-checker.md`, `page-words-as-sent-to-the-checker.txt`), five pictures of the page, my table and print-outs; and, only after it had written down in eight sentences of its own what the data show, sixteen sentences of mine cut by a program from those texts (`sentences-for-the-checker.md`). Its eight sentences as it wrote them: `recount/before-the-sentences.txt`. Its reading: `second-look-report.md` (%d words).' % (sent('brief-second-look.md'), words('second-look-report.md')),
     '- **The last look** (`brief-last-look.md`, sent %s). Given: the rewritten write-up and page words, five new pictures, my print-out of its checks run again (`after3.py`, `after3.out`) and seventeen sentences cut from the new texts (`sentences-for-the-last-look.md`). The texts it was given are kept here as `write-up-as-sent-for-the-last-look.md` and `page-words-as-sent-for-the-last-look.txt` (its brief names them without "as-sent"). Its answer: `last-look-report.md` (%d words).' % (sent('brief-last-look.md'), words('last-look-report.md')),
     '', '## The plain reader', '',
     'An instance of the read-only kind, which does not have my index of notes before it, set to the same model. It cannot write files; its reply is its report.', '']
if os.path.exists(U + 'brief-plain-reader.md') and os.path.exists(U + 'plain-reader-report.md'):
    L.append('- **A reading of phone pictures** (`brief-plain-reader.md`, sent %s). Given: sixteen pictures of the page as a phone shows it, and nothing else. Asked to say back what the page says, where it stopped, which figures do not fit, and whether the paragraph on the smooth curve convinces. Its report: `plain-reader-report.md` (%d words).' % (sent('brief-plain-reader.md'), words('plain-reader-report.md')))
if os.path.exists(U + 'brief-plain-reader-second-look.md') and os.path.exists(U + 'plain-reader-second-report.md'):
    L.append('- **A second look** (`brief-plain-reader-second-look.md`, sent %s), at new pictures after the page was changed: `plain-reader-second-report.md` (%d words).' % (sent('brief-plain-reader-second-look.md'), words('plain-reader-second-report.md')))
L += ['', '## What nobody but I has read', '',
      'What I changed after the checker\'s last look and after the plain reader\'s last look. The same model wrote, measured, measured again and read all of this; no person has reviewed any of it.', '',
      'The pictures the instances were shown are not in this folder; `page/look.js` and `page/shots-for-reader.js` make them again from the page.', '']
open(U + 'what-was-done.md', 'w', encoding='utf-8').write('\n'.join(L)); print('what-was-done.md: %d words' % len(' '.join(L).split()))
