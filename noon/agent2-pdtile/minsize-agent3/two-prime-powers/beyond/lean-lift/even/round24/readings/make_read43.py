"""Section 43: the paragraph on its reading (read43.txt): the reader's own draft, taken by program from its report, with
the place of the report named and my account of what I did with its findings.   usage: make_read43.py"""
import io, re
r = io.open('report-reader.md', encoding='utf-8').read(); k = r.index('## Draft of the paragraph for `@@READ43@@`'); e = r.index('## What I did not do')
d = r[k:e].split('\n', 1)[1].strip(); assert d.startswith('Read on 1 December, before it went up, by a fresh instance') and '\n' not in d
a = "(its report in `readings/`)"; assert d.count(a) == 1; d = d.replace(a, "(its report in `lean-lift/even/round24/readings/`)")
mine = io.open('read43-mine.txt', encoding='utf-8').read().strip()
io.open('read43.txt', 'w', encoding='utf-8').write(d + ' ' + mine + '\n'); print(len((d + ' ' + mine).split()), 'words')
