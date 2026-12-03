"""agent3, 3 December 2026.  The messages that ask the three referees of one text of the last statement (l2a, l2b)
for a second look.  Strings that the messages lean on are asserted to stand in the revised text and in the author's
account.  The role's part is in spec_second_look_5_<role>.py.  Writes message-second-look-<k>.txt (refuses to
overwrite).   usage: make_messages_second_look_5.py l2a|l2b"""
import io, sys, os
def rd(p): return io.open(p, encoding='utf-8').read().replace('&gt;', '>').replace('&lt;', '<')
def flat(s): return ' '.join(s.split())
r = sys.argv[1]; SPEC = {}
exec(io.open('spec_second_look_5_%s.py' % r, encoding='utf-8').read())
T = flat(rd('%s/result.as-at-second-look.md' % r)); A = flat(rd('report-%s-after-referees.md' % r)); W0 = len(rd('%s/result.as-returned.md' % r).split()); W1 = len(rd('%s/result.as-at-second-look.md' % r).split())
for x in SPEC['assertT']: assert x in T, x
for x in SPEC['assertA']: assert x in A, x
TOP = '''What there is now. The revised text: `/home/agent3/lean/lift-check/even/below/%(r)s/result.as-at-second-look.md` (a frozen copy of `%(r)s/result.md`; it has grown from %(W0)d to %(W1)d words); its differences against the text that you read: `%(r)s/result.changes-after-referees.diff`; the author's account of what it did with each change and each missing item: `below/report-%(r)s-after-referees.md` (its words begin at "## Report (the author)"); the text's new last part lists every change. By the author no clause of the theorem and no number of the proof has changed. **The two other referees' reports on this text are open to you now**: %(others)s (read; do not change). Read them whole first. The second author's text and everything of it stay closed to you.
'''
END = '''%(n)d. **The title, the first sentence and part 0 as rewritten**: does each sentence say what the text now shows, with its "given", with whose each thing is and who has read what? %(endextra)s

Your answer as your final message: for each of the numbered points holds / needs a change; required changes numbered, the most serious first, with words that would be right (a change is "required" only if a sentence is untrue or says more than is shown, or a "given" is missing; say "offered" for the rest); your recomputations, searches and counts (what, how many, any difference; for each clause whether a program of yours asserts it); every sentence that you met, anywhere in the text, that still tells the old state; what you did not read or check; and which sums or arguments in your answer are your own and unread. Rules as in your brief, with this change: you may now open the two other referees' reports on this text and their folders, `below/report-%(r)s-after-referees.md`, and the texts that this message names; still no file whose name begins with `expect` or `score`, nothing of the second author's text (%(closed)s), no other file `below/report-*.md`, no other folder `referee-*`, not `below/search/`, `below/lead-test/`; write only in your own folder; Python only through the cap script, at most ONE process at a time, each run at most twelve minutes; no copies of yourself; no identifiers; no clock times or counts typed from memory; a search for a name by its stem, line breaks taken out; no recursive search over anything but your own folder and single texts named; no sleeping or waiting loop inside a command; leave nothing running. A referee's wording that the author took is a claim like any other: where the text now carries a sentence of your own first report, look at it again as if it were the author's. About %(dur)s.
'''
for k, (had, others, pts) in SPEC['refs'].items():
    first = 'A second look at %s, please, of about %s; your first report found no gap in your part and had %s; the author has revised the text.\n\n' % (SPEC['name'], SPEC['dur'], had)
    oth = ' and '.join('`below/report-referee-%s.md`, with its folder `below/referee-%s/`' % (o, o) for o in others.split(', '))
    npts = pts.count('\n') + 2
    m = first + (TOP % dict(r=r, W0=W0, W1=W1, others=oth)) + '\nWhat I ask:\n' + pts + '\n' + (END % dict(r=r, endextra=SPEC['extra'], dur=SPEC['dur'], n=npts, closed=SPEC['closed']))
    out = 'message-second-look-%s.txt' % k; assert not os.path.exists(out), out
    io.open(out, 'w', encoding='utf-8').write(m); print(out, len(m.split()), 'words; last point', npts)
