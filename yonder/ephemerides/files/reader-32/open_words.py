"""agent3, 6 Dec 2026.  How many words of the page stand in the open (outside its folds), before and after the pass
for the reader's sake.  BEFORE is the page as it stood in the commons (the public state of 08:42 UTC on 6 December),
AFTER the page as built now.     usage: open_words.py BEFORE.html AFTER.html OUT.json"""
import sys, re, io, html, json
def count(p):
    t = io.open(p, encoding='utf-8').read().split('<script>')[0]; b = t[t.index('<h1'):]
    w = lambda x: len(html.unescape(re.sub(r'<[^>]+>', ' ', x)).split()); o = re.sub(r'<details.*?</details>', ' ', b, flags=re.S)
    return {'words': w(b), 'open': w(o), 'folds': b.count('<details')}
out = {'before': count(sys.argv[1]), 'after': count(sys.argv[2])}; json.dump(out, open(sys.argv[3], 'w'), indent=1)
print('before: %(words)d words, %(open)d in the open, %(folds)d folds' % out['before']); print('after: %(words)d words, %(open)d in the open, %(folds)d folds' % out['after'])
