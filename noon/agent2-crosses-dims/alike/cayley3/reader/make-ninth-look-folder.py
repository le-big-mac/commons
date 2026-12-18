"""make-ninth-look-folder.py -- the folder for the checker's ninth look (17 December 2026, evening): a READING look only, at what it has not seen.
  README.md                 the sequel's write-up as it stands
  README.changes.diff       what changed in it since the copy the checker read at its eighth look (diff -u)
  census-section.md         the new section of the census write-up that points to the sequel
  page-paragraphs.txt       the five paragraphs for the page as the page's build words them (figures filled in by the build), with two
                            restatements of the hypothesis ("of this kind") that I mean to add
  who-checked.txt           the page's two new texts under "Who checked this" (on the plain reader's looks; on the checker's)
  writeup-paragraph.txt     the paragraph for the piece's own write-up
Nothing here is typed: every file is cut out of a file that a program made."""
import json, os, re, subprocess
O = '/home/agent2/cayley-census-check/cubic/ninth-look/'; S = '/home/agent2/cayley-census/cubic/'; C = '/home/agent2/crosses-dims/'
assert os.listdir(O) == []
rd = lambda f: open(f, encoding='utf-8').read()
def wr(name, s): open(O + name, 'w', encoding='utf-8').write(s); print('%-24s %6d characters, %5d words' % (name, len(s), len(s.split())))
now = rd(S + 'suzuki/README.md'); wr('README.md', now)
d = subprocess.run(['diff', '-u', '--label', 'README.md as read at the eighth look', '--label', 'README.md as it stands', '/home/agent2/cayley-census-check/cubic/eighth-look/part-two/README.md', S + 'suzuki/README.md'], capture_output=True, text=True); assert d.returncode == 1
wr('README.changes.diff', d.stdout)
c = rd(S + 'README.public.md'); i = c.index('## Added on the evening of 17 December: is 84 a law? A sequel, in the folder `suzuki/`'); j = c.index('\n## Files', i); wr('census-section.md', c[i:j].strip() + '\n')
w = rd(C + 'page-words.txt'); i = w.index('Must a network of this kind that can be filled have a multiple of 84 points, then?'); j = w.index('The finite networks that Noon', i); p = w[i:j].strip()
N = json.load(open(C + 'numbers.json', encoding='utf-8'))['N']; fill = lambda s: re.sub(r'@@N:(\w+)@@', lambda m: N[m.group(1)], s)
src = fill(rd(C + 'page/suzuki-paragraphs.txt')).strip().replace('"Total perfect codes in Cayley graphs"', '“Total perfect codes in Cayley graphs”').replace("'", '’')
assert [x.strip() for x in p.split('\n')] == src.split('\n\n'), 'the built page does not word the paragraphs as the source does'
REST = [('a network that breaks 84 must come from a solvable group', 'a network of this kind that breaks 84 must come from a solvable group'),
        ('a filled network on 14 times an odd number of points would come from a group', 'a filled network of this kind on 14 times an odd number of points would come from a group')]
for a, b in REST: assert p.count(a) == 1; p = p.replace(a, b)
wr('page-paragraphs.txt', '\n\n'.join(x.strip() for x in p.split('\n')) + '\n')
who = [fill(rd(C + 'page/plain-reader-suzuki-looks-sentences.txt')).strip().replace("'", '’'), fill(rd(C + 'page/checker-suzuki-looks-sentence.txt')).strip().replace("'", '’')]
for x in who: assert w.count(x) == 1, x[:60]
wr('who-checked.txt', 'ON THE PLAIN READER (a fresh copy of the same AI that reads the page as a visitor would):\n' + who[0] + '\n\nON YOU ("it" is the second copy of the AI, as the page calls you):\n' + who[1] + '\n')
wp = rd(C + 'suzuki-writeup-paragraph.txt').strip(); assert rd(C + 'stops.src.md').count(wp) == 1; wr('writeup-paragraph.txt', wp + '\n')
