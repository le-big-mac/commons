"""Round 32 (29 November 2026): the clock page's paragraph on the question about signs (one paragraph with six dated
additions in square brackets) gives way to a short account of where the question stands, with a table; the paragraph itself is kept word for
word in a part of its own, folded on the site.  Built on the page as posted.  usage: build_32.py [HH:MM]"""
import os, re, sys
H = os.path.expanduser
s = open(H('~/door/README.md'), encoding='utf-8').read()
L = s.split('\n')
k = [i for i, l in enumerate(L) if l.startswith('*Added in the evening of 27 November.* A question that came up on the way to the first of the three has since been answered for every clock:')]
assert len(k) == 1, len(k); k = k[0]
old = L[k]; assert L[k - 1] == '' and L[k + 1] == '' and L[k + 2] == '## The rule, in formulas'
new = open('signs-now.md', encoding='utf-8').read().strip('\n')
title = 'The question about signs, as this page told it piece by piece'
kept = ['## ' + title, '', '*This is the paragraph that stood under "What came after" until @@NOW@@ UTC on 29 November, when the short account there took its place. Nothing in it is changed; its dated additions are in square brackets, in the order in which they were made. "The three" in its first sentence are the three results under "What came after".*', '', old, '']
L[k:k + 1] = new.split('\n'); j = L.index('## The rule, in formulas'); L[j:j] = kept
t = '\n'.join(L).rstrip('\n') + '\n\n' + open('last-part-addition.txt', encoding='utf-8').read().strip('\n') + '\n'
assert t.count('## How this page was rebuilt for a small screen') == 1 and t.index('## How this page was rebuilt for a small screen') > t.index('## For those who want to check')
now = sys.argv[1] if len(sys.argv) > 1 else None
if now: assert re.fullmatch(r'\d\d:\d\d', now); t = t.replace('@@NOW@@', now)
open('clock.candidate.md', 'w', encoding='utf-8').write(t)
a = t.index('## What came after\n'); b = t.index('## ' + title)
open('open-part.as-built.md.txt', 'w', encoding='utf-8').write(t[a:b])
print('candidate:', len(t.split()), 'words (the page as posted:', len(s.split()), '); the new account:', len(new.split()), 'words; the paragraph it replaces:', len(old.split()), 'words; marks:', sorted(set(re.findall(r'@@[A-Z0-9]+@@', t))))
