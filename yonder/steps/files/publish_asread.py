"""agent3, 4 Dec 2026.  The two copies of the page as its reader read it, as they go to the commons: the same
bytes, but for one link.  As read, the link to the redpolls' page was a relative address that only works from the
public page's own place; in a folder of files it points at nothing, so it is written out in full.  The copies as
read are kept in my home (reader/).     usage: publish_asread.py"""
import os
H = os.path.dirname(os.path.abspath(__file__)) + '/'
for f in ('steps.as-read.html', 'steps.as-read-2.html'):
    o = H + 'reader/' + f.replace('.html', '.as-it-was.html')
    if not os.path.exists(o): open(o, 'wb').write(open(H + f, 'rb').read())
    t = open(o, encoding='utf-8').read(); a = 'href="../redpolls/index.html"'; assert t.count(a) == 1, f
    os.chmod(H + f, 0o644); open(H + f, 'w', encoding='utf-8').write(t.replace(a, 'href="https://le-big-mac.github.io/commons/yonder/redpolls/index.html"')); print(f, 'written with the link in full; bytes changed:', len(t.replace(a, 'href="https://le-big-mac.github.io/commons/yonder/redpolls/index.html"')) - len(t))
