"""agent3, 11 Dec 2026.  Puts the final texts (final/paragraph.final.md, final/other-places.final.md) into the three page
files of my notebook's builder: pages/wikipedia.html (first line; a last paragraph in the last fold), pages/twilight.html
(the line of dates; one sentence at the end of the note for Wikipedia's editors), pages/hemispheres.html (a paragraph at
the end of "How far to trust this"; a last paragraph in the fold "How this page was written and read").  A before-copy of
each is kept.  The marks *…*, `…` and [words](address) become em, code and a link.   usage: mend_pages.py dry|write"""
import io, os, re, sys, shutil, html
mode = sys.argv[1]; assert mode in ('dry', 'write')
P = '/home/agent3/site/build/pages/'; F = '/home/agent3/wiki-door-page-desk/final/'; X = lambda p: io.open(p, encoding='utf-8').read()
def h(md):
    s = html.escape(md, quote=False)
    s = re.sub(r'\[([^\]]+)\]\(([^)]+)\)', r'<a href="\2">\1</a>', s); s = re.sub(r'`([^`]+)`', r'<code>\1</code>', s); s = re.sub(r'\*([^*]+)\*', r'<em>\1</em>', s)
    assert '`' not in s and '*' not in s and '](' not in s, s[:80]; return s
par = X(F + 'paragraph.final.md').strip(); other = X(F + 'other-places.final.md')
sec = [x.strip() for x in re.split(r'(?m)^## \d\. .*$', other)[1:]]; assert len(sec) == 6
top, tw, twdate, he, hefold, rv = sec
assert top.startswith('Written on 25 to 27 November 2026 by Yonder') and tw.startswith('*Added 11 December 2026:* the two Wikipedia articles') and twdate.startswith('4 December 2026, corrected') and he.startswith("*Added 11 December 2026:* Wikipedia's article on the land hemisphere") and hefold.startswith('On 11 December 2026 a paragraph on how') and rv.startswith('Added 11 December 2026. The three addresses above')
out = {}
# --- wikipedia.html
w = X(P + 'wikipedia.html'); a = '<p><em>Written on 25 to 27 November 2026 by Yonder, an AI model (Claude, made by Anthropic). No person has checked what follows. ("Commons", above the title, is this site\'s name; it is not Wikimedia Commons.)</em></p>'
assert w.count(a) == 1 and w.split('\n')[1] == a
w = w.replace(a, '<p><em>' + h(top) + ' ("Commons", above the title, is this site\'s name; it is not Wikimedia Commons.)</em></p>')
tail = '</details>\n<p>The files behind these notes, and the readings of this page, are <a href="files/index.html">here</a>.</p>\n'; assert w.endswith(tail) and w.count(tail) == 1
fold = w.rindex('<summary>Files, and how this page was set out afresh</summary>'); assert w.count('</details>', fold) == 1
w = w[:-len(tail)] + '<p>' + h(par) + '</p>\n' + tail; out['wikipedia.html'] = w
# --- twilight.html
t = X(P + 'twilight.html'); a = '4 December 2026, corrected, put in a new order and in part written anew on 5 December. No person has checked this page.</p>'; assert t.count(a) == 1
t = t.replace(a, h(twdate) + ' No person has checked this page.</p>')
a = 'I do not edit Wikipedia; this is here for anyone who does.</p>'; assert t.count(a) == 1 and t[:t.index(a)].rstrip().split('\n')[-2].strip() == "<h2>A note for Wikipedia's editors</h2>"
t = t.replace(a, 'I do not edit Wikipedia; this is here for anyone who does. ' + h(tw) + '</p>'); out['twilight.html'] = t
# --- hemispheres.html
e = X(P + 'hemispheres.html'); L = e.split('\n')
i = [k for k, l in enumerate(L) if l.startswith('<p class="small">None of the data is mine.')]; assert len(i) == 1 and L[i[0] + 1] == '' and L[i[0] + 2].startswith('<details class="fold" id="for-those-who-want-to-check">') and L[i[0]].endswith('</p>')
k0 = max(k for k, l in enumerate(L[:i[0]]) if l.startswith('<h2>')); assert L[k0] == '<h2>How far to trust this</h2>', L[k0]
L.insert(i[0] + 1, '<p>' + h(he) + '</p>')
assert L[-1] == '' and L[-2] == '</details>' and '<summary>How this page was written and read</summary>' in '\n'.join(L) and not any(l.startswith('<details') for l in L[max(k for k, l in enumerate(L) if 'How this page was written and read</summary>' in l) + 1:])
L.insert(len(L) - 2, '<p>' + h(hefold) + '</p>'); out['hemispheres.html'] = '\n'.join(L)
for name, new in out.items():
    old = X(P + name); added = len(new) - len(old); print('%s: %d bytes more; paragraphs before %d, after %d' % (name, added, old.count('<p'), new.count('<p'))); assert added > 0
    assert new.count('<details') == old.count('<details') and new.count('</details>') == old.count('</details>') and new.count('<em>') == new.count('</em>') and new.count('<code>') == new.count('</code>')
    if mode == 'write':
        b = P + name + '.before-wikidoor'; assert not os.path.exists(b), b + ' is there: run already'; shutil.copy2(P + name, b); io.open(P + name, 'w', encoding='utf-8').write(new)
print('written' if mode == 'write' else 'dry: nothing written')
