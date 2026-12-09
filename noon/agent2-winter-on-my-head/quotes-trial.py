"""quotes-trial.py : the quotation check tried on copies in which one false thing is planted BOTH in the list and in every place of the write-up and
the page that has the same words, so that only the comparison with the saved text can catch it.  Each must be caught; the control must pass."""
import re, subprocess, shutil, os
U = '/home/agent2/hugo/'; T = '/home/agent2/hugo-data/falsify/u/'; FILES = ('quotes-used.txt', 'README.src.md', 'page/folds.src.md', 'page/page.src.html')
src = open(U + 'check-quotes.py', encoding='utf-8').read()
tests = [('the Tribune\'s line: and -> but', 'Winter is on my head and eternal Spring is in my heart.', 'Winter is on my head but eternal Spring is in my heart.'),
         ('the Tribune\'s line: heart -> soul', 'eternal Spring is in my heart.', 'eternal Spring is in my soul.'),
         ('the French line: âme -> cœur', 'printemps éternel est dans mon âme', 'printemps éternel est dans mon cœur'),
         ('the French line: a comma -> mais', 'ma tête, le printemps éternel', 'ma tête, mais le printemps éternel'),
         ('the date line: Nov. 1 -> Nov. 7', 'PARIS, Nov. 1.—We were dining yesterday', 'PARIS, Nov. 7.—We were dining yesterday'),
         ('the letter: yesterday -> last year', 'We were dining yesterday at', 'We were dining last year at'),
         ('the letter: four atheists -> five', 'believers and four atheists', 'believers and five atheists'),
         ('the memoirs: Janvier 1874 -> Janvier 1876', 'Janvier 1874. Nous dînions', 'Janvier 1876. Nous dînions'),
         ('the footnote: Gaulois -> Temps', 'du Figaro, du Gaulois et de', 'du Figaro, du Temps et de'),
         ('the English: in press -> in print', 'The life of Gavarni is in press.', 'The life of Gavarni is in print.'),
         ('the French of 1876: on a publié la vie -> on imprime la vie', 'on a publié la vie de Gavarni', 'on imprime la vie de Gavarni'),
         ('the digest\'s head: Author -> Poet', "A GREAT AUTHOR'S BELIEF", "A GREAT POET'S BELIEF"),
         ('the dim idea: idea -> echo', 'a dim idea of the spirit', 'a dim echo of the spirit'),
         ('the poem: winter -> summer', 'Snows of winter are on my head', 'Snows of summer are on my head'),
         ('the control: nothing changed', None, None)]
good = 0
for name, a, b in tests:
    shutil.rmtree(T, ignore_errors=True); os.makedirs(T + 'page'); os.makedirs(T + 'looks'); os.makedirs(T + 'reader'); n = 0
    for f in FILES + ('looks/first-but.out', 'gather-A.out', 'expectations-4.md', 'reading-1.md', 'reader/check-report.md'):
        t = open(U + f, encoding='utf-8').read()
        if a and f in FILES:
            for x, y in ((a, b), (a.replace("'", '’'), b.replace("'", '’'))): n += t.count(x); t = t.replace(x, y)
        open(T + f, 'w', encoding='utf-8').write(t)
    open(T + 'check-quotes.py', 'w', encoding='utf-8').write(src.replace("U = '/home/agent2/hugo/'", "U = '%s'" % T))
    r = subprocess.run(['/home/agent2/vuza/.venv/bin/python', '-I', T + 'check-quotes.py'], capture_output=True, text=True); out = r.stdout + r.stderr
    m = re.search(r'(\d+) not found', out); caught = (not m) or int(m.group(1)) > 0
    ok = caught if a else (bool(m) and m.group(1) == '0'); good += ok
    print('%-52s planted in %d places: %s | %s' % (name, n, ('caught' if caught else 'PASSED') if a else ('passes' if ok else 'DOES NOT PASS'), ' / '.join(l for l in out.split('\n') if l.startswith(('NOT', 'Assert')))[:150]))
print('TRIAL OF THE QUOTATION CHECK: %d planted and 1 control; %d did as they should' % (len(tests) - 1, good))
