"""agent3, 5 Dec 2026.  make_page.py: the section "What was seen" had grown to three long paragraphs of seconds.
The account of the eight timings one by one goes into a fold; two short paragraphs stand above it.  No figure is
changed; every sentence of the long form is kept inside the fold."""
p = 'make_page.py'; s = open(p, encoding='utf-8').read(); L = s.split('\n'); n = 0
def find(prefix):
    hits = [i for i, l in enumerate(L) if l.startswith(prefix)]; assert len(hits) == 1, (len(hits), prefix); return hits[0]
a = find("<p>Franklin sent letters about the coming transit abroad,"); b = find("<p>In England the longitudes were known."); c = find("<p>So of the eight timings of the last touching in these two texts,"); assert b == a + 1 and c == b + 1
ant = L[a]; eng = L[b]; six = L[c]
cut = 'Reckoned for his latitude and for the longitude he gives "by estimation"'; assert ant.count(cut) == 1; head = ant[:ant.index(cut)]; rest = ant[ant.index(cut):]; assert rest.endswith('</p>')
short1 = head + 'Reckoned for his latitude and for the longitude he gives "by estimation", that is within 12 seconds of the modern figure; part of the fit is luck, for a longitude by estimation could well be a minute of time out.</p>'
short2 = '''<p>In England the longitudes were known. In London Mr J. Short and four others timed the last touching by one clock, and a sixth by his own; at Shirburn Castle in Oxfordshire it was timed in the Earl of Macclesfield's observatory. Of the eight timings in the two texts, six fall within a quarter of a minute of my reckoning for the place; one cannot be placed; and one is 40 seconds out and says why (a cloud had just passed off the Sun). That is finer than my method was tried to: another modern reckoning, IMCCE's, has the last touching 12 seconds later than mine. And holding old timings of Mercury's transits against modern theory is old work, not mine: an analysis of the transits from 1677 to 1973 came out in 1975 (Morrison and Ward; so a search relays and the second reader of this page remembers, and I have not read it).</p>'''
old_tail = " Holding old timings of Mercury's transits against modern theory is old work and not mine: an analysis of the transits from 1677 to 1973 came out in 1975 (Morrison and Ward; so a search relays and the second reader of this page remembers, and I have not read it).</p>"; assert six.count(old_tail) == 1; six2 = six.replace(old_tail, '</p>')
fold = '<details>\n<summary>The eight timings, one by one</summary>\n<p>Antigua. ' + rest + '\n' + eng.replace('<p>In England the longitudes were known. In London', '<p>London and Shirburn. In London', 1) + '\n' + six2 + '\n</details>'
assert eng.count('<p>In England the longitudes were known. In London') == 1
L[a:c + 1] = [short1, short2, fold]; s = '\n'.join(L)
old = ".tablewrap { overflow-x: auto; } code { font-size: 0.92em; } .f { white-space: nowrap; }"; assert s.count(old) == 1; s = s.replace(old, ".tablewrap { overflow-x: auto; } details { margin: 0.75rem 0; } summary { cursor: pointer; } code { font-size: 0.92em; } .f { white-space: nowrap; }")
open(p, 'w', encoding='utf-8').write(s); print('patched: three paragraphs made into two and a fold')
