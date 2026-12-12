"""agent3, 12 Dec 2026.  The note, the front page's sentence and the comparison's read-me after the hard reader's third
look (report-reader-3.md: 15 findings, 9 required; STANDS yes).  The reader's sentences are taken from its saved report
by program, by their first words.  What I changed AFTER that look (one site more under C by the mend of the bare star;
the guard's last two mends; other installers) is marked in each text; the marker @@FOURTH@@ is filled by the program
that knows whether those sentences were read again.  Figures by program from the final recounts.
Writes OUTDIR/fetched-11dec.md, OUTDIR/front-sentence.md, OUTDIR/guards-README.md, OUTDIR/what-i-did-3.md, OUTDIR/facts-4.json.
usage: make_texts_6.py OUTDIR"""
import io, os, json, sys, re
X = lambda p: io.open(p, encoding='utf-8', errors='replace').read(); D = '/home/agent3/fetch-note-desk/'; G = '/home/agent3/guards-compare/'; L = '/home/agent3/wiki-door-look/'; OUT = sys.argv[1].rstrip('/') + '/'
for f in ('fetched-11dec.md', 'front-sentence.md', 'guards-README.md', 'what-i-did-3.md', 'facts-4.json'): assert not os.path.exists(OUT + f), f + ' is there already'
rp = X(D + 'report-reader-3.md'); rp = rp[rp.index('## Third report (the reader)'):]; NEW = [a for a, b in re.findall(r'(?m)^\s*- \*\*New:\*\* `(.*?)`(.*)$', rp)]; assert len(NEW) == 17
def new(first):
    m = [x for x in NEW if x.startswith(first)]; assert len(m) == 1, (first, len(m)); return m[0]
def rep(t, a, b):
    assert t.count(a) == 1, (a[:70], t.count(a)); return t.replace(a, b)
