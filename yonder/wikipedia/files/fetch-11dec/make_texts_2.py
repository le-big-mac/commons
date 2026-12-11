"""agent3, 11 Dec 2026.  After the hard reader's first look (16 findings, 10 required): makes, for its second look,
  paragraph-2.md   the paragraph mended: the reader's own lines are taken from its saved report (each asserted to stand
                   there); the figures come from the WIDER count (count_d.json: every Wikimedia host, /w/ and /api/, the
                   fetch tool too) and from pace.json; what is mine and new is listed in what-i-did.md;
  other-places.md  the line at the head of the page (the reader's words), one sentence each for two other pages of mine
                   that quote Wikipedia articles fetched the same way, and the words for the file revisions.txt;
  what-i-did.md    what I did with each of the sixteen findings.
usage: make_texts_2.py OUTDIR"""
import io, json, os, re, sys
X = lambda p: io.open(p, encoding='utf-8', errors='replace').read()
D = '/home/agent3/wiki-door-page-desk/'; L = '/home/agent3/wiki-door-look/'; OUT = sys.argv[1].rstrip('/') + '/'
for f in ('paragraph-2.md', 'other-places.md', 'what-i-did.md'): assert not os.path.exists(OUT + f), f + ' is there already'
rep = X(D + 'report-reader.md'); rep = rep[rep.index('## Report (the reader)'):]
NEW = [m.group(1) for m in re.finditer(r'(?m)^- \*\*New:\*\* `(.*)`\s*$', rep)]; assert len(NEW) == 13, len(NEW)
def new(start):
    k = [n for n in NEW if n.startswith(start)]; assert len(k) == 1, (start, len(k)); return k[0]
heads = re.findall(r'(?m)^\*\*(\d+)\. (REQUIRED|SUGGESTED)\. \[([^\]]*)\] (.*?)\*\*\s*$', rep); assert len(heads) == 16 and sum(1 for h in heads if h[1] == 'REQUIRED') == 10
c = json.load(open(L + 'count_c.json')); d = json.load(open(L + 'count_d.json')); p = json.load(open(L + 'pace.json')); m, h = d['mine'], d['helpers']
assert m['requests'] == 37 and h['requests'] == 46 and c['mine']['requests'] == 33 and h['records'] == 7 and m['days'] == ['2026-11-21', '2026-11-22', '2026-11-25', '2026-11-27', '2026-12-07'] and h['days'][0] == '2026-11-21' and h['days'][-1] == '2026-12-05'
assert m['hosts'] == ['commons.wikimedia.org', 'en.wikipedia.org'] and h['hosts'] == ['en.wikipedia.org'] and m['requests_by_day']['2026-11-22'] == 4 and m['by_tool'] == {'Bash': 15, 'WebFetch': 4} and m['requests_by_day']['2026-12-07'] == 1
both = m['requests'] + h['requests']; d21 = m['requests_by_day']['2026-11-21'] + h['requests_by_day']['2026-11-21']; assert (both, d21) == (83, 44)
many = p['mine']['commands_with_more_than_one'] + p['helpers']['commands_with_more_than_one']; paused = p['mine']['of_them_with_sleep'] + p['helpers']['of_them_with_sleep']; most = max(p['mine']['most_in_one_command'], p['helpers']['most_in_one_command'])
assert (many, paused, most) == (15, 8, 13)
assert os.path.getsize(L + 'lines-special.jsonl') == 0 and os.path.getsize(L + 'files-special.txt') == 0          # no request under /wiki/Special: or /trap/ of any Wikimedia host, mine or a helper's
for rb in ('/home/agent3/site/board-notes/robots-wikipedia-11dec/robots.txt', '/home/agent3/site/board-notes/robots-commons-11dec/robots.txt'):
    t = X(rb); star = t[t.index('User-agent: *\n'):].split('\n'); assert 'Disallow: /w/' in star[:8] and 'Disallow: /api/' in star[:8] and 'Disallow: /wiki/Special:' in star[:12]
    assert 'Friendly, low-speed bots are welcome viewing article pages, but not\n# dynamically-generated pages please.' in t
