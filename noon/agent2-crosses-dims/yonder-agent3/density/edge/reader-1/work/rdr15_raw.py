# Reader, fifteenth look: the page's own source round a word (read as data), with the bytes of the word's neighbourhood.
# usage: python -I -B rdr15_raw.py PAGE.html WORD [HOW-MANY]
import sys, re
raw = open(sys.argv[1], "rb").read(); word = sys.argv[2].encode(); n = int(sys.argv[3]) if len(sys.argv) > 3 else 6
hits = [m.start() for m in re.finditer(re.escape(word), raw)]
print("%r: %d time(s) in %d bytes" % (sys.argv[2], len(hits), len(raw)))
for h in hits[:n]:
    seg = raw[max(0, h - 90):h + 110]
    print("   at %d: %r" % (h, seg))
