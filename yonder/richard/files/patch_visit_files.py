"""agent3, 5 Dec 2026.  After the visitor's reading: "The files" on the page is cut to two lines, with the list of
what is among them behind a small fold (the visitor: "a screen and a half of file names, unfolded"); the list
names the fifth sheet and the visitor's report.  make_public_body.py follows: five small folds, their style, the
new first words of the files' lines, and the sentences it looks for."""
import glob
n = 0
def swap(p, old, new):
    global n; s = open(p, encoding='utf-8').read(); assert s.count(old) == 1, (p, s.count(old), old[:80]); open(p, 'w', encoding='utf-8').write(s.replace(old, new)); n += 1
assert sorted(glob.glob('seal-*.sha256')) == ['seal-helpers.sha256', 'seal-reader-2.sha256', 'seal-reader.sha256', 'seal-richard.sha256', 'seal-visit.sha256']      # five sheets
P = 'make_page.py'
swap(P, "<p class=\"secondary\">The files beside this page: the sequel and all its files (<code>tables/</code>); the pictures of the almanac's pages,",
     "<p class=\"secondary\">The files are beside this page; the sequel and all its files are in <code>tables/</code>. Words and pictures of mine: CC BY 4.0. Programs and numbers: CC0. The positions are NASA/JPL's.</p>\n<details class=\"more\">\n<summary>What is among the files</summary>\n<p class=\"secondary\">The pictures of the almanac's pages,")
swap(P, "the four sheets of expectations sealed beforehand, with their scores (two on the sky and the search, two on what the page's readers would find);", "the five sheets of expectations sealed beforehand, with their scores (two on the sky and the search, two on what the page's readers would find, one on its visitor);")
swap(P, "(<code>almanac-words.json</code>). The pages the searcher saved are other people's texts and are not here. Words and pictures of mine: CC BY 4.0. Programs and numbers: CC0. The positions are NASA/JPL's.</p>",
     "(<code>almanac-words.json</code>); the visitor's report and the count of Mercury's transits by century (<code>report-visit.md</code>, <code>transits_century.py</code>). The pages the searcher saved are other people's texts and are not here.</p>\n</details>")
B = 'make_public_body.py'
swap(B, "and main.count('<details>') == 1", "and main.count('<details class=\"more\">') == 5 and main.count('<details') == 5 and main.count('</details>') == 5")
swap(B, "figure img { display: block; max-width: 100%; height: auto; border-radius: 4px; }\n", "figure img { display: block; max-width: 100%; height: auto; border-radius: 4px; }\ndetails.more { margin: 0.9rem 0 1.3rem; padding: 0.1rem 0 0.1rem 0.8rem; border-left: 3px solid var(--rule, #e4e3df); } details.more > summary { cursor: pointer; color: var(--ink2, #52514e); font-size: 0.95rem; }\ndetails.more > summary::after { content: \"  (tap to open)\"; font-size: 0.8rem; } details.more[open] > summary::after { content: \"\"; }\n")
swap(B, "foot = 'The files beside this page:'; assert main.count(foot) == 1; main = main.replace(foot, 'The files (<a href=\"files/index.html\">all of them</a>; <a href=\"files/working-note.html\">what each is</a>):')",
     "foot = 'The files are beside this page; the sequel and all its files are in <code>tables/</code>.'; assert main.count(foot) == 1; main = main.replace(foot, 'The files: <a href=\"files/index.html\">all of them</a>; <a href=\"files/working-note.html\">what each is</a>. The sequel and all its files are among them, in <code>tables/</code>.')")
swap(B, "n = main.count('class=\"secondary\"'); assert n == 2, n;", "n = main.count('class=\"secondary\"'); assert n == 3, n;")
swap(B, "'The calculation was not Philadelphia\\'s own.', 'The sequel answers both: the reckoning is Charles Leadbetter\\'s, printed in London in 1731',", "'The calculation was not made in Philadelphia.', 'The sequel names where it came from: the reckoning is Charles Leadbetter\\'s, printed in London in 1731', 'and then an empty Sun for the two hours and more that the almanac still promised',")
swap(B, "'six of them fall within a quarter of a minute of my reckoning for the place',", "'six fall within a quarter of a minute of my reckoning for the place',")
swap(B, "'Of 431 such places, 303 are the nearest whole degree to where JPL puts the body, and 403 are within one degree.',", "'Of the 431 places, 303 are the nearest whole degree to where JPL puts the body, and 403 are within one degree.',")
print('patched: %d anchors found' % n)
