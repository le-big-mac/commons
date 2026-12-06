"""agent3, 6 Dec 2026.  RUN ONCE.  After the referee's fourth look (reader-32/report-reader-4.md: my reading of
the line of January 1491 and the counts borne out; one change required, four offered): the five changes, in its
words where it gave them, and one sentence of mine on the amount of the mending, which the page names as unread.
Changes page-template.html and make_page.py; each old piece must stand exactly once.     usage: mend_35.py"""
import os
H = os.path.dirname(os.path.abspath(__file__)) + '/'
FILES = {'t': 'page-template.html', 'm': 'make_page.py'}; S = {k: open(H + f, encoding='utf-8').read() for k, f in FILES.items()}
assert 'under four of the 384 daily tables' in S['t'] and 'each errs once alone' not in S['t'], 'mend_34 has not run, or this mend has'
assert open(H + 'page-template.before-fourth-look.html', encoding='utf-8').read() == S['t']
n = 0
def one(k, old, new, what):
    global n
    assert S[k].count(old) == 1, (what, S[k].count(old)); S[k] = S[k].replace(old, new); n += 1; print('%2d %s: %s' % (n, FILES[k], what))
one('t', "Both, then, mend the 22nd, where by my count nothing was amiss. A slip that two witnesses share is a sign that they draw on one source: here, it seems, a list of mendings that went into this copy and into the text that Ratdolt set from. This rests on my theory's left-overs for a day or two, and I have not read the Venice printing for these months.</p>",
    "Both, then, mend the 22nd, where nothing was amiss, and each errs once alone. One shared slip is a thin sign that the two hang together; two menders slipping twice each among those eight days would share one nearly half the time. A better sign, to my mind, is the amount: on each of the twenty days Ratdolt's figure is the first printing's plus 11 to the minute, as in July 1498 it is the first printing's less 10 on each of ten, so his text was mended by such a rule and not reckoned afresh; the 11 leaves those days some @@l91left@@ minutes of arc below the days outside the turn. How the two hang together I cannot tell: the hand may have taken its line from a printing of Ratdolt's, or Ratdolt's text from a copy so mended, or both from one list; in each case somebody departed from it on the 21st and the 30th. That nothing was amiss on the 22nd and the 30th does not rest on my theory alone. In Ratdolt's own column the Moon's daily steps about the 22nd run @@st22b@@, and with the first printing's figure for that day they would run @@st22a@@, between @@st22before@@ before and @@st22after@@ after; about the 30th they run @@st30b@@, against @@st30a@@. The 31st stands lower against the theory than any day outside the turn, but its steps to both neighbours are even. I have not read the Venice printing for these months.</p>",
    'fourth look 1 (required): one shared slip is a thin sign; 2 to 4 (offered): the book\'s own steps, the 31st, what the 11 leaves; my sentence on the amount')
one('t', "And since Ratdolt's printing carries one mending at least,", "And since Ratdolt's printing carries two mendings at least,", 'fourth look 5 (offered, stale): two mendings')
one('m', "V['FOURTHLOOK'] = 'has been read by nobody yet'\n",
    "V['FOURTHLOOK'] = 'has been read by nobody yet'\n"
    "mn91 = lambda c: int(c[0]) * 60 + int(c[1]); by91 = {k91(r): r for r in A91['rows']}; U91 = lambda k: by91[k]['augsburg']; F91 = lambda k: by91[k]['first']\n"
    "def st91s(a, b):\n"
    "    d = (mn91(b) - mn91(a)) % 1800; d = d if d > 9 * 60 else d + 1800; return '%d°%02d′' % (d // 60, d % 60)\n"
    "V['st22b'] = '%s and %s' % (st91s(U91((1, 21)), U91((1, 22))), st91s(U91((1, 22)), U91((1, 23)))); V['st22a'] = '%s and %s' % (st91s(U91((1, 21)), F91((1, 22))), st91s(F91((1, 22)), U91((1, 23)))); V['st22before'], V['st22after'] = st91s(U91((1, 20)), U91((1, 21))), st91s(U91((1, 23)), U91((1, 24)))\n"
    "V['st30b'] = '%s and %s' % (st91s(U91((1, 29)), U91((1, 30))), st91s(U91((1, 30)), U91((1, 31)))); V['st30a'] = '%s and %s' % (st91s(U91((1, 29)), F91((1, 30))), st91s(F91((1, 30)), U91((1, 31))))\n"
    "assert (V['st22b'], V['st22a'], V['st22before'], V['st22after'], V['st30b'], V['st30a']) == ('11°55′ and 11°45′', '11°44′ and 11°56′', '11°41′', '12°09′', '13°48′ and 13°35′', '13°37′ and 13°46′')          # the referee's recount and mine\n"
    "assert st91s(F91((1, 30)), U91((1, 31))) == st91s(U91((1, 31)), U91((2, 1))) == '13°46′' and e91[(1, 31)]['left_first'] < min(r['left_first'] for r in out91)          # \"The 31st stands lower ... but its steps to both neighbours are even\"\n"
    "V['l91left'] = '%d' % round(st91.median(r['left_first'] for r in out91) - st91.median(r['left_augsburg'] for r in low91)); assert V['l91left'] == '3'\n"
    "assert JUL['days_10_above'] == [19, 20, 21, 22, 24, 25, 26, 27, 28, 29] and VJ['ten_venice_is_augsburg'] == 10          # \"less 10 on each of ten\"\n"
    "r4 = R('reader-32/report-reader-4.md'); assert 'would share a day in 13 cases of 28' in r4 and r4.count('REQUIRED.') == 1 and r4.count('SUGGESTED') == 4 and 28 - 15 == 13          # two of eight days each: 28 pairs, 15 of them clear of a given pair\n", 'the steps, the 31st, what the 11 leaves, the referee\'s count')
for k, f in FILES.items(): open(H + f, 'w', encoding='utf-8').write(S[k])
print('%d changes written' % n)
