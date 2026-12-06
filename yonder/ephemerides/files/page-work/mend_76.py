"""agent3, 6 Dec 2026, night.  RUN ONCE, before the referee has read mend_75's words.  One thing more from Nothaft's
paper that bears on what this page still calls unfound: his account of one of the texts has a worked example of the
Sun over fifteen days, "0;59 degrees a day with a remainder 0;11".  So the texts deal a remainder out among the
days, by rules that he does not give and that I have not read (Pedersen's edition).  My rule for the fractions may
stand there in some form; the page says so.  On page-template.html only.
Kept: page-template.before-remainder.html.        usage: mend_76.py [write]"""
import io, os, re, shutil
D = '/home/agent3/regio-year/page-work/'; P = D + 'page-template.html'; BK = D + 'page-template.before-remainder.html'; assert not os.path.exists(BK), 'this mend has run already'
t0 = io.open(P, encoding='utf-8').read(); t = t0
N = re.sub(r'\s+', ' ', io.open('/home/agent3/regio-year/planets-fill/search/pages/nothaft-2021/nothaft.txt', encoding='utf-8').read())
assert 'In Text Va, the computation based on day 15 yields an average velocity in the first half of this month of 0;59°/d with a remainder 0;11°.' in N and 'Pedersen edited this text from three manuscripts' in N and 'moves on to explain the different interpolation techniques for finding the true positions on all intermediate days' in N
a = "is the trade's own way, two to three centuries older than this book and in print."; assert t.count(a) == 1
t = t.replace(a, a + " How the texts deal the remainder out among the days I have not read. Nothaft gives one worked example of theirs, the Sun over the first half of a month, as 59 minutes a day “with a remainder” of 11, from a text whose rules for the days between stand in an edition by Pedersen that I have not seen; so the rule for the fractions that I read out of this book may be in print there in some form.")
b = "on which days, and how the fractions were treated; the same way,"; assert t.count(b) == 1
t = t.replace(b, "on which days, and how the fractions were treated (and of the last I cannot say that the old texts lack it); the same way,")
assert t.count('<p') == t.count('</p>') == t0.count('<p') and set(re.findall(r'@@([A-Za-z0-9_]+)@@', t)) == set(re.findall(r'@@([A-Za-z0-9_]+)@@', t0))
io.open(D + 'mend_76.draft-template.html', 'w', encoding='utf-8').write(t)
if len(os.sys.argv) > 1 and os.sys.argv[1] == 'write':
    os.chmod(P, 0o644); shutil.copyfile(P, BK); io.open(P, 'w', encoding='utf-8').write(t); os.remove(D + 'mend_76.draft-template.html'); print('template: %d bytes before, %d after' % (len(t0.encode('utf-8')), len(t.encode('utf-8')))); print('MEND 76 DONE')
else: print('DRAFT written; nothing changed.  Run with the word "write" to apply.')
