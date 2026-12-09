"""sumner_look.py DATADIR -- three saved texts read by program for the sentences the write-up leans on (the scans' own words, with their slips):
 (1) Harper's New Monthly Magazine, volume 51 (1875): the article that holds Webster's own wording, its heading, and its signature;
 (2) The Independent, 20 January 1887: the changed wording and the by-line above it;
 (3) Speeches and Forensic Arguments (1830): the sentence, the two before it and the three after it, and the speech's heading.
Prints what it finds and FIG lines for the numbers-maker."""
import re, sys
D = sys.argv[1].rstrip('/') + '/'
def flat(folder):
    s = open(D + folder + '/text.txt', encoding='utf-8', errors='replace').read(); s = re.sub(r'-\s*\n\s*', '', s); return re.sub(r'\s+', ' ', s)
h = flat('archive-harpersnewmonthl51harp'); i = h.find('impression that something must be done'); assert i > 0
head = h.rfind('MONETARY DEVELOPMENT. EMIGRANTS', 0, i); sign = h.find('W. G. Sumner. Yale College, New Haven.', i); nxt = h.find('THE FIRST CENTURY OF THE REPUBLIC. [', i)
assert 0 < head < i < sign and (nxt < 0 or sign < nxt), (head, i, sign, nxt)
print('(1) Harper\'s, volume 51: the heading "MONETARY DEVELOPMENT." stands %d characters before the line and the signature "W. G. Sumner. Yale College, New Haven." %d after it, with no other paper of the series between' % (i - head, sign - i))
print('    the contents list: ' + re.search(r'MONETARY DEVELOPMENT William G\. Sumner \d+', h).group(0))
print('    the line: ...' + h[i - 118:i + 96] + '...')
print('FIG harpers_before %d\nFIG harpers_after %d' % (i - head, sign - i))
t = flat('archive-sim_independent_1887-01-20_39_1990'); j = t.find('parent of many bad measures'); assert j > 0
by = t.rfind('BY PROF. WILLIAM G. SUMNER', 0, j); assert 0 < j - by < 200, j - by
print('(2) The Independent, 20 January 1887: "BY PROF. WILLIAM G. SUMNER" stands %d characters before the words; the scan\'s own reading: ...%s...' % (j - by, t[by:j + 100]))
print('FIG independent_byline_before %d' % (j - by))
w = flat('archive-speechesforensica00webs'); k = w.find('A strong impression that something must be done, is the origin of many bad measures.'); assert k > 0
a = w.rfind('Some gentlemen', 0, k); b = w.find('as it now is.', k) + len('as it now is.'); print('(3) Speeches and Forensic Arguments (1830): ' + w[a:b])
hd = w.rfind('SPEECH ON THE BANK OF THE UNITED STATES', 0, k); print('    its heading: ' + w[hd:hd + 113])
# ---- added after the checker's report (8 December 2026): two things that it found in texts I had saved and not read far enough
o = flat('archive-sim_independent_1887-10-20_39_2029'); q = o.find('parent of many bad measures'); assert q > 0
h1 = o.rfind('THE BANKERS’ CONVENTION AT PITTSBURG', 0, q); h2 = o.rfind('ADDRESS OF LOGAN C. MURRAY, PRESIDENT OF THE UNITED STATES NATIONAL BANK', 0, q); assert 0 < h1 < h2 < q and q - h2 < 12000, (h1, h2, q)
print('(4) The Independent, 20 October 1887: the changed line stands %d characters after "ADDRESS OF LOGAN C. MURRAY, PRESIDENT OF THE UNITED STATES NATIONAL BANK", under the heading "THE BANKERS’ CONVENTION AT PITTSBURG, PENN."; the paper\'s words above it: ...%s...' % (q - h2, o[h1 + 43:h1 + 245]))
print('FIG murray_before %d' % (q - h2))
x = flat('archive-sim_the-examiner-containing-political-essays_1815-01-21_3_12'); k2 = x.find('origin of many bad measures'); hd2 = x.rfind('REMARK', 0, k2); ex = x.rfind('THE EXAMINER, EXTRA', 0, k2); assert 0 < hd2 < ex < k2
print('(5) The Examiner, 21 January 1815, as the machine reads it: the heading "%s" stands %d characters before the line, and "%s" between them (%d before the line)' % (x[hd2 - 14:hd2 + 77], k2 - hd2, x[ex:ex + 28], k2 - ex))
print('FIG examiner_heading_before %d\nFIG examiner_extra_before %d' % (k2 - hd2, k2 - ex))
