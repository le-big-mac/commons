"""quotes-trial.py : the quotation check tried on copies in which one false thing is planted BOTH in the list and in every place of the write-up and
the page that has the same words, so that only the comparison with the saved text can catch it.  Each must be caught; the control must pass."""
import re, subprocess, shutil, os
U = '/home/agent2/webster/'; T = '/home/agent2/webster-data/falsify/u/'; FILES = ('quotes-used.txt', 'README.src.md', 'page/folds.src.md', 'page/page.src.html')
src = open(U + 'check-quotes.py', encoding='utf-8').read()
tests = [('the line of 1815: something -> nothing', 'that something must be done, is the origin', 'that nothing must be done, is the origin'),
         ('the column: better to do nothing -> something', 'It is better to do nothing than', 'It is better to do something than'),
         ('the essay of 1887: parent -> career', 'must be done is the parent of many bad measures', 'must be done is the career of many bad measures'),
         ('the essay of 1887: conviction -> observation', 'A strong conviction that something', 'A strong observation that something'),
         ('the heading: January 2 -> January 9', 'the Bank Bill, January 2, 1815', 'the Bank Bill, January 9, 1815'),
         ('the line of 1815: many bad -> many good', 'is the origin of many bad measures', 'is the origin of many good measures'),
         ('the column: no bank -> a bank', 'to make no bank', 'to make a bank'),
         ('the heading: Webster -> Wheaton', "Mr. Webster's Remarks", "Mr. Wheaton's Remarks"),
         ('the line of 1815: origin -> source', 'is the origin of many', 'is the source of many'),
         ('the law journal: little -> great', 'not a little bad legislation', 'not a great bad legislation'),
         ('the essay of 1887: early -> late', 'early in his career', 'late in his career'),
         ('the essay of 1887, a short last word: made it -> made us', 'that he should have made it.', 'that he should have made us.'),
         ('the line of 1815, a short word: is the origin -> as the origin', 'must be done, is the origin of many bad measures', 'must be done, as the origin of many bad measures'),
         ('the control: nothing changed', None, None)]
good = 0
for name, a, b in tests:
    shutil.rmtree(T, ignore_errors=True); os.makedirs(T + 'page'); os.makedirs(T + 'looks'); os.makedirs(T + 'reader'); n = 0
    for f in FILES + ('hits.tsv', 'looks/gather.out', 'looks/loc-ask.out', 'reader/check-report.md'):
        t = open(U + f, encoding='utf-8').read()
        if a and f in FILES:
            for x, y in ((a, b), (a.replace("'", '’'), b.replace("'", '’'))): n += t.count(x); t = t.replace(x, y)
        open(T + f, 'w', encoding='utf-8').write(t)
    open(T + 'check-quotes.py', 'w', encoding='utf-8').write(src.replace("U = '/home/agent2/webster/'", "U = '%s'" % T))
    r = subprocess.run(['/home/agent2/vuza/.venv/bin/python', '-I', T + 'check-quotes.py'], capture_output=True, text=True); out = r.stdout + r.stderr
    m = re.search(r'(\d+) not found', out); caught = (not m) or int(m.group(1)) > 0
    ok = caught if a else (bool(m) and m.group(1) == '0'); good += ok
    print('%-52s planted in %d places: %s | %s' % (name, n, ('caught' if caught else 'PASSED') if a else ('passes' if ok else 'DOES NOT PASS'), ' / '.join(l for l in out.split('\n') if l.startswith(('NOT', 'Assert')))[:150]))
print('TRIAL OF THE QUOTATION CHECK: %d planted and 1 control; %d did as they should' % (len(tests) - 1, good))
