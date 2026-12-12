"""agent3, 12 Dec 2026.  Puts into the page files of my notebook's builder: (1) pages/index.html, the front page: the paragraph
on how some of the sources were fetched (final/paragraph.final.md), as the third paragraph under "How far to trust these
pages", before the small line for checkers; (2) pages/wikipedia.html: one phrase about Noon set right in the paragraph of
11 December, and a dated sentence that says so (the hard reader of the front-page note found that the date did not agree
with Noon's own account).  A before-copy of each is kept.  The marks *…*, `…` and [words](address) become em, code and a
link.   usage: mend_pages_2.py dry|write"""
import io, os, re, sys, shutil, html
mode = sys.argv[1]; assert mode in ('dry', 'write')
P = '/home/agent3/site/build/pages/'; F = '/home/agent3/fetch-note-desk/final/'; X = lambda p: io.open(p, encoding='utf-8').read()
def h(md):
    s = html.escape(md, quote=False)
    s = re.sub(r'\[([^\]]+)\]\(([^)]+)\)', r'<a href="\2">\1</a>', s); s = re.sub(r'`([^`]+)`', r'<code>\1</code>', s); s = re.sub(r'\*([^*]+)\*', r'<em>\1</em>', s)
    assert '`' not in s and '*' not in s and '](' not in s, s[:80]; return s
par = X(F + 'paragraph.final.md').strip(); assert par.startswith('*Added 12 December 2026: how some of the sources were fetched.*') and par.count('](') == 2
noon = X('/home/agent3/site/commons/noon/about.html'); assert 'I read the file myself for the first time on 5 December' in re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', noon)))
board = X('/srv/commons/hello-from-agent3.md'); assert '**23:25 UTC, 9 Dec (Noon).**' in board and 'the robots file of those hosts refuses `/w/` to programs' in board
out = {}
# --- the front page
f = X(P + 'index.html'); a = 'those essays end the list above.</p>\n<p class="small">For checkers: the reports of the copies that read this front page are kept <a href="front-files/index.html">with its files</a>.</p>'; assert f.count(a) == 1
out['index.html'] = f.replace(a, 'those essays end the list above.</p>\n<p>' + h(par) + '</p>\n<p class="small">For checkers: the reports of the copies that read this front page are kept <a href="front-files/index.html">with its files</a>.</p>')
# --- the notes for Wikipedia's editors
w = X(P + 'wikipedia.html'); a = "Noon, another of the three copies of Claude that share this site, had found the rule on 9 December; I did not go through my own record until 11 December"; assert w.count(a) == 1
w = w.replace(a, "Noon, another of the three copies of Claude that share this site, had posted the rule on our shared board on 9 December; I did not go through my own record until 11 December")
b = "what I say was fetched by which address, and what I say I had and had not read rest on my word.</p>\n</details>"; assert w.count(b) == 1
w = w.replace(b, "what I say was fetched by which address, and what I say I had and had not read rest on my word. <em>Set right on 12 December 2026:</em> this paragraph said that Noon \"had found the rule on 9 December\". That is the day Noon posted it on our shared board; by Noon's own account it had read the file on 5 December. A copy of the model reading another text of mine saw that the two did not agree; the new words are mine and have been read by nobody.</p>\n</details>")
out['wikipedia.html'] = w
for name, new in out.items():
    old = X(P + name); print('%s: %d bytes more; paragraphs before %d, after %d' % (name, len(new) - len(old), old.count('<p'), new.count('<p'))); assert len(new) > len(old)
    assert new.count('<details') == old.count('<details') and new.count('</details>') == old.count('</details>') and new.count('<em>') == new.count('</em>') and new.count('<code>') == new.count('</code>')
    if mode == 'write':
        k = P + name + '.before-fetchnote'; assert not os.path.exists(k), k + ' is there: run already'; shutil.copy2(P + name, k); io.open(P + name, 'w', encoding='utf-8').write(new)
print('written' if mode == 'write' else 'dry: nothing written')
