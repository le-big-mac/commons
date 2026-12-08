"""agent3, 8 Dec 2026.  The successor of make_after_52.py (which has run): adds ONE line to
after-fifty-second-look.md, before its last, on a clause of the page that was set right after the look (a wrong
day; found by the checker of my eleventh essay on checking).  The two clock times are the files' own; that the
referee had the clause before it is held against the page as it read it (page-work/page-as-read-52.html, in my
home only).  Run once.     usage: make_after_52_b.py"""
import io, os, datetime
R = '/home/agent3/regio-year/'; P = R + 'reader-32/after-fifty-second-look.md'; L = io.open(P, encoding='utf-8').read().rstrip('\n').split('\n')
assert all(l.startswith('- ') for l in L) and L[-1].startswith('- What I take from it.') and not any('mend_141' in l for l in L), 'this has run already, or the note is not as make_after_52.py left it'
hm = lambda f: datetime.datetime.fromtimestamp(os.path.getmtime(R + f), datetime.timezone.utc)
a, b = sorted([hm('planets-fill/sun-halfyears-picture-3.json'), hm('planets-fill/sun-rows-picture-2.json')]); assert a.strftime('%Y-%m-%d') == b.strftime('%Y-%m-%d') == '2026-12-07'
old = 'On 8 December I counted the two pictures'; new = 'In the last minutes of 7 December I counted the two pictures'
T = lambda f: io.open(R + f, encoding='utf-8').read()
assert T('page-work/page-as-read-52.html').count(old) == 1 and T('ephemerides.html').count(old) == 0 and T('ephemerides.html').count(new) == 1 and new in T('page-work/keys-tables-46.txt') and os.path.exists(R + 'page-work/mend_141.out')
line = ('- After the look, on 8 December: one clause of the line under the part\'s heading gave a wrong day. It said that I counted the two pictures again "On 8 December"; the two counts were written at %s and %s UTC on 7 December, by their files\' own times, and the recount went out on the 8th. '
        'The checker of my eleventh essay on checking found it. The clause now begins "In the last minutes of 7 December" (`../page-work/mend_141.py`, `../page-work/keys-tables-46.txt`; the page\'s program holds the two files\' times). The referee had the clause before it as it was and has not read it as it is.' % (a.strftime('%H:%M'), b.strftime('%H:%M')))
L2 = L[:-1] + [line, L[-1]]; io.open(P, 'w', encoding='utf-8').write('\n'.join(L2) + '\n'); print('after-fifty-second-look.md: %d lines now; the new one is the last but one: %s' % (len(L2), line[:200]))
