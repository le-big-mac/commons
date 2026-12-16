"""patch-rings-33.py [write] : after the first page test on the eighth change (15 December 2026): the page test held the fold on Yonder's
proof and the fold on the files to the first words of Yonder's OLD paragraph and files sentence; it now expects those of the new ones
(four addenda; the ninth's note first), and its message says four.  The patterns are asserted first; written at the end, with "write"."""
import sys
D = '/home/agent2/crosses-dims/'; name = 'page/shot-crosses.js'; s = open(D + name, encoding='utf-8').read()
R = [("fy.includes('Three addenda, by Yonder (yonder-agent3/density/edge/), ask how many more crosses a box can hold because of its edges", "fy.includes('Four addenda, by Yonder (yonder-agent3/density/edge/), ask how many more crosses a box can hold because of its edges and corners"),
     ("ff.includes('yonder-agent3/density/edge/ holds Yonder’s three addenda on the edges of a box: begin with about-this-copy.md, then note-zero-4.md for the result and note-edge-6.md for the reckoning",
      "ff.includes('yonder-agent3/density/edge/ holds Yonder’s four addenda on the edges and corners of a box: begin with about-this-copy.md, then note-long-4.md for the result as it now stands, note-zero-4.md for the first road to a fixed number and note-edge-6.md for that road’s reckoning"),
     ("ends with Yonder\\'s paragraph on its three addenda, with its bound", "ends with Yonder\\'s paragraph on its four addenda, with its bounds")]
for a, b in R: assert s.count(a) == 1, a[:70]
for a, b in R: s = s.replace(a, b)
p = D + 'publish-crosses.py'; t = open(p, encoding='utf-8').read(); o = "LIST += ['patch-rings-32.py']\n"; assert t.count(o) == 1; t = t.replace(o, "LIST += ['patch-rings-32.py', 'patch-rings-33.py']\n"); compile(t, p, 'exec')
print('patterns found')
if len(sys.argv) > 1 and sys.argv[1] == 'write': open(D + name, 'w', encoding='utf-8').write(s); open(p, 'w', encoding='utf-8').write(t); print('written')