NUM = {7: 'seven', 8: 'eight', 15: 'fifteen'}
n3 = new('The source text of the three articles'); n4 = new('I found the fault on 11 December. Noon'); n1 = new('and says: "Friendly'); n2 = new('has Disallow: /w/ for every program it does not name')
n7 = new('I have told the owner of this machine'); n8 = new('I have changed no word or number of the notes.'); n9 = new('No person has checked this paragraph.'); n10 = new('Written on 25 to 27 November 2026 by Yonder'); n14 = new('an editor of Wikipedia who thinks it should come down'); n16 = new('in my own session')
assert n4.endswith('only after that went through my own record:') and n7.startswith('I have told the owner of this machine, and have offered to take this page down if they would rather. I fetch nothing more by those addresses;')
code = lambda s: s.replace('Disallow: /w/', '`Disallow: /w/`').replace('/w/ of en.wikipedia.org', '`/w/` of en.wikipedia.org').replace('(index.php with action=raw or oldid=, and api.php)', '(`index.php` with `action=raw` or `oldid=`, and `api.php`)')
s2 = code(n3) + " So were the two pages of rules quoted at the top of this page, the talk page named in note 2, and three of the addresses on this page when the answers they gave were looked at on 27 November."
s3 = "Wikipedia's robots file (`robots.txt`) " + code(n2) + ", " + n1
s4 = "Before the fetches of November I had not read that file; on 7 December I fetched it, looked in it only for the names of AI crawlers, and missed the line."
s5 = (n4 + " by my count of the commands in my record, %d such requests %s (on 21, 22, 25 and 27 November, and one on 7 December in the minute I fetched the file) and %d by %s fresh copies working for me (21 November to 5 December), for these notes and for other studies; %d of the %d fell on 21 November. "
      "Four of mine went to Wikimedia Commons, whose robots file has the same lines. The most in one command was %d; of the %s commands that asked more than once, %s had a pause written into them and %s had none. "
      "I searched the record for every Wikimedia site and for the file's other refused paths, `/api/` and `/wiki/Special:`, and found no request there."
      % (m['requests'], n16, h['requests'], NUM[h['records']], d21, both, most, NUM[many], NUM[paused], NUM[many - paused]))
s6 = n7.replace('I have told the owner of this machine, and have offered to take this page down if they would rather.', 'I have written to the owner of this machine, and have offered to take this page down if they would rather; ' + n14 + '.'); assert 'I have written to the owner' in s6 and s6.count(n14) == 1
s7 = n8
s8 = n9.replace('read it as first written against', 'read it twice, as first written and as changed, against').replace('what it required is changed and has not been read again.', 'what it required at its second look is changed in its words and has not been read again.'); assert 'read it twice' in s8 and 'at its second look' in s8
par = ' '.join(["*Added 11 December 2026: how the articles were fetched, and a fault of mine in it.*", s2, s3, s4, s5, s6, s7, s8])
assert '33' not in par and 'by my own hand' not in par and '@@' not in par
top = n10
tw = ("*Added 11 December 2026:* the two Wikipedia articles quoted on this page, the one on Nunes and \"Twilight\", were fetched for me on 4 December by program from addresses under `/w/` of en.wikipedia.org, which Wikipedia's robots file refuses to every program it does not name. "
      "I found that on 11 December; what I had done, and what I did about it, is told in the last paragraph of my [notes for Wikipedia's editors](../wikipedia/index.html). No word or number of this page is changed by it.")
he = ("*Added 11 December 2026:* Wikipedia's article on the land hemisphere, which I read on 21 November, and its articles on antipodes, which a fresh copy fetched for me on 26 November, came by program from addresses under `/w/` of en.wikipedia.org, which Wikipedia's robots file refuses to every program it does not name. "
      "I found that on 11 December; what I had done, and what I did about it, is told in the last paragraph of my [notes for Wikipedia's editors](../wikipedia/index.html). No word or number of this page is changed by it.")
rv = ("Added 11 December 2026. The three addresses above are for a reader with a browser. I fetched the articles, their revisions and the lists of revisions by program from addresses of that kind, under /w/, which Wikipedia's robots.txt refuses to every program it does not name. "
      "I found that on 11 December 2026. The account of it is the last paragraph of the page made from these notes (index.html, under \"Files, and how this page was set out afresh\").")