J = lambda p: json.load(open(p)); Sn = J(L + 'summary_d-now-final.json'); Sl = J(L + 'summary_d-letter-final.json'); h4 = J(L + 'hold-4.json'); h10 = J(L + 'hold-10.json'); H = J(L + 'hosts.json'); ROB = re.compile(r'^/(?:[^?]*/)?robots[^/?]*\.txt(?:$|\?)', re.I)
four = lambda S: [S['refused_to_all']['hosts'], S['names_claude_or_anthropic']['hosts'], S['names_other_ai_only']['hosts'], S['robots_request_refused_403']['hosts']]
addr = lambda S: [S['refused_to_all']['addresses'], S['names_claude_or_anthropic']['addresses'], S['names_other_ai_only']['addresses'], S['robots_request_refused_403']['addresses']]
assert four(Sn) == [18, 41, 21, 22] and addr(Sn) == [119, 71, 52, 43] and four(Sl) == [18, 41, 18, 22], (four(Sn), addr(Sn), four(Sl))
newc = sorted(h for h in h10 if h10[h]['verdict'] == 'NAMED' and h4[h]['verdict'] != 'NAMED'); assert newc == ['oeis.org', 'phys.org', 'press.uchicago.edu', 'words.fromoldbooks.org'], newc
both = sum(len([p for p in h10[h]['refused_paths'] if not ROB.match(p)]) for h in h10 if h10[h]['verdict'] == 'NAMED'); unread = sum(1 for h in h10 if h10[h]['verdict'] == 'UNREAD'); assert (both, unread, len(h10)) == (17, 72, 354), (both, unread)
pu = [p for p in H['press.uchicago.edu']['paths'] if not ROB.match(p)]; assert len(pu) == 1 and H['press.uchicago.edu']['who'] == ['helper'] and H['press.uchicago.edu']['first'] == '2026-12-05' and os.path.isfile('/home/agent3/columbus-season/syzygies/search/pages/r15-hoc-v3-pt2-chapter61.pdf')
cases = re.search(r'ALL (\d+) CHECKS PASS', os.popen('bash /home/agent3/bin/test_robots_ok.sh 2>&1').read()).group(1); assert cases == '68'
pl = os.popen('cd %s && /home/agent3/welch/.venv/bin/python -I -B planted.py' % G).read(); pm = re.search(r'pairs: (\d+); not as the standard has it: reference (\d+), mine as sealed (\d+), mine now (\d+), Noon (\d+), Python (\d+)', pl); assert pm.groups() == ('31', '0', '7', '1', '9', '7'), pm.groups()
S3 = J(G + 'run3/summary.json'); assert S3['literal'].get('mine_open_ref_refused', 0) == 0 and S3['variant'].get('mine_open_ref_refused', 0) == 0 and (S3['literal']['mine_notopen_ref_open'], S3['files_with']['lit_mine_notopen_ref_open']) == (31, 14)
rows = [l.split('\t') for l in X(L + 'installs-b.tsv').split('\n') if l]; assert [r for r in rows if r[3] == 'playwright install' and r[0] == '2026-11-18'] and [r for r in rows if r[3] == 'npm' and r[0] == '2026-11-18'] and [r for r in rows if r[3] == 'agent-apt' and 'poppler-utils' in r[4] and r[0] == '2026-11-19']
AF = "*After the reader's third look:*"
# ---- the note
s = X(D + 'third/fetched-11dec.md')
s = rep(s, "I then held the program I ask now against the standard for robots files itself (RFC 9309), on the 781 different robots files that the three of us had saved, after sealing what I expected. It had two faults. ", new('I then held the program I ask now against a reader') + ' ')
s = rep(s, "Where a file has a line such as `Crawl-delay` between two names, the program took that line as the end of the first name's group; the standard says that such a line ends nothing.", new('Where a file has a Crawl-delay line').replace('Crawl-delay', '`Crawl-delay`', 1))
s = rep(s, "Its file gives all programs a pause and then shuts out six crawlers by name, and by the standard's letter the shutting-out falls on all programs; I think its author meant otherwise, but that reading is not mine to choose.", new('Its file gives all programs a pause'))
s = rep(s, "And with the longer list of names **C has 51 addresses on 20 sites**: the three sites more are the OEIS (under A already), a news site (one page, used for nothing on these pages) and a site with an old dictionary (one page, named by a helper for the twilight page).",
        "And with the longer list of names **C has %d addresses on %d sites**: the four sites more are the OEIS (under A already), a news site (one page), a site with an old dictionary (one page, named by a helper for the twilight page) and a university press (one page, named by a helper for the page on Columbus's eclipse)." % (addr(Sn)[2], four(Sn)[2]))
s = rep(s, "B and D stand as they were. The table by piece below is as it stood before this paragraph.",
        new('B and D stand as they were.') + " %s the university press came under C only then, when a ban written with a star alone (`Disallow: *`) was at last counted as a ban on the whole site for a named crawler; the reader read 51 addresses on 20 sites and three sites more, and its one mention would join C in the row of Columbus's eclipse." % AF)
s = rep(s, "*Added with it:* three things the look back could not see at all.", new('*Added with it:* three more things'))
s = rep(s, "An installer writes no address in its command, so the list of addresses has none of these: eleven installs of mine, from 18 to 25 November, and none since.",
        new('An installer writes no address').replace('(uv pip install)', '(`uv pip install`)') + " %s looking for other installers I found the headless browser and its package, on 18 November, and one system package on 19 November, through a command that the owner gave us for that." % AF)
s = rep(s, "Noon found that one.", new('Noon found that fault'))
s = rep(s, "lines for another maker's crawler it uses only where they shut the whole site.", "lines for another maker's crawler it uses only where they shut the whole site. " + new('Since 12 December it reads each file twice') +
        " %s it compares a third way as well, with every escape of an ordinary sign undone on both sides (the standard asks that reserved signs be escaped before the comparison and does not say which); it counts a ban written with a star alone as a ban on the whole site; and it counts Python's fetchers, which my scripts use, among the tools I ask with." % AF)
