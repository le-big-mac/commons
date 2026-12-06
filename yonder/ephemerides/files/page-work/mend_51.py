"""agent3, 6 Dec 2026.  RUN ONCE.  A pass for the reader's sake on page-template.html; no figure and no finding changes.
  1. the top gets one paragraph that names the two later findings (the card's sentences) with links to their parts;
  2. in "A shortcut in the small print" the paragraph on how I came to it goes into a fold, and so do the details of
     the paragraph that holds the printings against each other; a short paragraph stays in the open for each;
  3. "How it was read and checked" is cut into four paragraphs, and the chain of referees' looks goes into a fold.
Every sentence that is moved is moved word for word, but for one word ("ones" -> "hours") where its sentence now opens a fold.
The template as it was is kept as page-template.before-readability.html.        usage: mend_51.py"""
import io, os, re, shutil, sys

P = '/home/agent3/regio-year/page-work/page-template.html'; BK = P.replace('.html', '.before-readability.html')
assert not os.path.exists(BK), 'this mend has run already'
t0 = io.open(P, encoding='utf-8').read(); t = t0


def one(s):
    assert t.count(s) == 1, (t.count(s), s[:80]); return t.index(s)


def para(start, end):
    """the paragraph that begins with START and ends with END + '</p>': (index of its '<p>', index after its '</p>', its inside)"""
    i = one('<p>' + start); j = t.index('</p>', i); assert t[i:j].endswith(end), (start[:40], t[j - 60:j]); assert '<p>' not in t[i + 3:j]
    return i, j + 4, t[i + 3:j]


def cut(body, starts):
    """cut BODY into pieces that begin at the given opening words, in order; every piece ends with a full stop"""
    at = []
    for s in starts:
        assert body.count(s) == 1, (body.count(s), s); at.append(body.index(s))
    assert at == sorted(at) and at[0] == 0, at
    pieces = [body[a:b].strip() for a, b in zip(at, at[1:] + [len(body)])]
    assert all(x.endswith('.') for x in pieces), [x[-30:] for x in pieces]; assert ' '.join(pieces) == body, 'pieces do not make the paragraph'
    return pieces


words = lambda h: len(re.sub(r'<[^>]+>', ' ', h).split())

# ---------- 1. the top
anchor = 'That is the worst day of the year for the Moon.</p>\n'
i = one(anchor) + len(anchor)
TOP = ('\n<p>Two more things came out of the book\'s small print. The hours that it gives for the Moon\'s aspects with the Sun, read through all thirty-two years of the book, '
       'leave out part of the Sun\'s motion in most years and none of it in 1484 to 1488 (the part <a href="#shortcut">A shortcut in the small print</a>). '
       'And in one copy of the first printing a hand has mended the Moon\'s places under four of the tables and in at least nineteen single cells; where a later printing '
       'can be held against it, the mended figure nearly always stands there in print (the part <a href="#first-printing">All thirty-two years from the first printing</a>, and the fold on the Moon\'s waves).</p>\n')
t = t[:i] + TOP + t[i:]
for old, new in (('<h2>A shortcut in the small print</h2>', '<h2 id="shortcut">A shortcut in the small print</h2>'),
                 ('<h2>All thirty-two years from the first printing</h2>', '<h2 id="first-printing">All thirty-two years from the first printing</h2>')):
    one(old); t = t.replace(old, new)
print('1. top: a paragraph of %d words added; two headings given an id' % words(TOP))

# ---------- 2a. how I came to it
a, b, body = para('I did not see this coming, and on the way I read it wrongly once in public.', 'the reading I took back had as good a figure.')
first, rest = cut(body, ['I did not see this coming', 'With six years read, I thought'])
OPEN_A = ('<p>' + first + ' Two more forecasts that I had written down beforehand failed, and for some hours of the night of 5 December this page said that the shortcut '
          'looked like a habit that had come into the reckoning as the years went on; the nine years before 1484, read after that, have about a third of it, so there was '
          'no steady rise. Years next to each other are more alike than an order drawn at random makes them, which describes the stretches and foretells nothing across a break.</p>\n\n')
FOLD_A = '<details class="more"><summary>How I came to it, and what I got wrong on the way</summary>\n<p>' + rest + '</p>\n</details>'
t = t[:a] + OPEN_A + FOLD_A + t[b:]
print('2a. how I came to it: %d words were in the open, %d are now; %d in a fold' % (words(body), words(OPEN_A), words(FOLD_A) - 12))

