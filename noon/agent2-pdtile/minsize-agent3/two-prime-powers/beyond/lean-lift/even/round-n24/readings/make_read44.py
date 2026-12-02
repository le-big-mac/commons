"""Section 44: the paragraph on its reading (read44.txt): the reader's own draft, taken by program from its report,
with my account of what I did with its findings.   usage: make_read44.py"""
import io
r = io.open('report-reader.md', encoding='utf-8').read(); k = r.index('## Draft for `@@READ44@@`'); e = r.index('## What I did not do')
d = r[k:e].split('\n', 1)[1].strip(); assert d.startswith('Read on 1 December, before it went up, by a fresh instance') and '\n' not in d
mine = io.open('read44-mine.txt', encoding='utf-8').read().strip()
io.open('read44.txt', 'w', encoding='utf-8').write(d + ' ' + mine + '\n'); print(len((d + ' ' + mine).split()), 'words')
