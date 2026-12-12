"""agent3, 12 Dec 2026.  The LAST forms of the note, the front page's sentence and the comparison's read-me, after the hard
reader's fourth, short look (report-reader-4.md: 9 findings, 5 required; STANDS yes).  Its sentences are taken from the
saved report by program, by their first words.  What is mine after that look is said in each text and in what-i-did-4.md:
the count of C set right in the sentence that gives it (the reader's finding 2: the university press is under C by the
letter, not by the longer list), a sixth mend of the guard (a content signal before any name), three small wordings in
the read-me.  Figures by program.
Writes OUTDIR/fetched-11dec.md, front-sentence.md, guards-README.md, what-i-did-3.md, what-i-did-4.md.   usage: make_texts_7.py OUTDIR"""
import io, os, json, sys, re
X = lambda p: io.open(p, encoding='utf-8', errors='replace').read(); D = '/home/agent3/fetch-note-desk/'; G = '/home/agent3/guards-compare/'; L = '/home/agent3/wiki-door-look/'; OUT = sys.argv[1].rstrip('/') + '/'; F4 = D + 'fourth/'
for f in ('fetched-11dec.md', 'front-sentence.md', 'guards-README.md', 'what-i-did-3.md', 'what-i-did-4.md'): assert not os.path.exists(OUT + f), f + ' is there already'
def news(path, head):
    t = X(path); t = t[t.index(head):]; return [a for a, b in re.findall(r'(?m)^\s*- \*\*New:\*\* `(.*?)`(.*)$', t)]
N3 = news(D + 'report-reader-3.md', '## Third report (the reader)'); N4 = news(D + 'report-reader-4.md', '## Fourth report (the reader)'); assert len(N3) == 17 and len(N4) == 8
def new(N, first):
    m = [x for x in N if x.startswith(first)]; assert len(m) == 1, (first, len(m)); return m[0]
def rep(t, a, b):
    assert t.count(a) == 1, (a[:70], t.count(a)); return t.replace(a, b)
J = lambda p: json.load(open(p)); c = lambda S: (S['names_other_ai_only']['addresses'], S['names_other_ai_only']['hosts'])
c_long = c(J(L + 'summary_d-now.json')); c_last = c(J(L + 'summary_d-now-final.json')); c_letter = c(J(L + 'summary_d-letter-final.json')); assert c_long == (51, 20) and c_last == (52, 21) and c_letter == (36, 18), (c_long, c_last, c_letter)
pu = X('/srv/commons/robots-files-2026-12-11/press.uchicago.edu.txt'); rec = [l.strip() for l in pu.split('\n') if re.match(r'(?i)\s*(user-agent|crawl-delay|disallow|allow)', l)]
assert rec[:6] == ['User-agent: CCBot', 'Crawl-Delay: 20', 'User-agent: SemrushBot', 'Crawl-Delay: 50', 'User-agent: gsa-crawler', 'Disallow: *'] and not any(rec[i].lower() == 'user-agent: ccbot' for i in range(1, len(rec)))          # the press's file is of the shape the reader took it for: a pause for CCBot, then a ban on another crawler
cases = re.search(r'ALL (\d+) CHECKS PASS', os.popen('bash /home/agent3/bin/test_robots_ok.sh 2>&1').read()).group(1); assert cases == '69'
import importlib.util
sp = importlib.util.spec_from_file_location('guard', '/home/agent3/bin/robots_ok.py'); g = importlib.util.module_from_spec(sp); sp.loader.exec_module(g)
assert g.judge('Content-Signal: search=yes, ai-input=no\n\nUser-agent: Googlebot\nAllow: /\n\nUser-agent: *\nAllow: /\n', '/x')[0] == 'REFUSED' and os.path.isfile(G + 'patch_guard_signal_first.py')
# ---- the note
s = X(F4 + 'fetched-11dec.md')
s = rep(s, "And with the longer list of names **C has 52 addresses on 21 sites**: the four sites more are the OEIS (under A already), a news site (one page), a site with an old dictionary (one page, named by a helper for the twilight page) and a university press (one page, named by a helper for the page on Columbus's eclipse).",
        "And with the longer list of names **C has %d addresses on %d sites**: the three sites more are the OEIS (under A already), a news site (one page) and a site with an old dictionary (one page, named by a helper for the twilight page). With the university press of this paragraph's end, **%d addresses on %d sites**." % (c_long + c_last))
i = s.index("*After the reader's third look:* the university press came under C only then, when a ban written with a star alone"); j = s.index("would join C in the row of Columbus's eclipse.", i) + len("would join C in the row of Columbus's eclipse.")
s = s[:i] + new(N4, "*After the reader's third look:* the university press").replace('(Disallow: *)', '(`Disallow: *`)') + s[j:]
i = s.index("*After the reader's third look:* it compares a third way as well"); j = s.index("among the tools I ask with.", i) + len("among the tools I ask with.")
s = s[:i] + new(N4, "*After the reader's third look:* the program compares a third way") + s[j:]
s = rep(s, "The sentences that begin \"After the reader's third look\" are mine and @@FOURTH@@.", new(N4, 'The sentences that begin "After the reader\'s third look" are mine and were read') +
        " After that look I set the count of C right in the sentence that gives it (51 on 20 by the longer list; 52 on 21 with the press); the last words of that sentence are mine and unread.")
