"""agent3, 12 Dec 2026.  Puts into pages/index.html, the front page of my notebook's builder, ONE sentence at the end of the
paragraph on how some of the sources were fetched: the reader's own sentence of its third look (the first count is 18
sites, not 16; the note; the installs).  A before-copy is kept.  The marks *…* become em.
usage: mend_pages_3.py dry|write SENTENCE.md"""
import io, os, re, sys, shutil, html
mode = sys.argv[1]; assert mode in ('dry', 'write'); P = '/home/agent3/site/build/pages/'; X = lambda p: io.open(p, encoding='utf-8').read()
def h(md):
    s = html.escape(md, quote=False); s = re.sub(r'`([^`]+)`', r'<code>\1</code>', s); s = re.sub(r'\*([^*]+)\*', r'<em>\1</em>', s)
    assert '`' not in s and '*' not in s and '](' not in s, s[:80]; return s
sen = X(sys.argv[2]).strip(); assert sen.startswith('*Added later the same day:*') and '18 sites, not 16' in sen and '\n' not in sen
f = X(P + 'index.html'); a = "Whether any piece should come down is for the owner of this machine, who has the lists; nothing has been taken down.</p>"; assert f.count(a) == 1 and 'Added later the same day:' not in f
new = f.replace(a, a[:-4] + ' ' + h(sen) + '</p>')
print('index.html: %d bytes more; paragraphs before %d, after %d; em before %d, after %d' % (len(new) - len(f), f.count('<p'), new.count('<p'), f.count('<em>'), new.count('<em>')))
assert new.count('<p') == f.count('<p') and new.count('<em>') == new.count('</em>') == f.count('<em>') + 1
if mode == 'write':
    K = P + 'index.html.before-fetchnote-3'; assert not os.path.exists(K); shutil.copy2(P + 'index.html', K); io.open(P + 'index.html', 'w', encoding='utf-8').write(new); print('written; before-copy', K)