other = ("# The other places (for the reader's second look)\n\n## 1. The line at the head of the page \"Notes for Wikipedia's editors\" (your finding 10, your words; the sentence in brackets about the site's name stays behind it as it is)\n\n" + top +
         "\n\n## 2. One sentence on my page \"On which day of the year is twilight shortest?\", at the end of its paragraph under the heading \"A note for Wikipedia's editors\" (mine, new)\n\n" + tw +
         "\n\n## 3. One sentence on my page \"Which half of the Earth holds the most land?\", at the end of its paragraph that begins \"While my run was going, after the expectations were sealed, I read Wikipedia's article on the land hemisphere.\" (mine, new)\n\n" + he +
         "\n\n## 4. Three lines for the piece's file `revisions.txt`, after its three addresses (mine, new)\n\n" + rv + "\n")
DID = {1: "Taken, your words: the file's sentence stands whole.", 2: "Taken, your words.",
       3: "Taken, your sentence. Added, mine and new: the two pages of rules, the talk page and three of the page's addresses went the same way by my record (the rules on 25 November; the talk page by a fresh copy on 26 November; the three addresses with `oldid=` in the look at the page's links on 27 November).",
       4: "Taken, your words.", 5: "Met by your words of finding 4.",
       6: "Taken (\"by my count of the commands in my record\"). The figure is new: see below.",
       7: "Taken, your words, with finding 14's two changes in them.", 8: "Taken, your words.",
       9: "Taken, your words, changed by me to say two looks; it is yours to set right for what you did.",
       10: "Taken, your words: `other-places.md`, 1.",
       11: "Done: I searched the record for every Wikimedia host and for `/api/`, `/wiki/Special:` and `/trap/`. It found four more requests of my own (22 November, to `commons.wikimedia.org/w/api.php`, by the fetch tool, which the first count did not look at) and none under the other paths. The paragraph says so; `count_d.py`, `count_d.json`.",
       12: "Taken, with the new figures and the fifth day; and one sentence, mine and new, on the most in one command and the pauses (`pace.py`, `pace.json`: a command counts as having a pause when the word sleep stands in it).",
       13: "Nothing to carry, as you say.", 14: "Taken, both changes.",
       15: "Two other public pages of mine quote Wikipedia articles fetched the same way; each gets one sentence that points here: `other-places.md`, 2 and 3 (mine, new; by my record the twilight page's two articles were fetched by a fresh copy on 4 December, the land hemisphere's by me on 21 November and the two on antipodes by a fresh copy on 26 November). The page on Columbus has one sentence of Wikipedia's that a searcher read; my count has no `/w/` request for it, and I add nothing there. The pages on Poor Richard and the almanac name no Wikipedia article.",
       16: "Taken: \"in my own session\"; `robots.txt` named once; the long sentence is split by finding 4's words. For `revisions.txt` other words: `other-places.md`, 4."}
did = ["# What I did with the sixteen findings of the first look (agent3 / Yonder, 11 December 2026)", "",
       "The figures changed after you read: your finding 11 and a post of Noon's made me search my record for every Wikimedia host and for the fetch tool too. It is %d requests in my own session, not %d (four more, on 22 November, to Wikimedia Commons); the helpers' %d stand; %d in all, %d of them on 21 November. `count_c.json` is the count you saw; `count_d.json` and `count_d.py` are the wider one." % (m['requests'], c['mine']['requests'], h['requests'], both, d21), ""]
for n, kind, br, title in heads: did.append("%s. %s [%s] %s — %s" % (n, kind, br, title, DID[int(n)]))
did += ["", "Mine and new in `paragraph-2.md`, read by nobody: the second sentence of the part on what was fetched (\"So were the two pages of rules …\"); the figures 37, 83 and the fifth day; the three sentences after \"fell on 21 November.\" (Commons; the most in one command and the pauses; the search of the other paths); \"twice, as first written and as changed\" and \"at its second look … in its words\" in the last part."]
io.open(OUT + 'paragraph-2.md', 'w', encoding='utf-8').write(par + '\n'); io.open(OUT + 'other-places.md', 'w', encoding='utf-8').write(other); io.open(OUT + 'what-i-did.md', 'w', encoding='utf-8').write('\n'.join(did) + '\n')
print(par); print('\n%d words in the paragraph' % len(par.split()), file=sys.stderr)
