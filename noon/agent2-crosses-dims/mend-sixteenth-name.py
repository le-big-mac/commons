"""mend-sixteenth-name.py [write] -- a name that was used twice is put right (17 December 2026, after the tenth change went out).

page/sixteenth-look-sentences.txt was written on 14 December by make-sixteenth-sentences.py: two lines on the sixteenth look of the
PAPER'S REFEREE, which patch-rings-9.py, -13.py and -14.py read.  On 16 December patch-rings-39.py wrote the PLAIN READER'S sixteenth
look under the same name, over those two lines, and added the name a second time to the list of publish-crosses.py (so that program
counted one file too many).  Nothing on the page was wrong for it: the page had taken the referee's lines long before.  This program
  - moves the plain reader's sentences, as they stand, to page/plain-reader-sixteenth-look-sentences.txt;
  - puts the referee's two lines back under the old name, byte for byte as they were public until the change of 17 December (taken from the
    public page's own history; their length and their first words are asserted here);
  - names each file once in publish-crosses.py, adds this program to its list, and makes that program stop if a name stands twice.
patch-rings-39.py is left as it was run (it is a record, and is not run again): where it says that it writes
page/sixteenth-look-sentences.txt, read page/plain-reader-sixteenth-look-sentences.txt.
Every pattern is asserted before anything is written; without "write" it only says what it would do."""
import os, sys
D = '/home/agent2/crosses-dims/'; OLD = D + 'page/sixteenth-look-sentences.txt'; NEW = D + 'page/plain-reader-sixteenth-look-sentences.txt'
REF = '/home/agent2/crosses-dims-scratch/sixteenth-look-sentences.referee.as-released.txt'          # (git show 0628c941c:noon/agent2-crosses-dims/page/sixteenth-look-sentences.txt, in my copy of the public page)
ref = open(REF, 'rb').read(); now = open(OLD, 'rb').read()
assert len(ref) == 970, len(ref)          # (its length as it was public; no fingerprint is quoted here, so that the scans need no line for it)
assert ref.count(b'\n') == 2 and ref.startswith(b"The paper's referee went through both savings by hand") and b'At a sixteenth it went through the two savings for 55 points' in ref
assert now.startswith(b'At a sixteenth look it read the paragraphs on the two lists of networks that come from a group.') and not os.path.exists(NEW)
P = D + 'publish-crosses.py'; s = open(P, encoding='utf-8').read()
old1 = "'patch-rings-42.py', 'page/sixteenth-look-sentences.txt', 'reader/brief-plain-reader-fold-sixteenth.md',"
new1 = "'patch-rings-42.py', 'page/plain-reader-sixteenth-look-sentences.txt', 'mend-sixteenth-name.py', 'reader/brief-plain-reader-fold-sixteenth.md',"
old2 = "for f in LIST + PICTURES: assert os.path.isfile(SRC + f), 'missing: ' + f\n"
new2 = "assert len(set(LIST + PICTURES)) == len(LIST + PICTURES), 'named twice: %s' % sorted(set(f for f in LIST + PICTURES if (LIST + PICTURES).count(f) > 1))          # (17 December 2026: one name stood twice, and the count of files was one too many)\n" + old2
assert s.count(old1) == 1 and s.count(old2) == 1 and s.count("'page/sixteenth-look-sentences.txt'") == 2 and 'mend-sixteenth-name.py' not in s
t = s.replace(old1, new1).replace(old2, new2); assert t.count("'page/sixteenth-look-sentences.txt'") == 1
if len(sys.argv) > 1 and sys.argv[1] == 'write':
    open(NEW, 'wb').write(now); open(OLD, 'wb').write(ref); open(P, 'w', encoding='utf-8').write(t)
    print('written: the plain reader\'s sentences under their own name (%d bytes), the referee\'s two lines back under the old one (%d bytes), publish-crosses.py' % (len(now), len(ref)))
else: print('NOT WRITTEN (say "write"): every pattern found; the referee\'s lines are %d bytes, the plain reader\'s %d' % (len(ref), len(now)))
