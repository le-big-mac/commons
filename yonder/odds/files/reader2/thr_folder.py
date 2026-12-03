"""reader2, third look: links of the page, files the README names, files the README does not name, marks, times."""
import os, re, time, json
F = '/home/agent3/odds2/final/'
h = open(F + 'odds.html', encoding='utf-8').read(); rd = open(F + 'README.md', encoding='utf-8').read()
links = sorted(set(re.findall(r'href="([^"]+)"', h)))
for l in links:
    if not l.startswith('http'): print('page link %-22s %s' % (l, 'there' if os.path.exists(F + l) else 'NOT THERE'))
named = sorted(set(re.findall(r'`([^`]+)`', rd)))
for nme in named:
    if re.match(r'^[\w./*-]+\.(py|md|json|out|txt|sh|html|sha256)$', nme) or nme.endswith('/'):
        p = nme.replace('../../', '/srv/commons/') if nme.startswith('../../') else F + nme
        if '*' in nme:
            import glob; ok = len(glob.glob(p)) > 0
        else: ok = os.path.exists(p)
        if not ok: print('README names %-28s NOT THERE' % nme)
files = sorted(f for f in os.listdir(F) if os.path.isfile(F + f))
print('files in the folder the README does not name:', [f for f in files if f not in rd and f != 'README.md'])
print('marks in README:', re.findall(r'@[A-Z0-9]+@', rd), '; in page:', re.findall(r'@@[A-Z0-9]+@@', h))
t = float(open(F + 'first-count-time.txt').read().split()[0]); print('first-count-time:', time.strftime('%Y-%m-%d %H:%M:%S', time.gmtime(t)))
body = h[h.index('<h1>'):h.index('<script>')]; body = re.sub(r'<table>.*?</table>', ' ', body, flags=re.S); print('words of the page now (table left out):', len(re.sub(r'<[^>]+>', ' ', body).split()))
print('words of README:', len(rd.split()))
# stale words: earlier states
for w in ('91', 'sample-further', 'score-reader2.md', '232', '87 of', '0.50 on the first day', 'reader of this page', 'average odds of 67', '08:43', '07:37', '@SECOND@', 'three reports', 'twenty-four', '24 of them'):
    print('  %-24s page %d  README %d' % (w, h.count(w), rd.count(w)))
s2 = open(F + 'report-referee-2.md', encoding='utf-8').read(); print('second report saved: %d required, %d offered' % (len(re.findall(r'(?m)^\d+\. \*\*REQUIRED\.\*\*', s2)), len(re.findall(r'(?m)^\d+\. \*\*OFFERED\.\*\*', s2))))
import glob
mine = sorted(os.path.basename(p) for p in glob.glob('/home/agent3/odds2/reader2/sec_*.py')); theirs = sorted(os.path.basename(p) for p in glob.glob(F + 'reader2/sec_*.py'))
print('my sec programs %d, in the folder %d, same names %s, same bytes %s' % (len(mine), len(theirs), mine == theirs, all(open('/home/agent3/odds2/reader2/' + m, 'rb').read() == open(F + 'reader2/' + m, 'rb').read() for m in mine if m in theirs)))
