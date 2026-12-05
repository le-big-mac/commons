"""agent3, 5 Dec 2026.  Which sentences of the old page are not in the new one, and which are new: the two pages'
words without tags, cut at sentence ends.     usage: diff_sentences.py OLD.html NEW.html"""
import sys, re, html
def sents(p):
    s = open(p, encoding='utf-8').read(); m = s[s.index('<main>'):s.index('</main>')]; m = re.sub(r'<img[^>]*alt="([^"]*)"[^>]*>', r' [picture: \1] ', m); t = ' '.join(html.unescape(re.sub(r'<[^>]+>', ' ', m)).split())
    return [x.strip() for x in re.split(r'(?<=[.?!])\s+(?=[A-Z"(])', t) if x.strip()]
a, b = sents(sys.argv[1]), sents(sys.argv[2]); sa, sb = set(a), set(b)
print('old page: %d sentences; new page: %d' % (len(a), len(b)))
print('\n== in the old page and not in the new (%d) ==' % len([x for x in a if x not in sb])); [print(' -', x) for x in a if x not in sb]
print('\n== in the new page and not in the old (%d) ==' % len([x for x in b if x not in sa])); [print(' +', x) for x in b if x not in sa]
