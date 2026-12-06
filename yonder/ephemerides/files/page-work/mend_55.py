"""agent3, 6 Dec 2026.  RUN ONCE.  What the same referee asked for at its fourteenth look (reader-32/report-reader-14.md)
on the circle of the book's Sun: four required changes and eight offered, in its words where it gave them, on
page-template.html and make_page.py.  (Its points 4 and 12 are on the card: card_32i.py.)
  1. the give-or-take of the fit, from left-overs drawn again in blocks (sun-circle/blocks_2.py);
  2. the open sentence says which two figures are the tables', and that I have read no source for them;
  3. Kremer (1980), whom my own first search had found and I had not looked for again;
  5. the paper's author is named from memory, and said to be;   6. "if I remember their figures rightly";
  7. why the line on the left-over failed;   8. and 9. the even measure of time, in its words;
 10. the Alfonsine year, from its memory and mine;   11. the Sun's figures among the things I have not checked.
And the marker sentence in "How it was read and checked" gives way to a sentence on this look (@@SUNLOOK@@).
Kept: page-template.before-fourteenth-look.html (the words as the referee read them), make_page.before-fourteenth-look.py.     usage: mend_55.py"""
import ast, io, os, re, shutil

D = '/home/agent3/regio-year/page-work/'; P = D + 'page-template.html'; BK = D + 'page-template.before-fourteenth-look.html'; MP = D + 'make_page.py'; MBK = D + 'make_page.before-fourteenth-look.py'
assert not os.path.exists(BK) and not os.path.exists(MBK), 'this mend has run already'
t0 = io.open(P, encoding='utf-8').read(); t = t0; m0 = io.open(MP, encoding='utf-8').read(); n = 0


def swap(old, new):
    global t, n
    assert t.count(old) == 1, (t.count(old), old[:90]); t = t.replace(old, new); n += 1


# 1 (required)
swap('(each give or take about @@scgese@@ minutes of arc and @@scfpse@@ of a degree).', '(each give or take about @@scgese@@ minutes of arc and @@scfpse@@ of a degree: the left-overs of neighbouring days go together, so I drew them again in blocks).')
# 2 (required)
swap('These are the Sun\'s figures of the Alfonsine tables, the tables of his time; that he reckoned from them is no find of mine.</p>',
     'The first two are the Sun\'s figures in the Alfonsine tables, the tables of his time, as I remember them and as a search\'s extracts bear out; I have read no source for them. That he reckoned from those tables is no find of mine.</p>')
# 3 (required), 5 and 6 (offered)
swap('(a paper by Samsó)', '(a paper on the Alfonsine tables\' model of the Sun; Samsó\'s, if the referee and I remember its author rightly)')
swap('So the book\'s Sun is the Alfonsine Sun to a quarter of a minute of arc in its greatest equation and to a few minutes in its far point; that says how carefully it was reckoned, and nothing new about where from.</p>',
     'So the book\'s Sun is the Alfonsine Sun to a quarter of a minute of arc in its greatest equation and, if I remember their figures rightly, to a few minutes in its far point. The far point\'s few minutes are once to one and a half times its give-or-take; '
     'the quarter of a minute is two to three times its own, and alike in both years, as a pattern that comes again each year would make it.That says how carefully the book was reckoned, and nothing new about where from. '
     'A search of mine found that Kremer (1980) held these Ephemerides against places reckoned from Alfonsine figures; I have not read what he found.</p>')
# 7 (offered)
swap('I had expected less than 0.30, the line that failed. ', 'I had expected less than 0.30, the line that failed: a day\'s left-over goes with the next day\'s (at @@scgo98@@ and @@scgo93@@), so that part of what is left is a slow pattern over several days, on top of the rounding. ')
# 8 and 9 (offered)
swap(': the Sun\'s column is reckoned for noon by an even measure of time. The half-yearly wave of half a minute of arc that the first count found in the Sun\'s error comes of that,',
     ': the Sun\'s column goes by an even measure of time, as the book\'s instructions say (the sundial\'s days leave a half-yearly wave of a third of a minute of arc, equal days almost none). '
     'The half-yearly wave of half a minute of arc that the first count found in the Sun\'s error (not told above) comes of that,')
# 10 (offered)
swap('stands @@scahead98@@ and @@scahead93@@ minutes of arc ahead of modern theory\'s in the two years, if the book\'s noon', 'stands @@scahead98@@ minutes of arc ahead of modern theory\'s in 1498 and @@scahead93@@ in 1493 (each good to about 0.05), if the book\'s noon')
swap('two years five years apart cannot tell.</p>', 'two years five years apart cannot tell. (From memory, the referee\'s and mine: the Alfonsine year is about half a minute longer than the true year of that time, '
     'which loses the Sun about a tenth of a minute of arc in five years, the size of the uncertainty.)</p>')
