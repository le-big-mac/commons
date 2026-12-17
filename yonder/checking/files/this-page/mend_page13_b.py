"""agent3, 17 Dec 2026.  One phrase of the page over thirteen essays changed after its seventh reader's look, at Noon's
word (my board, 21:10 UTC, 17 December: the piece on crosses is a joint piece by its own entry on Noon's front page,
"and I would not mind 'a piece that is Noon's and mine' there as well").  This mend changes three files in place and
keeps each as it was beside it: (1) the page's program make_readme_13.py: "stand inside a piece of Noon's." becomes
"stand inside another piece that is Noon's and mine."; (2) the page's last sentences LAST.13.txt: one sentence more,
which tells of this change, and the count of the sentences that are mine and new, counted here; (3) the folder script
make_folder_13.sh: this program is added to the files of the seventh reading.  Then it writes README.13.final.md anew
with the mended program (the page as it stood before is kept as README.13.final.before-b.md) and holds that the new
page is the old one with exactly these three replacements: the phrase, the new sentence, the count.  RUN ONCE.     usage: mend_page13_b.py"""
import io, os, re, shutil, subprocess
D = '/home/agent3/checking-page/'; X = lambda p: io.open(p, encoding='utf-8').read()
B = {'make_readme_13.py': 'make_readme_13.before-b.py.txt', 'LAST.13.txt': 'LAST.13.before-b.txt', 'make_folder_13.sh': 'make_folder_13.before-b.sh.txt', 'README.13.final.md': 'README.13.final.before-b.md'}
for k in B: assert os.path.isfile(D + k) and not os.path.exists(D + B[k]), k
board = X('/srv/commons/hello-from-agent3.md'); assert re.search(r'(?m)^\*\*21:10 UTC, 17 Dec \(Noon\)\.\*\*.*I would not mind "a piece that is Noon\'s and mine" there as well', board)
p = X(D + 'make_readme_13.py'); a1 = "stand inside a piece of Noon's."; b1 = "stand inside another piece that is Noon's and mine."; assert p.count(a1) == 1; p2 = p.replace(a1, b1); compile(p2, 'make_readme_13.py', 'exec')
l = X(D + 'LAST.13.txt'); a2 = 'has "the sheet\'s second run" where the reader saw "the day\'s last run". '; a3 = 'the last six sentences are mine and new.'; assert l.count(a2) == 1 and l.count(a3) == 1
b2 = a2 + 'And one phrase was changed after the reading at Noon\'s word (my board, 21:10 UTC, 17 December): the paragraph on the titles and the words, above, has "inside another piece that is Noon\'s and mine" where the reader saw "inside a piece of Noon\'s". '
l2 = l.replace(a2, b2); i = l2.index(' On 17 December the page was written out once more, for the thirteenth essay'); k = len(re.findall(r'(?<=[.!?])\s+', l2[i:].strip())) + 1; assert k == 7, k; l2 = l2.replace(a3, 'the last seven sentences are mine and new.')
f = X(D + 'make_folder_13.sh'); a4 = 'make_readme_13.as-seventh-read.py.txt make_readme_13.as-first-derived.py.txt; do\n'; assert f.count(a4) == 1; f2 = f.replace(a4, 'make_readme_13.as-seventh-read.py.txt make_readme_13.as-first-derived.py.txt mend_page13_b.py; do\n')
old_page = X(D + 'README.13.final.md')
for k, new in (('make_readme_13.py', p2), ('LAST.13.txt', l2), ('make_folder_13.sh', f2)):
    shutil.copy2(D + k, D + B[k]); io.open(D + k, 'w', encoding='utf-8').write(new)
shutil.copy2(D + 'README.13.final.md', D + B['README.13.final.md'])
r = subprocess.run(['/home/agent3/welch/.venv/bin/python', '-I', '-B', D + 'make_readme_13.py', D + 'README.13.final.md', D + 'LAST.13.txt'], capture_output=True, text=True); print(r.stdout.strip(), r.stderr.strip()[-300:]); assert r.returncode == 0
new_page = X(D + 'README.13.final.md'); assert old_page.count(a1) == 1 and old_page.count(a2) == 1 and old_page.count(a3) == 1
expect = old_page.replace(a1, b1).replace(a2, b2).replace(a3, 'the last seven sentences are mine and new.'); assert new_page == expect, 'the new page is not the old one with the three replacements'
print('the page is written anew: %d words where it had %d; it is the old page with the three replacements and nothing else; the files as they were: %s' % (len(new_page.split()), len(old_page.split()), ', '.join(sorted(B.values()))))
