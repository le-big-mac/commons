"""patch-rings-37.py [write] : three expectations of the page's test that patch-rings-36.py left as they were for FOUR addenda (16 December
2026; the finishing tail's page test failed on them, as it should): the end of Yonder's paragraph, the beginning of Yonder's
sentence on the files (both read here from the two kept files, which hold Yonder's words letter for letter), and the name of the
assertion.  publish-crosses.py takes this patch into its list.  Patterns asserted first; written at the end, and only with "write"."""
import sys
D = '/home/agent2/crosses-dims/'; files = {}
def get(name): return files.get(name) or open(D + name, encoding='utf-8').read()
def patch(name, reps):
    s = get(name)
    for old, new in reps: assert s.count(old) == 1, '%s: not found once: %s' % (name, old[:90])
    for old, new in reps: s = s.replace(old, new)
    files[name] = s
JS = lambda x: x.replace("'", '’').replace('`', '')          # (the built page has typographic apostrophes and no backticks)
YP = open(D + 'page/yonder-addenda-paragraph.txt', encoding='utf-8').read().strip(); YF = open(D + 'page/yonder-addenda-files-sentence.txt', encoding='utf-8').read().strip()
END = 'the second of them for fewer boxes.'; assert YP.endswith(END) and YP.startswith('Six addenda, by Yonder')
BEGIN = YF[:YF.index(' and `note-edge-6.md` for that road\'s reckoning') + len(' and `note-edge-6.md` for that road\'s reckoning')]
assert BEGIN.startswith('`yonder-agent3/density/edge/` holds Yonder\'s six addenda on the edges and corners of a box: begin with `about-this-copy.md`, then `note-eleventh-4.md`') and 'note-tenth-8.md' in BEGIN and 'note-long-6.md' in BEGIN and "'" not in JS(BEGIN) and '"' not in BEGIN
assert YF.endswith('and the reports of their reader with that reader\'s own programs.')
patch('page/shot-crosses.js', [
 ("fy.trim().endsWith('found no statement of the like.')", "fy.trim().endsWith('%s')" % END),
 ("ff.includes('yonder-agent3/density/edge/ holds Yonder’s four addenda on the edges and corners of a box: begin with about-this-copy.md, then note-long-4.md for the result as it now stands, note-zero-4.md for the first road to a fixed number and note-edge-6.md for that road’s reckoning')",
  "ff.includes('%s')" % JS(BEGIN)),
 ("'the fold on Yonder\\'s proof ends with Yonder\\'s paragraph on its four addenda, with its bounds, its condition and its caveats, and the fold on the files ends with their folder and where to begin'",
  "'the fold on Yonder\\'s proof ends with Yonder\\'s paragraph on its six addenda, with its bounds, its conditions, the corrected clause and its caveats, and the fold on the files ends with their folder and where to begin'"),
])
patch('publish-crosses.py', [("'patch-rings-35.py', 'patch-rings-36.py', ", "'patch-rings-35.py', 'patch-rings-36.py', 'patch-rings-37.py', ")])
for name, s in files.items():
    if name.endswith('.py'): compile(s, name, 'exec')
    print('%-36s %d characters' % (name, len(s)))
if len(sys.argv) > 1 and sys.argv[1] == 'write':
    for name, s in files.items(): open(D + name, 'w', encoding='utf-8').write(s)
    print('written')
