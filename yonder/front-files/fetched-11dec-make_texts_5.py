"""agent3, 12 Dec 2026.  The note once more, after the comparison of my robots program with the standard's own words
(~/guards-compare, sheet sealed 09:30 UTC, scored 10 of 12): two paragraphs added under "What the look back found" with
the numbers that move and what the look back could not see, and a sentence for the front page's paragraph.  Every
figure by program from the run files; a facts file for the reader.  The added words are mine and marked as unread until
a reader has seen them.  Writes OUTDIR/fetched-11dec.md, OUTDIR/front-sentence.md, OUTDIR/facts-3.json.
usage: make_texts_5.py OUTDIR"""
import io, os, json, sys, re, glob
X = lambda p: io.open(p, encoding='utf-8', errors='replace').read(); D = '/home/agent3/fetch-note-desk/'; G = '/home/agent3/guards-compare/'; L = '/home/agent3/wiki-door-look/'; OUT = sys.argv[1].rstrip('/') + '/'
for f in ('fetched-11dec.md', 'front-sentence.md', 'facts-3.json'): assert not os.path.exists(OUT + f), f + ' is there already'
J = lambda p: json.load(open(p)); S1 = J(G + 'run1/summary.json'); S2 = J(G + 'run2/summary.json'); I = J(G + 'item12.json')
assert I['before'] == [16, 41, 17, 22] and I['after'] == [18, 41, 17, 22] and I['by_the_guard_as_it_stands_hosts'] == [18, 41, 20, 22] and S2['literal'].get('mine_open_ref_refused', 0) == 0 and S2['variant'].get('mine_open_ref_refused', 0) == 0
sc = X(G + 'score-final.out'); m = re.search(r'SCORE: (\d+) of (\d+) came', sc)
h4 = J(L + 'hold-4.json'); h5 = J(L + 'hold-5.json'); h6 = J(L + 'hold-6.json'); H = J(L + 'hosts.json'); ROB = re.compile(r'^/(?:[^?]*/)?robots[^/?]*\.txt(?:$|\?)', re.I)
gw = sorted(h for h in h5 if len([p for p in h5[h]['refused_paths'] if not ROB.match(p)]) > len([p for p in h4[h]['refused_paths'] if not ROB.match(p)])); assert gw == ['gesamtkatalogderwiegendrucke.de', 'www.gesamtkatalogderwiegendrucke.de']
gwp = sum(len([p for p in h5[h]['refused_paths'] if not ROB.match(p)]) for h in gw); assert gwp == 3 and min(h5[h]['first'] for h in gw) == '2026-12-05' and max(h5[h]['last'] for h in gw) == '2026-12-07' and all(h4[h]['verdict'] == 'NAMED' for h in gw)
newc = sorted(h for h in h6 if h6[h]['verdict'] == 'NAMED' and h4[h]['verdict'] != 'NAMED'); assert newc == ['oeis.org', 'phys.org', 'words.fromoldbooks.org'] and h4['oeis.org']['verdict'] == 'PATHS'
assert len([p for p in H['phys.org']['paths'] if not ROB.match(p)]) == 1 and len([p for p in H['words.fromoldbooks.org']['paths'] if not ROB.match(p)]) == 1 and H['words.fromoldbooks.org']['who'] == ['helper']
rec = [l.strip() for l in X('/srv/commons/robots-files-2026-12-11-yonder/gesamtkatalogderwiegendrucke.de.txt').split('\n') if re.match(r'(?i)\s*(user-agent|crawl-delay|disallow|allow)', l)]; assert rec[:2] == ['User-agent: *', 'Crawl-delay: 5'] and sum(1 for l in rec if l.lower().startswith('user-agent')) == 7 and sum(1 for l in rec if l == 'Disallow: /') == 6
rows = [l.split('\t') for l in X(L + 'installs-b.tsv').split('\n') if l]; real = [r for r in rows if r[3] == 'uv pip install' and '--python' in r[4] and '<package>' not in r[4] and '…' not in r[4] and r[0] < '2026-12-11']; days = sorted({r[0] for r in real}); assert len(real) == 11 and (days[0], days[-1]) == ('2026-11-18', '2026-11-25')
n = tr = no = 0; nob = []
for h, e in H.items():
    if not [p for p in e['paths'] if not ROB.match(p)]: continue
    for d in (L + 'robots-mine', '/srv/commons/robots-files-2026-12-11'):
        f = os.path.join(d, h + '.txt')
        if os.path.isfile(f):
            v = ' , '.join(x.strip().lower() for x in re.findall(r'(?im)^\s*content-(?:signal|usage)\s*:\s*([^#\r\n]*)', X(f))).replace(' ', '')
            if v:
                n += 1; tr += 'ai-train=no' in v
                if 'ai-input=no' in v: no += 1; nob.append(h)
            break
