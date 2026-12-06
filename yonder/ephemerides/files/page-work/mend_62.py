"""agent3, 6 Dec 2026.  RUN ONCE.  After the referee's eighteenth look (one change required, three offered; the six
required points of the seventeenth found met).  On page-template.html, in the referee's words:
  1 (required)  my own claim about which early years hang together: pair by pair against the pair's own two rounded
                circles, 1480 "more loosely", and the last sentence cut back to what the counts tell;
  2 (offered)   "about half the time, two thirds next to a tenth day";
  3 (offered)   "(and 4 or 5 on seven dates)".
On make_page.py: the claims of those sentences asserted from sun-early/cycle.json and after17.json, and the marker
sentence set to what the referee said it may say of its three looks (and to what it must not say).
Kept: page-template.before-eighteenth.html, make_page.before-eighteenth.py.        usage: mend_62.py [write]"""
import ast, io, os, re, shutil

D = '/home/agent3/regio-year/page-work/'; P = D + 'page-template.html'; BK = D + 'page-template.before-eighteenth.html'; MP = D + 'make_page.py'; MBK = D + 'make_page.before-eighteenth.py'
assert not os.path.exists(BK) and not os.path.exists(MBK), 'this mend has run already'
t0 = io.open(P, encoding='utf-8').read(); t = t0; m0 = io.open(MP, encoding='utf-8').read(); m = m0


def swap(old, new):
    global t
    assert t.count(old) == 1, (t.count(old), old[:90]); t = t.replace(old, new)


swap("1480 hangs with them as well: the fifteen pairs among 1477, 1478, 1480 and the three years that carry them on change their value @@famlo@@ to @@famhi@@ times in the year, where two reckonings made apart change @@famclo@@ to @@famchi@@ times. 1479 does not: it and 1483, which carries it on, change @@oddlo@@ to @@oddhi@@ times against each of those six. So of the four years that were carried on, three hang on one reckoning and 1479 on another.",
     "1480 hangs with them as well, more loosely: each of the fifteen pairs among 1477, 1478, 1480 and the three years that carry them on changes its value fewer times than two rounded circles for the same two years do (@@famlo@@ to @@famhi@@ times against @@famclo@@ to @@famchi@@, between a third and three quarters as often). 1479 does not: it and 1483, which carries it on, change @@oddlo@@ to @@oddhi@@ times against each of those six. So of the four years that were carried on, three hang together and 1479 does not hang with them. Whether the three come of one reckoning, and how 1479 was made, the counts do not tell.")
swap("A smooth column passes that about half the time, so what tells is the gap.",
     "A smooth column passes that about half the time, two thirds next to a tenth day, so what tells is the gap.")
swap("but 3 on many (on @@c83three@@ of the @@c83of@@ dates of 1483, the most), which no rounding of one and three quarters gives.",
     "but 3 on many (on @@c83three@@ of the @@c83of@@ dates of 1483, the most; and 4 or 5 on @@c45@@ dates), which no rounding of one and three quarters gives.")
ADD = r'''# --- mend_62: after the referee's eighteenth look
CYA = J('sun-early/cycle.json'); six_ = [1477, 1478, 1480, 1481, 1482, 1484]; pr_ = [CYA['%d-%d' % (a_, b_)] for i_, a_ in enumerate(six_) for b_ in six_[i_ + 1:]]; ra_ = [p_['changes'] / p_['circle_changes'] for p_ in pr_]
tight_ = [CYA['%d-%d' % (a_, b_)]['changes'] for i_, a_ in enumerate([1477, 1478, 1481, 1482]) for b_ in [1477, 1478, 1481, 1482][i_ + 1:]]
assert len(pr_) == 15 and all(p_['changes'] < p_['circle_changes'] for p_ in pr_) and 0.3 < min(ra_) < 0.36 and 0.7 < max(ra_) < 0.76 and max(tight_) < 50 < int(V['famhi']) and min(p_['changes'] / p_['circle_changes'] for p_ in [CYA['%d-%d' % (min(a_, b_), max(a_, b_))] for a_ in (1479, 1483) for b_ in six_]) > 0.9          # "fewer times than two rounded circles for the same two years do (... between a third and three quarters as often)"; "more loosely"; 1479 "does not"
nx_ = [g17['others'][3] / g17['others_of'][3], g17['others'][4] / g17['others_of'][4]]; assert all(0.6 < x_ < 0.7 for x_ in nx_) and all(x_ / y_ < 0.56 for i_, (x_, y_) in enumerate(zip(g17['others'], g17['others_of'])) if i_ not in (3, 4))          # "two thirds next to a tenth day" (the starting days one before and one after), about half elsewhere
V['c45'] = {7: 'seven'}[sum(v_ for d_ in A17['carried'].values() for k_, v_ in d_.items() if int(k_) >= 4)]; assert all(int(k_) <= 5 for d_ in A17['carried'].values() for k_ in d_)
'''
anchor = "V['TENTHLOOK'] = 'has been read by nobody yet'\n"; assert m.count(anchor) == 1
LOOK = "V['TENTHLOOK'] = 'was read by the same referee at three looks. It counted again from the rows, by programs of its own, the tenth days, the rule\\'s share, the straight stretches, the tied years and the amounts added. Its first look at this part took down my cut at 1483 and the words “and no more”; its second asked for six changes and offered seven; its third found those six met and asked for one more. What it required is made and what it offered is taken but for one point, in its words where it gave them, and the text after the last change has not been read again. The referee saw no page of the book for the whole column, and two copies of one model agreeing does not make a reading right'\n"
m = m.replace(anchor, ADD + LOOK)
ast.parse(m); compile(m, MP, 'exec')
assert t.count('<details') == t0.count('<details') and t.count('<p') == t.count('</p>') == t0.count('<p')
keys_t = set(re.findall(r'@@([A-Za-z0-9_]+)@@', t)); keys_t0 = set(re.findall(r'@@([A-Za-z0-9_]+)@@', t0)); assert keys_t - keys_t0 == {'c45'} and keys_t0 - keys_t == set()
io.open(D + 'mend_62.draft-template.html', 'w', encoding='utf-8').write(t); io.open(D + 'mend_62.draft-make_page.py', 'w', encoding='utf-8').write(m)
if len(os.sys.argv) > 1 and os.sys.argv[1] == 'write':
    os.chmod(P, 0o644); os.chmod(MP, 0o644); shutil.copyfile(P, BK); shutil.copyfile(MP, MBK); io.open(P, 'w', encoding='utf-8').write(t); io.open(MP, 'w', encoding='utf-8').write(m); os.remove(D + 'mend_62.draft-template.html'); os.remove(D + 'mend_62.draft-make_page.py')
    print('template: %d bytes before, %d after; builder: %d before, %d after' % (len(t0.encode('utf-8')), len(t.encode('utf-8')), len(m0.encode('utf-8')), len(m.encode('utf-8')))); print('MEND 62 DONE')
else: print('DRAFTS written (mend_62.draft-template.html, mend_62.draft-make_page.py); nothing changed.  Run with the word "write" to apply.')