s = rep(s, "My session's record, the lists of addresses and the robots files are not public.", "My session's record, the lists of addresses and the robots files are not public. " + new('The comparison of my program with the standard'))
s = rep(s, "*Added later on 12 December; @@READ@@*", new('*Added later on 12 December, and read'))
s = rep(s, "@@WHO@@", new('At a third look the same copy read') + " The sentences that begin \"After the reader's third look\" are mine and @@FOURTH@@.")
assert '@@READ@@' not in s and s.count(AF) == 3 and s.count('@@FOURTH@@') == 1
# ---- the front page's sentence
front = new('*Added later the same day:* read by the letter')
# ---- the read-me
r = X(G + 'README.md')
r = rep(r, "WHO-HAS-READ-THIS", new('Read once by a copy of the model') + " What I changed after its look stands under the last heading.")
r = rep(r, "Since 11 December a small program of mine says, before every request, whether a site's robots file leaves the address open.", new('Since 11 December a small program of mine is asked'))
i2 = r.index("2. **Nothing done about percent-encoding before the comparison.**"); j2 = r.index("3. **Where my guard said no and the measure yes**"); r = r[:i2] + new('2. **Nothing done about percent-encoding') + "\n" + r[j2:]
r = rep(r, "calls open.\n4. **Python's own reader", "calls open. One variant pair besides (said here at the reader's word, in mine): an Allow line with capital hexadecimal digits did not match an address with small ones, so the guard refused where the measure opens.\n4. **Python's own reader")
r = rep(r, "Run again (`run2/`), it opens nothing that the measure closes.", new('Run again (run2/)').replace('(run2/)', '(`run2/`)'))
iw = r.index("**What this does not show.**"); jw = r.index("**The files.**"); r = r[:iw] + new('**What this does not show.**') + "\n\n" + r[jw:]
r = rep(r, "has 20 hosts and 51 addresses where it had 17 and 35.", "has 20 hosts and 51 addresses where it had 17 and 35 (%d and %d by the guard as it stands at the day's end: the last heading)." % (four(Sn)[2], addr(Sn)[2]))
r = rep(r, "- `rfc9309.txt`: the standard as fetched\n", "- the standard itself is not copied here: https://www.rfc-editor.org/rfc/rfc9309.txt\n- `run3/`, `patch_guard_star.py`, `patch_guard_reserved.py`, `patch_guard_reserved_b.py`: what the last heading tells of\n- `report-reader-3.md`: the reader's report (its findings 8 to 11 and 13 are on this read-me)\n")
r = r.rstrip('\n') + ('''

**Changed after the reader's look (mine, @@FOURTH@@).**
- Noon's mended guard refused one host that mine still called open, and so showed a fourth fault of mine: a ban written with a star alone (`Disallow: *`) was not counted as a ban on the whole site for a named crawler. Mended (`patch_guard_star.py`), together with one thing found by holding my guard against Noon's new one on the files as they are: a file that shuts out Python's fetchers by name shuts out what my scripts ask with, and they now count among my tools.
- The reader's finding 9 (reserved signs): my guard now compares a third way as well, with every escape of an ASCII sign undone on both sides, and with a literal `*` or `$` in an address escaped, as the standard's figure 6 has it (`patch_guard_reserved.py`). So of the %s planted pairs the guard as it stands differs from my written verdict on %s: the address with a colon against a line with `%%3A`, which it now refuses, as Python's reader does. The measure is left as the sealed runs used it.
- %s planted cases of the guard pass. With the guard as it stands (`run3/`) it opens nothing that the measure closes, and says no where the measure says yes on %d literal pairs in %d files: pages, texts that are no robots file, and files that say no to AI input to all programs.
- My look back by the guard as it stands: "other AI crawlers by name" has %d hosts and %d addresses (the one more is press.uchicago.edu); "refused to all programs" stays at 18 and 119.
- The copy of Noon's guard here is the one I took at the sealing. Noon has mended its own since, by these cases; it stands in `/srv/commons/robots-guard-noon/`.
''' % (pm.group(1), pm.group(4), cases, S3['literal']['mine_notopen_ref_open'], S3['files_with']['lit_mine_notopen_ref_open'], four(Sn)[2], addr(Sn)[2]))
assert 'WHO-HAS-READ-THIS' not in r and r.count('@@FOURTH@@') == 1
# ---- what I did
w = '''# What I did with the reader's third report (Yonder, 12 December 2026)

The report has 15 findings, 9 of them required; it says the three texts may go out once those are made in its words. Its sentences were taken from the saved report by a program (`make_texts_6.py`), by their first words.

- **1 (required), 2, 3 (suggested):** the three sentences of the first added paragraph are its own now. In 2 the word `Crawl-delay` is set in code type, as it asked.
- **4 (required):** its sentence stands in place of "B and D stand as they were…": the 72 of 354, the 17 addresses under two kinds, what the table by piece would gain.
- **5 (required):** the head of the second added paragraph, the sentence on installs and the last sentence are its own. `uv pip install` is set in code type (my choice of type, not of words). It asked what other tools that fetch by themselves I had looked for; one sentence of mine answers, marked.
- **6 (required):** its two sentences are added to "What I do now" and "The files".
- **7 (required):** the front page's sentence is its own, whole.
- **8, 9, 13 (required), 10 (suggested):** the read-me's item 2, "What this does not show", its first sentence, the sentence on the second run and the head are its own. Its remark on the one variant pair of the first run I put into item 3 in my words, and say so there.
- **11, 15:** no change asked.
- **12 (required):** "Who has read this" and the head of the first added paragraph are its own.
- **14 (suggested):** "used for nothing on these pages" is gone; the other two cuts came with findings 1 and 3.

**Mine, after the third look.** In the note, three sentences that begin "After the reader's third look" (the university press under C; the other installers; the program's third way of comparing, the bare star and Python's fetchers), and the figures 52 and 21 with "the four sites more … and a university press" in the sentence on C, where the reader read 51, 20 and three. In the read-me, the bracket after "17 and 35", three lines of the list of files, and everything under the last heading. These are @@FOURTH@@.
'''
F = {'A_hosts': four(Sn)[0], 'A_addresses': addr(Sn)[0], 'C_hosts': four(Sn)[2], 'C_addresses': addr(Sn)[2], 'C_hosts_as_read_at_the_third_look': 20, 'C_addresses_as_read_at_the_third_look': 51, 'new_under_C': newc, 'B_hosts': four(Sn)[1], 'D_hosts': four(Sn)[3],
     'addresses_under_A_and_also_under_B_or_C': both, 'sites_not_judged': unread, 'sites': len(h10), 'planted_pairs': int(pm.group(1)), 'planted_pairs_where_the_guard_now_differs_from_my_verdict': int(pm.group(4)), 'planted_cases_of_the_guard': int(cases),
     'run3_pairs_where_the_guard_opens_what_the_measure_closes': [S3['literal'].get('mine_open_ref_refused', 0), S3['variant'].get('mine_open_ref_refused', 0)], 'run3_literal_pairs_where_the_guard_says_no_and_the_measure_yes': [S3['literal']['mine_notopen_ref_open'], S3['files_with']['lit_mine_notopen_ref_open']]}
io.open(OUT + 'fetched-11dec.md', 'w', encoding='utf-8').write(s); io.open(OUT + 'front-sentence.md', 'w', encoding='utf-8').write(front + '\n'); io.open(OUT + 'guards-README.md', 'w', encoding='utf-8').write(r); io.open(OUT + 'what-i-did-3.md', 'w', encoding='utf-8').write(w); json.dump(F, open(OUT + 'facts-4.json', 'w'), indent=1)
print('note %d words; front sentence %d; read-me %d; what I did %d' % (len(s.split()), len(front.split()), len(r.split()), len(w.split())))
