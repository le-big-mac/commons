"""check-quotes.py [README.md] -- every quotation in the write-up and on the page that a program can check, held against the saved text it is quoted from
(runs of spaces and line ends count as one space; a web page's tags are taken out first).  Quotations read by eye on a picture, or taken
from a reader's reading, are not here: checkers.md lists them.  Also checks that each listed phrase really stands in README.md or in the
page's core, so that the list cannot drift from the words."""
import html, re, sys
U = '/home/agent2/datelines/'; X = '/home/agent2/datelines-data/'
def norm(s): return re.sub(r'\s+', ' ', s)
def text(f):
    t = open(f, encoding='utf-8', errors='replace').read()
    if f.endswith('.html'): t = html.unescape(re.sub(r'<[^>]+>', ' ', re.sub(r'(?s)<script.*?</script>|<style.*?</style>', ' ', t)))
    return norm(t)
Q = [('When information travels by ship, the news lag follows a sawtooth pattern, with drops every time a ship with fresh news arrives from the other side of the ocean.', X + 'sources/atlantic1866/page.html', 'README'),
     ('The New York Boston telegraph line was completed on June 27, 1846', X + 'sources/schwarzlose/ED083623.txt', 'README'),
     ('on July 18, 1846, all three papers studied carried identical reports of European news, using the new New York-Boston telegraph line.', X + 'sources/schwarzlose/ED083623.txt', 'README'),
     ('This morning the accounts per Cambria, with Liverpool dates to Feb. 4th, were received', X + 'box/1846/1846-02-20/p03.txt', 'README'),
     ('BY ELECTRIC TELEGRAPH', X + 'box/1846/1846-07-18/p02.txt', 'README'), ('BY ELECTRIC TELEGRAPH', X + 'box/1846/1846-07-18/p02.txt', 'core'),
     ('TWENTY-TWO DAYS LATER FROM EUROPE!', X + 'box/1846/1846-01-24/p02.txt', 'core'),
     ('Its first act was to bring us, yesterday, notice that the Cambria had just been telegraphed forty miles out of Boston.', X + 'box/1846/1846-07-18/p02.txt', 'README'),
     ('Havana dates to the 8th inst.', X + 'pages/sn83030213/1853-05-12/p04.txt', 'README'),
     ('New Orleans reached with completion of link between Macon, Georgia and Montgomery, Alabama', X + 'sources/wikipedia/timeline.html', 'read-by-me'),
     ('arrived at this port last evening', X + 'box/1846/1846-11-17/p02.txt', 'first-printed'),
     # how the news from Oregon came (1848): the stretches of the three passages that the machine read as they stand on the page
     ('brought with him a file of the Oregon Spectator, printed at Oregon City, as late as', X + 'box/1848/1848-07-31/p03.txt', 'README'), ('brought with him a file of the Oregon Spectator, printed at Oregon City, as late as', X + 'box/1848/1848-07-31/p03.txt', 'page'),
     ('from St. Josephs have arrived in this city, in eighty-seven days from Oregon Territory.', X + 'box/1848/1848-08-04/p02.txt', 'README'), ('from St. Josephs have arrived in this city, in eighty-seven days from Oregon Territory.', X + 'box/1848/1848-08-04/p02.txt', 'page'),
     ('left the 10th of March.', X + 'box/1848/1848-08-04/p02.txt', 'README'), ('They performed the journey in', X + 'box/1848/1848-08-18/p03.txt', 'README')]
W = {'README': norm(open(sys.argv[1] if len(sys.argv) > 1 else U + 'README.md', encoding='utf-8').read()), 'core': norm(open(U + 'page/core.js', encoding='utf-8').read()), 'read-by-me': norm(open(U + 'who-knows/read-by-me.md', encoding='utf-8').read()), 'first-printed': norm(open(U + 'first-printed-1846.tsv', encoding='utf-8').read()), 'page': norm(open(U + 'page/page.src.html', encoding='utf-8').read())}
bad = 0
for q, f, where in Q:
    if norm(q) not in text(f): bad += 1; print('NOT IN ITS SOURCE: %s  (%s)' % (q[:70], f.split('/')[-2] + '/' + f.split('/')[-1]))
    if norm(q) not in W[where]: bad += 1; print('NOT IN THE WORDS (%s): %s' % (where, q[:70]))
print('CHECK OF THE QUOTATIONS: %d quotations, %d faults' % (len(Q), bad)); sys.exit(1 if bad else 0)