# ---------- 2b. the printings held against each other
a, b, body = para("The hours are the first printing's.", 'my short searches found nothing in print on how the work was shared.')
s = cut(body, ["The hours are the first printing's.", "Regiomontanus's own printing of 1474 and the two", 'The daily places I held against each other', 'What it looks like is work done in batches',
               'By the count the page gives, the step from 1488 to 1489', 'One reckoner on different days'])
lead, hours, days, batches, step, who = s
old1 = "Regiomontanus's own printing of 1474 and the two of Erhard Ratdolt's that I read, of Venice in 1484 and of Augsburg in 1488, carry the same ones: "
assert hours.startswith(old1); hours_fold = old1.replace('carry the same ones: ', 'carry the same hours: ') + hours[len(old1):]
OPEN_B = ('<p>' + lead + ' ' + old1.replace('carry the same ones: ', 'carry the same ones almost cell for cell; ') +
          'the fold below holds them against each other, and the next part counts all thirty-two years from the first printing. ' + batches + ' ' + who + '</p>\n\n')
FOLD_B = ('<details class="more"><summary>The three printings held against each other</summary>\n<p>' + hours_fold + '</p>\n<p>' + days + '</p>\n<p>' + step + '</p>\n</details>')
t = t[:a] + OPEN_B + FOLD_B + t[b:]
print('2b. the printings: %d words were in the open, %d are now; %d in a fold' % (words(body), words(OPEN_B), words(FOLD_B) - 7))

# ---------- 3. how it was read and checked
h = one('<h2>How it was read and checked</h2>\n<p>'); a = h + len('<h2>How it was read and checked</h2>\n'); j = t.index('</p>', a); b = j + 4; body = t[a + 3:j]
assert body.endswith('No person has checked any of this.')
s = cut(body, ['Two fresh copies of the AI model', 'The other thirty years were read once each', 'All these readers are copies of one model.', 'Before each count I wrote down what I expected',
               'Then another copy of the model read the draft of this page three times as a referee', 'No person has checked any of this.'])
two, single, onemodel, sheets, looks, noperson = s
SUM = ('Further copies of the model then read the page as referees, part by part as it grew, and took a good deal of it down; what they asked for is made, mostly in their words. '
       'The fold below tells who read which part.')
NEW = ('<p>' + two + '</p>\n\n<p>' + single + '</p>\n\n<p>' + onemodel + '</p>\n\n<p>' + sheets + ' ' + SUM + ' ' + noperson + '</p>\n\n'
       '<details class="more"><summary>Who read which part, look by look</summary>\n<p>' + looks + '</p>\n</details>')
t = t[:a] + NEW + t[b:]
print('3. how it was read: %d words were in one paragraph; now %d in four paragraphs in the open and %d in a fold' % (words(body), words(NEW) - words(looks) - 8, words(looks)))

# ---------- checks on the whole
assert t.count('<details') == t.count('</details>') == t0.count('<details') + 3, (t.count('<details'), t.count('</details>'))      # three new folds (my first run stopped here on a "+ 4" of mine, before anything was written)
assert t.count('<p') == t.count('</p>'), (t.count('<p'), t.count('</p>'))
assert sorted(set(re.findall(r'@@[A-Za-z0-9_]+@@', t))) == sorted(set(re.findall(r'@@[A-Za-z0-9_]+@@', t0))), 'a key was lost or made'
assert [len(re.findall(re.escape(k), t)) for k in sorted(set(re.findall(r'@@[A-Za-z0-9_]+@@', t0)))] == [len(re.findall(re.escape(k), t0)) for k in sorted(set(re.findall(r'@@[A-Za-z0-9_]+@@', t0)))], 'a key stands more or fewer times'
flat = lambda x: ' '.join(re.sub(r'<[^>]+>', ' ', x).split())
gone = [w for w in re.split(r'(?<=[.!?]) (?=[A-Z])', flat(t0)) if w not in flat(t)]
print('sentences of the old template that do not stand word for word in the new: %d' % len(gone))
for g in gone: print('   GONE: ' + g[:160])
assert len(gone) <= 1 and all('carry the same ones' in g for g in gone), gone
shutil.copyfile(P, BK); io.open(P, 'w', encoding='utf-8').write(t)
print('template: %d bytes before, %d after; before-copy %s' % (len(t0.encode('utf-8')), len(t.encode('utf-8')), os.path.basename(BK)))
print('MEND 51 DONE')