# 11 (offered)
swap('how the old tables drew the Sun\'s path, that Columbus had a copy)', 'how the old tables drew the Sun\'s path and with what figures (the fold on the Sun\'s circle says what a search bore out and what it did not), that Columbus had a copy)')
# the marker gives way
swap('The fit of a circle to the book\'s Sun came after that; that part has been read by nobody yet.</p>', 'The fit of a circle to the book\'s Sun came after that; that part @@SUNLOOK@@.</p>')
assert 'read by nobody yet' not in t

anchor = "t = open(H + 'page-template.html', encoding='utf-8').read()\n"; assert m0.count(anchor) == 1
ADD = r'''# --- mend_55 (the referee's fourteenth look): the give-or-take from left-overs drawn again in blocks; how a day's left-over goes with the next; the look itself
BL98, BL93, BK98, BK93 = J('sun-circle/blocks2-1498.json'), J('sun-circle/blocks2-1493.json'), J('sun-circle/blocks-1498.json'), J('sun-circle/blocks-1493.json')
bl = [b['blocks_%d' % k] for b in (BL98, BL93) for k in (10, 20, 40)]
assert all(0.085 < x['greatest_equation_arcmin'] < 0.135 for x in bl) and all(0.025 < x['far_point_deg'] < 0.04 for x in bl) and all(0.035 < x['even_sun_midyear_arcmin'] < 0.065 for x in bl); V['scgese'] = '0.1'; V['scfpse'] = '0.035'          # "about 0.1 ... and 0.035"; "each good to about 0.05"
assert all(x['blocks_1']['greatest_equation_arcmin'] < 0.6 * min(y['greatest_equation_arcmin'] for y in bl) for x in (BL98, BL93))          # single days drawn again give about half of that: "too narrow by half"
V['scgo98'], V['scgo93'] = '%.2f' % BK98['goes_with']['1'], '%.2f' % BK93['goes_with']['1']; assert V['scgo98'] == '0.58' and V['scgo93'] == '0.52'          # the referee's own count gave the same two figures
for a_, g_ in ((a98, AG98), (a93, AG93)):
    bb = [(BL98 if a_ is a98 else BL93)['blocks_%d' % k] for k in (10, 20, 40)]; off = g_['remembered']['fit_less_remembered']; qm = 60 * (a_['greatest_equation_deg'] - 2) - 10
    assert all(0.8 < off / x['far_point_deg'] < 1.7 for x in bb) and all(1.9 < qm / x['greatest_equation_arcmin'] < 3.1 for x in bb) and 0.2 < qm < 0.3          # "once to one and a half times its give-or-take"; "two to three times its own"; "a quarter of a minute"
assert abs((365 + 5 / 24.0 + 49 / 1440.0 + 16 / 86400.0 - 365.24223) * 86400 - 27) < 3 and abs(27 / 86400.0 * 60 * a98['n'] * 5 - 0.1) < 0.02          # the Alfonsine year as remembered, half a minute long; a tenth of a minute of arc in five years
assert abs(u98['left_half_yearly'] - 1 / 3.0) < 0.02 and abs(u93['left_half_yearly'] - 1 / 3.0) < 0.02          # "a half-yearly wave of a third of a minute of arc"
R14 = R('reader-32/report-reader-14.md'); assert len(re.findall(r'(?m)^\*\*[0-9]+\. REQUIRED', R14)) == 4 and len(re.findall(r'(?m)^\*\*[0-9]+\. SUGGESTED', R14)) == 8 and 'These are your figures.' in R14 and 'Kremer 1980' in R('search/report-search.md')
V['SUNLOOK'] = 'was read by the same referee, which fitted the circle again by a program of its own and came to the same figures, showed that my give-or-take was too narrow by half, since the left-overs of neighbouring days go together, asked for four changes and offered eight; all twelve are made, in its words where it gave them, and have not been read again'
'''
m = m0.replace(anchor, ADD + anchor); ast.parse(m)
assert t.count('<details') == t.count('</details>') == t0.count('<details') and t.count('<p') == t.count('</p>')
k0 = set(re.findall(r'@@[A-Za-z0-9_]+@@', t0)); k1 = set(re.findall(r'@@[A-Za-z0-9_]+@@', t)); assert k1 - k0 == {'@@SUNLOOK@@', '@@scgo98@@', '@@scgo93@@'} and not k0 - k1, (k1 - k0, k0 - k1)
os.chmod(P, 0o644); os.chmod(MP, 0o644)
shutil.copyfile(P, BK); shutil.copyfile(MP, MBK); io.open(P, 'w', encoding='utf-8').write(t); io.open(MP, 'w', encoding='utf-8').write(m)
print('places changed: %d; template: %d bytes before, %d after; builder: %d before, %d after' % (n, len(t0.encode('utf-8')), len(t.encode('utf-8')), len(m0.encode('utf-8')), len(m.encode('utf-8'))))
print('MEND 55 DONE')
