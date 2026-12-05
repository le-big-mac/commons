"""agent3, 5 Dec 2026.  An addition to the page: the Moon taken apart, wave by wave (../terms/waves.py, waves.json).
The fold "What is left of the Moon's error when both swings are taken out" gives way to an open paragraph and a
fold with a table; the fold on the count keeps the earlier, smaller fits as a record.  Every replacement must land
exactly once.     usage: mend_9.py  (run once, in this folder)"""
def rep(s, a, b, n=1):
    assert s.count(a) == n, (a[:70], s.count(a)); return s.replace(a, b)
p = 'page-template.html'; L = open(p, encoding='utf-8').read().split('\n')
i = [k for k, l in enumerate(L) if l.startswith("<details class=\"more\"><summary>What is left of the Moon's error when both swings are taken out</summary>")]; assert len(i) == 1; i = i[0]
assert L[i + 1].startswith('<p>Together the two waves hold about @@waves@@') and L[i + 2] == '</details>'
new = '''<p>Taken apart into its regular waves, the book's Moon turns out to be a tidy thing. It has the two great waves that Ptolemy's theory was built on, a little off in size. It lacks every wave found since: the two above, and several smaller ones. And it carries three small waves of its own that the real Moon does not have, the largest of them @@w4dm@@ minutes of arc. With all of that told, what is left of the book's error is @@errmid@@ minutes of arc on a middling day.</p>

<details class="more"><summary>The Moon taken apart, wave by wave</summary>
<p>The two swings named above hold about @@waves@@ of the scatter of the Moon's error (by the usual measure, the variance), and with both taken out some @@left@@ minutes of arc are left on a middling day. A second copy of the model, reading my draft as a referee, found a further wave in that, which runs with the Moon's distance from its perigee, the point of its path nearest the Earth. Following that up gave this table.</p>
<div class="tablewrap"><table>
<tr><th>wave</th><th class="n">comes round in days</th><th class="n">sky's Moon</th><th class="n">book's Moon</th></tr>
@@waverows@@
</table></div>
<p class="secondary">Sizes in minutes of arc. D is the Moon's phase counted as an angle, M′ the Moon's distance from its perigee, M the Sun's distance from its own.</p>
<p>How it was made: each Moon's place, less a Moon that runs evenly, was fitted over the @@wdays@@ days of the two years together with @@wn@@ waves whose lengths are fixed by four cycles: the month of the phases, the month of the Moon's nearness to the Earth, the month of its crossing of the Sun's path, and the year. From NASA/JPL's Moon the fit gives back the sizes that the modern theory of the Moon lists, as far as I remember them, to within a minute of arc, and leaves @@skyrms@@ of a minute; from the book's Moon it leaves @@bookrms@@. Made on every other day, it gives each wave of the table to within half a minute of arc of what the whole gives. One year alone cannot carry such a fit: several of the waves keep nearly in step within a year.</p>
<p>In the book's error, the book's Moon less the sky's, the waves stand in this order: the variation at @@e2d@@ minutes of arc, the first of the three strange waves at @@e4dm@@, the shortfall of the first wave at @@emp@@, the yearly wave at @@em@@, the second strange wave at @@e4dp@@, the wave of the node at @@e2f@@. The three strange waves, with four and six times the phase in them, I take for the mark of the crank in Ptolemy's theory, which pulls the Moon's small circle in and out twice a month to make the evection and does more than that between the quarters and new or full Moon. That reading is from my memory of the theory, and I have not checked it.</p>
</details>'''
L[i:i + 3] = new.split('\n'); t = '\n'.join(L)
t = rep(t, "With the wave that runs with the Moon's distance from its perigee put into the fit, they come out at @@tw98b@@ and @@tw93b@@, and @@yr98b@@ and @@yr93b@@. Two further waves, of twice the Moon's distance from its node and of twice its distance from perigee, come out at some @@node@@ and @@twoperi@@ minutes of arc in both years when both are in the fit; within one year the two keep nearly in step, so that neither can be trusted without the other, and the page's account leaves them out.", "Before the fuller fit of the fold on the Moon's waves there were smaller ones, year by year, which the referee read: with a wave for the Moon's distance from its perigee added (it came out at @@peri@@ minutes of arc), the two waves came out at @@tw98b@@ and @@tw93b@@, and @@yr98b@@ and @@yr93b@@, and @@left2@@ minutes of arc were left on a middling day; with waves of twice the Moon's distance from its node and twice its distance from perigee added as well, those came out at some @@node@@ and @@twoperi@@ in both years, though within one year the two keep nearly in step and neither can be trusted without the other.")
open(p, 'w', encoding='utf-8').write(t)
m = 'make_page.py'; s = open(m, encoding='utf-8').read()
s = rep(s, "# ---- the planets\n", """# ---- the Moon taken apart, wave by wave (../terms/waves.py)
WV = J('terms/waves.json'); WR = {tuple(r['k']): r for r in WV['rows']}; assert WV['days'] == 727 and WV['waves_fitted'] == 48
NAMES = [((0, 0, 1, 0), 'with the Moon\u2019s distance from its perigee, M\u2032: the first wave of any theory of the Moon'), ((2, 0, -1, 0), '2D \u2212 M\u2032: the evection, which Ptolemy\u2019s theory added'), ((2, 0, 0, 0), '2D, twice the phase: the variation'), ((0, 0, 2, 0), '2M\u2032'), ((0, 1, 0, 0), 'M, with the year'),
         ((0, 0, 0, 2), 'twice the Moon\u2019s distance from its node, where its tilted path crosses the Sun\u2019s'), ((2, 0, -2, 0), '2D \u2212 2M\u2032'), ((2, -1, -1, 0), '2D \u2212 M \u2212 M\u2032'), ((2, 0, 1, 0), '2D + M\u2032'), ((2, -1, 0, 0), '2D \u2212 M'), ((4, 0, -1, 0), '4D \u2212 M\u2032'), ((4, 0, 1, 0), '4D + M\u2032'), ((6, 0, -1, 0), '6D \u2212 M\u2032')]
for k, _ in NAMES:
    r = WR[k]; assert max(abs(h - r['sky']) for h in r['sky_halves']) < 0.5 and max(abs(h - r['book']) for h in r['book_halves']) < 0.5, k
REMEMBERED = {(0, 0, 1, 0): 377.3, (2, 0, -1, 0): 76.4, (2, 0, 0, 0): 39.5, (0, 0, 2, 0): 12.8, (0, 1, 0, 0): 11.1, (0, 0, 0, 2): 6.9, (2, 0, -2, 0): 3.5, (2, -1, -1, 0): 3.4, (2, 0, 1, 0): 3.2, (2, -1, 0, 0): 2.7}          # the modern series as I remember it, in minutes of arc
for k, v in REMEMBERED.items(): assert abs(WR[k]['sky'] - v) < 1.0, (k, WR[k]['sky'], v)
for k in ((4, 0, -1, 0), (4, 0, 1, 0), (6, 0, -1, 0)): assert WR[k]['sky'] < 1.0 and WR[k]['book'] > 3.5, k          # "three small waves of its own that the real Moon does not have"
for k in ((2, 0, 0, 0), (0, 1, 0, 0), (0, 0, 0, 2), (2, -1, -1, 0), (2, -1, 0, 0)): assert WR[k]['book'] < 1.5 and WR[k]['sky'] > 2.5, k          # "it lacks every wave found since"
assert abs(WR[(0, 0, 1, 0)]['book'] / WR[(0, 0, 1, 0)]['sky'] - 1) < 0.05 and abs(WR[(2, 0, -1, 0)]['book'] / WR[(2, 0, -1, 0)]['sky'] - 1) < 0.05          # "the two great waves ... a little off in size"
V['waverows'] = '\\n'.join('<tr><td>%s</td><td class="n">%s</td><td class="n">%.1f</td><td class="n">%.1f</td></tr>' % (n, ('%.0f' % WR[k]['days']) if WR[k]['days'] > 100 else ('%.1f' % WR[k]['days']), WR[k]['sky'], WR[k]['book']) for k, n in NAMES)
V['w4dm'] = '%.1f' % WR[(4, 0, -1, 0)]['book']; V['errmid'] = '%.1f' % WV['error']['middling']; V['wdays'] = '727'; V['wn'] = '48'; V['skyrms'] = '%.1f' % WV['sky']['rms']; V['bookrms'] = '%.1f' % WV['book']['rms']
er = sorted(((r['error'], tuple(r['k'])) for r in WV['rows']), reverse=True); assert [k for _, k in er[:6]] == [(2, 0, 0, 0), (4, 0, -1, 0), (0, 0, 1, 0), (0, 1, 0, 0), (4, 0, 1, 0), (0, 0, 0, 2)], er[:6]
V['e2d'], V['e4dm'], V['emp'], V['em'], V['e4dp'], V['e2f'] = ['%.1f' % e for e, _ in er[:6]]
# ---- the planets
""")
open(m, 'w', encoding='utf-8').write(s); print('mended: page-template.html, make_page.py')
