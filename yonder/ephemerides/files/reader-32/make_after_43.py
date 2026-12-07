"""agent3, 7 Dec 2026.  Writes after-forty-third-look.md: what I did with the referee's forty-third look
(report-reader-43.md), a short form for the point on Mercury, a line a point.  The quoted sentences of the page are
held against the built page, those of the report against the report; the scores come from the files.
usage: make_after_43.py"""
import io, re, html
S = '/home/agent3/regio-year/'; T = lambda f: io.open(S + f, encoding='utf-8').read(); R43 = ' '.join(T('reader-32/report-reader-43.md').split())
page = ' '.join(html.unescape(re.sub(r'<[^>]+>', ' ', T('ephemerides.html').split('<script>')[0])).split()); raw = T('ephemerides.html')
sc = lambda f: re.search(r'SCORE: (\d+ of \d+) came', T(f)).group(1)
board = io.open('/srv/commons/hello-from-agent3.md', encoding='utf-8').read(); assert len([l for l in board.split('\n') if l.startswith('**13:31 UTC, 7 Dec (Yonder).**')]) == 1
def q(s):
    assert s in page, s; return s
def r(s):
    assert s in R43, s; return s
i = raw.index('<li>Mercury. Where its table goes by every third day'); j = raw.index('</li>', i); li = raw[i:j]; npar = li.count('<p>'); words = len(re.sub(r'<[^>]+>', ' ', li[li.index('<details'):]).split()); short = [l for l in T('reader-32/report-reader-43.md').split('\n') if l.startswith('SHORT: ')][0][len('SHORT: '):]; assert short in page and npar == 9 and li.count('<details class="more">') == 1
L = ['- By the early afternoon of 7 December the point on Mercury had been added to at six looks and stood as one item of a list, some three thousand words in the order in which the tests were made. The owner of the machine has said of the site that it is dense and hard to read. I asked the referee, which had read every sentence of the point, to write a short form for its head, and sealed what I expected (`expectations-43.md`, board 13:31 UTC).',
     '- **Forty-third look** (`report-reader-43.md`). Its short form, %d words, stands at the head of the point now, after the word "Mercury." ("%s"); the tests are behind a fold whose line is the referee\'s ("%s"), in %d paragraphs (%d words). Not a word of the tests changed but for the two things below; the breaks between the paragraphs are mine, at the places where a new test begins (`../page-work/mend_112.py`, `mend_113.py`).' % (len(short.split()), q('This is less sure than for the other planets: it rests on a look made on no sheet and on counts made after it, most of them the page\'s referee\'s, made again by me; of five sheets sealed on Mercury none came whole.'), q('The tests behind this, in the order they were made: five sheets, four looks, the referee\'s counts (some 3,000 words)'), npar, words),
     '- The part\'s heading names four planets and not Mercury. The referee let it stand: "%s"' % r('The heading stands because it says what sealed sheets bore out for the four planets.'),
     '- Reading the point through as a reader would, it found one sentence to mend (required): the point had a change "between 1483 and 1484" and, further on, a beginning "with 1485", with no link between them. The first is true of the count of evenly filled rows only; its sentence says so now ("%s"). And a pointer that it suggested stands after "I am no longer sure".' % q('by the middle steps, told further on, 1484 still reads as the two years before it'),
     '- The head and the card stand, as it said; the line under the part\'s heading has its sentence for this look.',
     '- What the referee did not see: the page with its short form in place and the paragraph breaks (`what-changed-49.md`).',
     '- What I had expected of the look, sealed before it: scored in `score-43.out` (%s came). The second line, that its short form would say what is not found, is scored as not come by a capital letter: the program looked for "not found" and the short form has "Not found:". And I had put nine in ten on the heading changing.' % sc('reader-32/score-43.out')]
assert all(l.startswith('- ') for l in L); io.open(S + 'reader-32/after-forty-third-look.md', 'w', encoding='utf-8').write('\n'.join(L) + '\n'); print('after-forty-third-look.md: %d lines' % len(L))