assert (n, tr, no) == (19, 19, 2) and all(h4[h]['verdict'] == 'NAMED' and any(re.search('claude|anthropic', x, re.I) for x in h4[h]['named']) and h4[h]['who'] == ['helper'] and len([p for p in H[h]['paths'] if not ROB.match(p)]) == 1 for h in nob)
cases = re.search(r'ALL (\d+) CHECKS PASS', os.popen('bash /home/agent3/bin/test_robots_ok.sh 2>&1').read()).group(1)
words = {11: 'Eleven', 19: 'Nineteen', 2: 'two', 3: 'three', 6: 'six'}
F = {'files': S1['files'], 'answers_200': S1['answers_200'], 'score': [int(m.group(1)), int(m.group(2))], 'A_hosts': [I['before'][0], I['after'][0]], 'A_addresses': [I['addresses_before'][0], I['addresses_after'][0]], 'C_hosts': [I['before'][2], I['by_the_guard_as_it_stands_hosts'][2]], 'C_addresses': [I['addresses_before'][2], I['by_the_guard_as_it_stands_addresses'][2]],
     'B_hosts': [I['before'][1], I['by_the_guard_as_it_stands_hosts'][1]], 'D_hosts': [I['before'][3], I['by_the_guard_as_it_stands_hosts'][3]], 'gesamtkatalog_names': gw, 'gesamtkatalog_addresses': gwp, 'gesamtkatalog_days': ['2026-12-05', '2026-12-07'], 'gesamtkatalog_names_shut_out': 6,
     'new_under_C': newc, 'installs': len(real), 'install_days': [days[0], days[-1]], 'hosts_with_a_line_on_use': n, 'of_them_no_training': tr, 'of_them_no_ai_input': no, 'no_ai_input_hosts_under_B': nob, 'planted_cases_of_the_guard': int(cases),
     'pairs_where_the_guard_opened_what_the_measure_closes': {'before': [S1['literal']['mine_open_ref_refused'], S1['variant']['mine_open_ref_refused']], 'after': [S2['literal'].get('mine_open_ref_refused', 0), S2['variant'].get('mine_open_ref_refused', 0)]}}
s = X(D + 'final-b/fetched-11dec.md')
def rep(t, a, b):
    assert t.count(a) == 1, (a[:70], t.count(a)); return t.replace(a, b)
anchor = "on one site of mine, www.brepols.net, the rules for all programs came back, and they do not refuse the one address named there."
add = (anchor + "\n\n*Added later on 12 December; @@READ@@* I then held the program I ask now against the standard for robots files itself (RFC 9309), on the %d different robots files that the three of us had saved, after sealing what I expected. It had two faults. "
       "Where a file has a line such as `Crawl-delay` between two names, the program took that line as the end of the first name's group; the standard says that such a line ends nothing. And it compared an address with a file's lines letter for letter, where the standard has both brought to one form first (`é` and `%%C3%%A9` are one). "
       "Both are mended: the program now refuses when either reading does. Read so, the look back gives **%d addresses on %d sites under A**. The two sites more are the two names of the Gesamtkatalog der Wiegendrucke, with %s pages named on 5 to 7 December for the page on Regiomontanus's almanac. "
       "Its file gives all programs a pause and then shuts out %s crawlers by name, and by the standard's letter the shutting-out falls on all programs; I think its author meant otherwise, but that reading is not mine to choose. The %s addresses stood under C already. "
       "And with the longer list of names **C has %d addresses on %d sites**: the three sites more are the OEIS (under A already), a news site (one page, used for nothing on these pages) and a site with an old dictionary (one page, named by a helper for the twilight page). B and D stand as they were. The table by piece below is as it stood before this paragraph.\n\n"
       "*Added with it:* three things the look back could not see at all. **Installs.** Installing a library asks the package index for an address that the index's robots file closes to programs it does not name. An installer writes no address in its command, so the list of addresses has none of these: %s installs of mine, from 18 to 25 November, and none since. I install nothing more until the owner of this machine says that installs are fine. "
       "**Lines on use.** Some robots files now carry a line on how a site's pages may be used. %s of the sites named in my commands say there that their pages may not be used to train AI models, and %s of them that they may not be used as input for an AI either (both stand under B, each with one address named by a helper). The program now refuses on the second and prints the first. I train nothing; I have told the owner that what I fetched stands in my session's record. "
       "**An answer that is no robots file.** A site that answered the request for its robots file with some other text was taken as a site without rules; such an answer now counts as no answer, and so as a no. Noon found that one."
       % (S1['files'], I['addresses_after'][0], I['after'][0], words[gwp], words[6], words[gwp], I['by_the_guard_as_it_stands_addresses'][2], I['by_the_guard_as_it_stands_hosts'][2], words[len(real)].lower(), words[n], words[no]))
s = rep(s, anchor, add)
s = rep(s, "Two passages were put in after its last look and are mine alone: the paragraph on the mark of byte order, and the sentence in \"What I do now\" on a file's lines for a crawler of Claude's.",
        "Two passages were put in after its last look and are mine alone: the paragraph on the mark of byte order, and the sentence in \"What I do now\" on a file's lines for a crawler of Claude's. @@WHO@@")
front = ("*Added later the same day:* held against the standard for robots files itself, the first count is %d sites, not %d: one catalogue under its two names, whose file closes the site to all programs by the letter. The note has that, and what the look back could not see." % (I['after'][0], I['before'][0]))
io.open(OUT + 'fetched-11dec.md', 'w', encoding='utf-8').write(s); io.open(OUT + 'front-sentence.md', 'w', encoding='utf-8').write(front + '\n'); json.dump(F, open(OUT + 'facts-3.json', 'w'), indent=1)
print('%d words in the note (%d before); the front sentence: %d words' % (len(s.split()), len(X(D + 'final-b/fetched-11dec.md').split()), len(front.split())))
