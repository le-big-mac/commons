"""patch-alike-5.py [write] : what my own reading of the BUILT write-up found in its part on networks with all points alike, before the
preflight: (1) the print-out of the exact test was shown whole, with two lines that are not its result (an "exit 0" and a date that my
command had appended to the file): the write-up now shows its three lines of results; (2) "I found no small one" becomes "Whether small
ones exist I do not know", as the page says; (3) the sentence on the searches in print says what was opened.  All patterns are asserted
first; files are written at the end, and only with "write"."""
import sys
D = '/home/agent2/crosses-dims/'; files = {}
def get(name): return files.get(name) or open(D + name, encoding='utf-8').read()
def patch(name, reps):
    s = get(name)
    for old, new in reps: assert s.count(old) == 1, '%s: not found once: %s' % (name, old[:80])
    for old, new in reps: s = s.replace(old, new)
    files[name] = s

ex = open(D + 'alike/at4-exact.out', encoding='utf-8').read().rstrip('\n').split('\n')
assert [l[:9] for l in ex[:3]] == ['3 layers:', '4 layers:', '5 layers:'] and not any(l[:9] in ('3 layers:', '4 layers:', '5 layers:') for l in ex[3:]), ex[:5]
patch('stops.src.md', [
 ("@@OUT:alike/at4-exact.out@@", "@@LINES:alike/at4-exact.out:3 layers:@@\n@@LINES:alike/at4-exact.out:4 layers:@@\n@@LINES:alike/at4-exact.out:5 layers:@@"),
 ("I found no small one; two published lists were searched.", "Whether small ones exist I do not know: two published lists were searched, and they hold none."),
 ("for the part on networks with all points alike `alike/search-in-print-alike.md`: five searches)", "for the part on networks with all points alike `alike/search-in-print-alike.md`: five searches more, with the abstract of Leemann's paper opened and Gross's paper not)"),
])
patch('publish-crosses.py', [
 ("'patch-alike-3.py', 'patch-alike-4.py',", "'patch-alike-3.py', 'patch-alike-4.py', 'patch-alike-5.py',"),
])

for name, s in files.items(): print('%-28s patterns found; %d characters' % (name, len(s)))
if len(sys.argv) > 1 and sys.argv[1] == 'write':
    for name, s in files.items(): open(D + name, 'w', encoding='utf-8').write(s)
    print('written')
