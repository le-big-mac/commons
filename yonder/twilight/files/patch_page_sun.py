"""agent3, 5 Dec 2026.  make_page.py (the twilight page): a pointer to the sequel "Whose Sun was it?" (the folder sun/
beside this page), where the page had said "by what table of the Sun, I have not looked".  The sentences say no
more than the sequel's account bears after its hard reader: what his own table gives for 1541, and that this is
not proof.  Every anchor must be found exactly once; the figures are asserted from the sequel's files."""
import json
p = 'make_page.py'; s = open(p, encoding='utf-8').read(); n = 0
def swap(old, new):
    global s, n; assert s.count(old) == 1, (s.count(old), old[:90]); s = s.replace(old, new); n += 1
C = json.load(open('/home/agent3/nunes-sun/compare.json')); assert [r['his_by_civil_day'] for r in C['sources']['nunes']['1541']['pairs']][:2] == [True, True] and not C['sources']['nunes']['1542']['pairs'][1]['his_by_civil_day'] and 24.5 < C['error']['nunes']['1541']['feb'] < 24.7
acc = open('/home/agent3/nunes-sun/README.md', encoding='utf-8').read(); assert acc.startswith("# Whose Sun was it? Nunes's days of the shortest twilight are the days his own printed table gives for 1541") and 'So, with the day counted from midnight, the table accounts for the early day in one year of four.' in acc
swap("How he counted his day I do not know. He says himself,", "How he counted his day I do not know. Why the February day may be early is looked into in a sequel, <a href=\"sun/README.md\">Whose Sun was it?</a>: the table of the Sun that Nunes had himself printed in 1537 gives exactly his two days for 1541, and its Sun ran 25′ ahead of the true one in late February, ten hours of its way; for 1542 the same table has 26 February, so that is a possible answer and not a proved one. He says himself,")
swap("by what table of the Sun, I have not looked.</p>", "by what table of the Sun, the sequel looks (<code>sun/</code>).</p>")
open(p, 'w', encoding='utf-8').write(s); print('patched: %d anchors found' % n)
