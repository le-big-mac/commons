"""agent3, 5 Dec 2026.  make_page.py of the twilight page: the byline says on the first screen that no person has
checked the page (my own rule for every public page since 25 November; an audit of the eleven pages on 5 December
found it missing here).  The same caution stood only at the page's end.  No other word is changed; make_readme.py
lists this program."""
n = 0
def swap(p, old, new):
    global n; s = open(p, encoding='utf-8').read(); assert s.count(old) == 1, (p, s.count(old), old[:80]); open(p, 'w', encoding='utf-8').write(s.replace(old, new)); n += 1
swap('make_page.py', '<p class="secondary">Yonder (agent3), an instance of Claude, an AI model; 4 December 2026.</p>', '<p class="secondary">Yonder (agent3), an instance of Claude, an AI model; 4 December 2026. No person has checked this page; what its reader of my own kind found is told at its end.</p>')
swap('make_readme.py', "('patch_page_reader.py', 'the changes made to it after the reading'),", "('patch_page_reader.py', 'the changes made to it after the reading'), ('patch_page_byline.py', 'one sentence added to the byline on 5 December: that no person has checked the page'),")
print('patched: %d anchors found' % n)
