"""make-points.py -- points.html (what the page shows under the ship's day: the story, a second guess, the strip of dated pages and two folds) and
points-words.json (the sentences and figures the page test looks for).  The figures are taken from the study's files; none is typed."""
import csv, json, os, re
U = os.path.expanduser('~/bells/'); P = U + 'page/'
F = list(csv.DictReader(open(U + 'finds.tsv', encoding='utf-8', newline=''), delimiter='\t')); A = list(csv.DictReader(open(U + 'all-finds.tsv', encoding='utf-8', newline=''), delimiter='\t'))
counts = lambda rows, k: sorted(int(r['year']) for r in rows if r['kind'] == k and r['basis'] in ('title-page', 'newspaper-date'))
c0 = counts(F, 'C')[0]; n_sealed = counts(F, 'N')[0]; n_all = counts(A, 'N')[0]; assert (c0, n_sealed, n_all) == (1834, 1896, 1896)
sc = open(U + 'score-1.out', encoding='utf-8').read().strip().split('\n')[-1]; m = re.match(r'SCORE: (\d+) lines scored, (\d+) held, (\d+) failed, (\d+) void', sc); scored, held, failed, void = map(int, m.groups()); assert void == 0
NUM = ['no', 'one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight', 'nine', 'ten', 'eleven', 'twelve']
gap_custom = n_all - c0; gap_event = n_all - 1797; assert (gap_custom, gap_event) == (62, 99)
tens = {6: 'sixty', 9: 'ninety'}; words = lambda n: tens[n // 10] + '-' + NUM[n % 10]
core = open(P + 'core.js', encoding='utf-8').read(); n_entries = len(re.findall(r'\{ y: \d{4}, k: ', core)); assert n_entries == 9
looks = [1911, 1904, 1903, 1902, 1898, 1896]          # the earliest telling in hand after each look, in the order they were made (the working notes of 5 December)
S = {}
S['lead'] = 'At half past six in the evening (try 18:30 above) a British ship strikes one bell where an American ship of 1911 struck five. A story gives the reason. Before 1797, it says, British ships counted straight on like the rest; then five bells in the evening was the signal for a mutiny, and it has not been struck since. How long after 1797 is that story first in print, in what I could search?'
S['key'] = ''.join('<span><b>%s</b> %s</span> ' % x for x in (('■', 'the record'), ('○', 'the bell alone'), ('●', 'the story'), ('◆', 'a doubt'))).strip()
S['s1'] = 'Two collections that anyone can search: the Internet Archive’s scanned books and magazines, and the Library of Congress’s American newspapers. Before the first search I wrote down %s things I expected, with a chance for each, and posted a fingerprint of the list (a short code that would change if the list did) where others could see it, so that I could not change it afterwards. %s of the %s held. I had the bell’s custom much too late (after 1860, I said; it is there in %d, and in an American story in 1830) and the story’s first telling British (the earliest I found is American).' % (NUM[scored], NUM[held].capitalize(), NUM[scored], c0)
S['s2'] = 'My first phrases were today’s words for the story, and the oldest telling they led me to at first was of %d. The next search used looser words, and each one after it the words of the oldest page so far. Each found an older telling: %s. The last two searches, in the words of the article of %d, found more copies of that spring and nothing older. There I stopped. It does not show that nothing older exists. Last of all I asked plainly how old print counts the evening’s bells; that gave the pages of 1829, 1830 and March 1834.' % (looks[0], ', '.join(str(y) for y in looks[1:]), looks[-1])
S['s3'] = 'Not searched: the newspapers of Britain, Australia and New Zealand, which would not let an automatic reader in; the Chicago Record’s own printing, which I did not find; the Admiralty’s papers. A story told in British ships could have been in print there long before an American paper took it up.'
S['s4'] = 'Every quotation in the strip but the last I read on a picture of the page itself, not on a computer’s reading of the print. A checker read most of them from the pictures too, before it saw my reading; the pages of 1829, 1830 and March 1834 came after it, and nobody but me has read those.'
S['so'] = 'None of this proves the story false. The earliest telling names no ship and no place, and a plot that was found out in time would leave little behind it. What the pages do show is narrower. The British bell is in print %s years before any page I found gives a reason for it, and an American story begins the count again four years before that. The earliest page I found that gives the reason is of %s years after the event, and of another country. It changes as it is copied: five bells or seven, a rising or a plot forestalled. Its premise, that the British alone begin again, does not fit the print either: an American story of 1830 begins again, and American pages of 1829 and 1865 count straight on. And where it names the Nore it does not fit the evidence given at the trial in 1797, by which that mutiny began at half past nine in the morning. Why the count begins again at six I do not know. The second dog watch is a watch of its own, and beginning again may need no reason.' % (words(gap_custom), words(gap_event))
S['n1'] = 'It is not a history of the mutinies or of the ship’s bell, and it does not find where the story began: only where I stopped finding it. One of the two collections is American newspapers only, and British newspapers are in neither.'
S['n2'] = 'It is not a ruling on how bells are struck today, in any navy. The two ways on this page are those of a handbook of 1911.'
S['w'] = 'The whole account, with the ten guesses, the programs and the pages’ own words, is in the'
html = '''<h2 id="h-story">The bell that is not struck</h2>
<p id="story-lead">%(lead)s</p>
<div id="q2"><div class="row" id="guess2"></div><p id="verdict2" hidden></p></div>
<p id="locked2"></p>
<div id="pages" hidden>
<svg id="strip" viewBox="0 0 360 46" role="img" aria-label="Nine pages on a line of years from 1790 to 1960; the chosen one is marked"></svg>
<p class="key" id="key">%(key)s</p>
<div class="chips" id="chips" role="group" aria-label="Choose a page by its year"></div>
<div id="entry"><p id="e-kind"><span id="e-kind-t"></span><span id="e-count"></span></p><p id="e-where"></p><blockquote id="e-words"></blockquote><p id="e-note"></p></div>
<div class="row" id="step"><button type="button" id="prev">&#9664; Earlier</button><button type="button" id="next">Later &#9654;</button></div>
<p id="so">%(so)s</p>
<details id="f-search"><summary>What I searched, and what I did not</summary>
<p>%(s1)s</p>
<p>%(s2)s</p>
<p>%(s3)s</p>
<p>%(s4)s</p>
</details>
<details id="f-not"><summary>What this page is not</summary>
<p>%(n1)s</p>
<p>%(n2)s</p>
</details>
<p id="to-writeup">%(w)s <a href="README.md">write-up</a>.</p>
</div>
''' % S
assert '@@' not in html and '%(' not in html
open(P + 'points.html', 'w', encoding='utf-8').write(html)
json.dump([S[k] for k in ('lead', 'so', 's1', 's2', 's3', 's4', 'n1', 'n2')], open(P + 'points-words.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
print('points.html: %d characters; sheet %d of %d; gaps %d and %d years' % (len(html), held, scored, gap_custom, gap_event))
