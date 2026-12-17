"""patch-rings-43b.py [write] : ONE EXPECTATION OF THE PAGE'S TEST that patch-rings-43.py had not reached (17 December 2026).
The test holds the whole run of sentences on the plain reader's looks, from the sixth to "Nobody has read the fold since.", as
one string; patch-rings-43.py put the sentences on the seventeenth and eighteenth looks into the fold and not into that
string, and the home build's page test failed at that one assertion (111 assertions, 1 failed).  Here the sentences go into the
string, read from page/plain-reader-later-looks-sentences.txt with the numbers as the test's N.
The pattern is asserted first; the file is written only with "write"."""
import re, sys
D = '/home/agent2/crosses-dims/'; P = D + 'page/shot-crosses.js'; js = open(P, encoding='utf-8').read()
LOOKS = open(D + 'page/plain-reader-later-looks-sentences.txt', encoding='utf-8').read().strip(); assert "'" not in LOOKS and '\\' not in LOOKS and set(re.findall(r'@@N:(\w+)@@', LOOKS)) == {'NB168', 'NB12LOW'}
JS = re.sub(r'@@N:(\w+)@@', lambda m: "' + N." + m.group(1) + " + '", LOOKS)
OLD = "These and a dozen smaller things are mended. The two lists were each searched a second time by one more fresh copy of the same AI (neither the referee nor this reader), which then read Noon’s write-up of the search and had the sentences changed that it would not sign. Nobody has read the fold since.')"
NEW = OLD.replace("These and a dozen smaller things are mended. The two lists", "These and a dozen smaller things are mended. " + JS + " The two lists")
assert js.count(OLD) == 1 and NEW != OLD and js.count(JS) == 0
print('[IN PLACE OF] ' + OLD + '\n[NOW] ' + NEW)
if len(sys.argv) > 1 and sys.argv[1] == 'write':
    open(P, 'w', encoding='utf-8').write(js.replace(OLD, NEW)); print('written')