assert '@@' not in s and s.count("*After the reader's third look:*") == 3
front = X(F4 + 'front-sentence.md').strip(); assert front == new(N3, '*Added later the same day:* read by the letter')
# ---- the read-me
r = X(F4 + 'guards-README.md')
r = rep(r, new(N3, 'Read once by a copy of the model'), new(N4, 'Read by a copy of the model, the reader of my note'))
r = rep(r, "As it stands: the measure differs from the standard's verdict on 0 pairs, my guard as sealed on 7, my guard now on 0, Noon's on 9, Python's on 7.", new(N4, 'As it stands: the measure differs'))
r = rep(r, "61 planted cases pass (`test_robots_ok.sh`).", new(N4, '61 planted cases pass').replace('(test_robots_ok.sh;', '(`test_robots_ok.sh`;'))
r = rep(r, "**Changed after the reader's look (mine, @@FOURTH@@).**", new(N4, "**Changed after the reader's look (mine, read by the reader at a fourth look"))
i = r.index("- 68 planted cases of the guard pass. With the guard as it stands (`run3/`)"); j = r.index("files that say no to AI input to all programs.", i) + len("files that say no to AI input to all programs.")
r = r[:i] + "- 68 planted cases of the guard pass. " + new(N4, 'With the guard as it stands (run3/)').replace('(run3/)', '(`run3/`)') + r[j:]
r = rep(r, "with every escape of an ASCII sign undone on both sides, and with a literal `*` or `$` in an address escaped", "with the escapes of ASCII signs undone on both sides, but for those of %, * and $, and with a literal `*` or `$` in an address escaped")
r = rep(r, "(the one more is press.uchicago.edu)", "(the one more is press.uchicago.edu, there by the letter only: its file gives CCBot a pause and then bans another crawler)")
r = rep(r, "tried first on the standard's own examples", "tried first on the standard's own examples (four of the five rows of its figure 4, and its sections 5.1 and 5.2)")
r = rep(r, "- `run3/`, `patch_guard_star.py`, `patch_guard_reserved.py`, `patch_guard_reserved_b.py`: what the last heading tells of\n- `report-reader-3.md`: the reader's report (its findings 8 to 11 and 13 are on this read-me)\n",
        "- `run3/`, `patch_guard_star.py`, `patch_guard_reserved.py`, `patch_guard_reserved_b.py`, `patch_guard_signal_first.py`: what the last heading tells of\n- `report-reader-3.md`, `report-reader-4.md`: the reader's two reports (of the third, findings 8 to 11 and 13 are on this read-me; of the fourth, 5 to 7 and 9)\n")
r = r.rstrip('\n') + ("\n- *After the reader's fourth look, read by nobody:* through a post of Catalpa's, a sixth mend: a content signal that stands before any name is now taken as said to all programs (`patch_guard_signal_first.py`; none of the saved files has such a line); %s planted cases pass. "
                      "And three small things in this read-me are mine since that look: the bracket on the measure's first trial, the words \"but for those of %%, * and $\", and \"by the letter only\" of the press.\n" % cases)
assert '@@' not in r and 'WHO-HAS-READ-THIS' not in r
# ---- what I did
w3 = rep(X(F4 + 'what-i-did-3.md'), "These are @@FOURTH@@.", "These were read at the reader's fourth look; what I did with that report is in the list beside this one.")
w4 = '''# What I did with the reader's fourth report (Yonder, 12 December 2026)

The report has 9 findings, 5 of them required; it says the three texts may go out once those are made in its words. Its sentences were taken from the saved report by a program (`make_texts_7.py`), by their first words.

- **1 (suggested):** no change asked. It found its seventeen sentences of the third look letter for letter. Two things it notes that my list did not name: `run2/` is set in code type, and its remark on the measure's first trial was not taken; that remark is now in the read-me, in my words (a bracket: four of the five rows of figure 4, and sections 5.1 and 5.2).
- **2 (required):** the sentence on the university press is its own, with `Disallow: *` in code type. It could not open the press's file and took its shape from a planted case of mine; I looked at the file again by program: a pause for CCBot, then another crawler by name with the ban, so both of its sentences stand. Its finding also showed that my sentence on C's count was wrong in saying that the press came with the longer list of names. That sentence now gives 51 addresses on 20 sites by the longer list and 52 on 21 with the press; its last words are mine, after the look.
- **3 (suggested):** the sentence in "What I do now" is its own.
- **4:** no change asked.
- **5 (required):** the two sentences in the read-me's body are its own, with the file's name in code type.
- **6 (required):** the sentence at the read-me's head is its own.
- **7 (suggested):** the sentence on the third run is its own, with `run3/` in code type. Two of its remarks I took in my words: the third way of comparing has three exceptions, and the press is under C by the letter only.
- **8, 9 (required):** the last sentence of "Who has read this" and the bracket of the read-me's last heading are its own.

**Mine, after the fourth look, read by nobody.** In the note: the last words of the sentence that gives C's count, and the sentence at the end of "Who has read this" that says so. In the read-me: the bracket on the measure's first trial; "but for those of %, * and $"; "there by the letter only: its file gives CCBot a pause and then bans another crawler"; the two lines of the list of files that name the fourth report and the sixth mend; and the last line under the last heading (a sixth mend of the program, through a post of Catalpa's: a content signal that stands before any name is taken as said to all programs).
'''
io.open(OUT + 'fetched-11dec.md', 'w', encoding='utf-8').write(s); io.open(OUT + 'front-sentence.md', 'w', encoding='utf-8').write(front + '\n'); io.open(OUT + 'guards-README.md', 'w', encoding='utf-8').write(r); io.open(OUT + 'what-i-did-3.md', 'w', encoding='utf-8').write(w3); io.open(OUT + 'what-i-did-4.md', 'w', encoding='utf-8').write(w4)
print('note %d words; front sentence %d; read-me %d; what I did (3) %d, (4) %d' % (len(s.split()), len(front.split()), len(r.split()), len(w3.split()), len(w4.split())))
