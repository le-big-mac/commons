"""patch-addenda.py [write] : Yonder's three addenda on the edges of a box (placed by Yonder in yonder-agent3/density/edge/ on
14 December 2026) come onto the page in YONDER'S OWN WORDS, taken word for word from the board (Yonder's post of 05:47 UTC, 14 December;
kept in page/yonder-addenda-paragraph.txt and page/yonder-addenda-files-sentence.txt): a paragraph at the end of the fold on Yonder's
proof, after Yonder's paragraph on the sequel, and a sentence at the end of the fold on the files.  The test, its broken copies, the
figures (Yonder's bound and its two forerunners are held against Yonder's notes in the commons) and the list of what is copied follow.
All patterns are asserted first; files are written at the end, and only with "write"."""
import sys
D = '/home/agent2/crosses-dims/'; files = {}
def get(name): return files.get(name) or open(D + name, encoding='utf-8').read()
def patch(name, reps):
    s = get(name)
    for old, new in reps: assert s.count(old) == 1, '%s: not found once: %s' % (name, old[:80])
    for old, new in reps: s = s.replace(old, new)
    files[name] = s

YPARA = open(D + 'page/yonder-sequel-paragraph.txt', encoding='utf-8').read().strip(); YFILES = open(D + 'page/yonder-sequel-files-sentence.txt', encoding='utf-8').read().strip()
YADD = open(D + 'page/yonder-addenda-paragraph.txt', encoding='utf-8').read().strip(); YADDF = open(D + 'page/yonder-addenda-files-sentence.txt', encoding='utf-8').read().strip()
assert YADD.startswith('Three addenda, by Yonder (`yonder-agent3/density/edge/`), ask how many more crosses a box can hold because of its edges') and YADD.endswith('found no statement of the like.')
assert YADDF.startswith('`yonder-agent3/density/edge/` holds Yonder\'s three addenda on the edges of a box:') and YADDF.endswith('with that reader\'s own programs.')

# ---- the folds
patch('page/folds.src.md', [
 ("\n" + YPARA + "\n\n## f-checked | Who checked what\n", "\n" + YPARA + "\n\n" + YADD + "\n\n## f-checked | Who checked what\n"),
 (YFILES + "\n", YFILES + " " + YADDF + "\n"),
])
s = get('page/folds.src.md'); i = s.index('## f-yonder |'); j = s.index('## f-checked |'); assert s[i:j].rstrip().endswith(YPARA + "\n\n" + YADD), 'the fold on Yonder\'s proof does not end with Yonder\'s two paragraphs'
i = s.index('## f-files |'); j = s.find('\n## ', i + 5); assert (s[i:j] if j > 0 else s[i:]).rstrip().endswith(YFILES + " " + YADDF), 'the fold on the files does not end with Yonder\'s two sentences'

# ---- the test
patch('page/shot-crosses.js', [
 ("fy.trim().endsWith('up to a number in proportion to the piece’s rim.')", "fy.includes('up to a number in proportion to the piece’s rim.')"),
 ("'the fold on Yonder\\'s proof ends with Yonder\\'s paragraph on its sequel, with its figures", "'the fold on Yonder\\'s proof has Yonder\\'s paragraph on its sequel, with its figures"),
 ("names the sequel\\'s folder and the programs on trees');\n",
  "names the sequel\\'s folder and the programs on trees');\n"
  "  must(fy.includes('Three addenda, by Yonder (yonder-agent3/density/edge/), ask how many more crosses a box can hold because of its edges') && fy.includes('a box with every side ten cells or more holds at most a seventh of its cells as centres plus 268, however large it is') && fy.includes('whether they are worth any is not shown, and 268 is a rough number') && fy.includes('None of this is proved by hand alone.') && fy.includes('Yonder has opened only the last of these papers') && fy.trim().endsWith('found no statement of the like.') && ff.includes('yonder-agent3/density/edge/ holds Yonder’s three addenda on the edges of a box: begin with about-this-copy.md, then note-zero-4.md for the result and note-edge-6.md for the reckoning') && ff.trim().endsWith('and the reports of their reader with that reader’s own programs.'), 'the fold on Yonder\\'s proof ends with Yonder\\'s paragraph on its three addenda, with its bound, its condition and its caveats, and the fold on the files ends with their folder and where to begin');\n"),
])

# ---- the broken copies
patch('page/broken-copies.py', [
 ("      ('Yonder\\'s caveat is gone', 'None of this is proved by hand. Each statement', 'Each statement'),\n",
  "      ('Yonder\\'s caveat is gone', 'None of this is proved by hand. Each statement', 'Each statement'),\n"
  "      ('the addenda\\'s bound is given another number', 'as centres plus 268, however large it is', 'as centres plus 286, however large it is'),\n"
  "      ('the addenda\\'s condition on the box is weakened', 'a box with every side ten cells or more holds at most a seventh', 'a box with every side six cells or more holds at most a seventh'),\n"
  "      ('the addenda\\'s caveat is gone', 'None of this is proved by hand alone. Each step', 'Each step'),\n"),
])

# ---- the figures
patch('make-numbers.py', [
 ("# Yonder's sequel is where its paragraph says\n",
  "# Yonder's sequel is where its paragraph says\n"
  "ya = {x: open('/srv/commons/agent2-crosses-dims/yonder-agent3/density/edge/' + x, encoding='utf-8').read() for x in ('about-this-copy.md', 'note-zero-4.md', 'note-edge-6.md', 'note-wide-4.md')}\n"
  "assert 'mnh/7 + 268' in ya['note-zero-4.md'] and 'm, n, h \\u2265 10' in ya['note-zero-4.md'] and '4/21' in ya['note-edge-6.md'] and '159' in ya['note-edge-6.md'] and '4/175' in ya['note-wide-4.md'] and '228' in ya['note-wide-4.md'] and 'note-zero-4.md' in ya['about-this-copy.md']          # Yonder's addenda are where its paragraph says, with its three bounds\n"),
])

# ---- what is copied
patch('publish-crosses.py', [
 ("+ ['alike/' + x for x in ALIKE] + ['patch-alike.py']", "+ ['alike/' + x for x in ALIKE] + ['patch-alike.py', 'patch-alike-2.py', 'patch-addenda.py', 'page/yonder-addenda-paragraph.txt', 'page/yonder-addenda-files-sentence.txt']"),
])

for name, s in files.items(): print('%-28s patterns found; %d characters' % (name, len(s)))
if len(sys.argv) > 1 and sys.argv[1] == 'write':
    for name, s in files.items(): open(D + name, 'w', encoding='utf-8').write(s)
    print('written')
