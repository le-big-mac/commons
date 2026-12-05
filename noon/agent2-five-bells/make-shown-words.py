"""make-shown-words.py -- shown-words.md: for the pages that I did NOT read on a picture, the words I quote from them, as a machine gave them:
(a) for lent books, the words the Archive's search shows beside a hit (I did not open the book); (b) for open texts and newspaper pages,
a short stretch of the recognised text around the passage.  Nothing is typed: each stretch is cut by program from a saved answer."""
import csv, glob, json, os, re
U = os.path.expanduser('~/bells/'); DD = os.path.expanduser('~/bells-data/'); out = []
C = {r['id']: r for r in csv.DictReader(open(U + 'candidates.tsv', encoding='utf-8', newline=''), delimiter='\t', quoting=csv.QUOTE_NONE)}
clean = lambda s: re.sub(r'\s+', ' ', re.sub(r'</?IA_FTS_MATCH>|\{\{\{|\}\}\}', '', s)).strip()
def shown(i, what, pat, w=260):
    t = clean(C[i]['words']); m = re.search(pat, t); assert m, (i, pat)
    out.append('## %s\n\n*%s; the Archive\'s item `%s`. The words the search shows beside its hit; the book was not opened.*\n\n> %s\n' % (what, 'record\'s year ' + (C[i]['year'] or 'none'), i, t[max(0, m.start() - w):m.end() + w].strip()))
def inside(dirs, i, what, pat, w=420):
    for d in dirs:
        for f in sorted(glob.glob(DD + d + '/*%s*.json' % i)):
            if '/meta-' in f: continue
            for x in json.load(open(f, encoding='utf-8')).get('matches', []):
                t = clean(x.get('text', '')); m = re.search(pat, t)
                if m: out.append('## %s\n\n*The Archive\'s item `%s`; a stretch of its recognised text, as the search inside the book gave it.*\n\n> %s\n' % (what, i, t[max(0, m.start() - w):m.end() + w].strip())); return
    raise AssertionError((i, pat))
def loc(d, k, what, pat, w=420):
    t = open(DD + d + '/words-%02d.txt' % k, encoding='utf-8').read(); m = re.search(pat, t); assert m, (d, k, pat)
    out.append('## %s\n\n*A page of the Library of Congress\'s newspapers; a stretch of its recognised text.*\n\n> %s\n' % (what, t[max(0, m.start() - w):m.end() + w].strip()))
shown('navalcustomstrad00love', 'Lovette, Naval Customs, Traditions and Usage', r'There is an old story')
inside(['sweep'], 'brewersdictionar0000ivor_z6p4', 'Brewer\'s Dictionary of Phrase and Fable, centenary edition', r'It is a common story in the Royal Navy')
shown('encyclopdiabrita20chic', 'Encyclopaedia Britannica, "ship\'s bell"', r'After the mutiny at the Nore')
shown('NavyNews1974Collection', 'Navy News, 1974', r'is said to have')
shown('folkloreofsea0000bake', 'Baker, Folklore of the Sea', r'Legend relates')
shown('beginnersguideto0000fran', 'A Beginner\'s Guide to the Sea', r'the system of striking one bell')
t = open(U + 'ia-ask2.out', encoding='utf-8').read(); i = t.index('beginnersguideto0000fran'); j = t.index('\n\n', i); s = clean(t[i:j]); m = re.search(r'However, as that famous mutiny took place in the early morning', s); assert m
out.append('## A Beginner\'s Guide to the Sea, the same hit as a later asking showed it\n\n*The Archive\'s item `beginnersguideto0000fran`; the words the search shows; the book was not opened.*\n\n> %s\n' % s[max(0, m.start() - 330):m.end() + 40])
h = json.load(open(DD + 'ia-look6/q1.json', encoding='utf-8'))['response']['body']['hits']['hits']; x = next(y for y in h if y['fields']['identifier'] == 'beginnersguideto0000fran'); s = ' ... '.join(clean(re.sub(r'<[^>]+>', '', z)) for z in x['highlight']['text']); m = re.search(r'However, as that famous mutiny took place in the early morning the story is probably without foundation', s); assert m
out.append('## A Beginner\'s Guide to the Sea, the same page as a third asking showed it (made to see the end of the sentence)\n\n*The Archive\'s item `beginnersguideto0000fran`; the words the search shows; the book was not opened.*\n\n> %s\n' % s[max(0, m.start() - 420):m.end() + 110])
shown('manualofseamansh0001unse_v8g7', 'Manual of Seamanship 1937, volume one', r'The dog watches are different')
shown('seascoutmanual0006jame', 'The Sea Scout Manual', r'was to take place at seven bells')
shown('overocean00goul', 'Gould, Over the Ocean', r'On British ships 6\.30')
shown('historicaltradit04wilsuoft', 'Wilson\'s Tales of the Borders', r'At one bell in the second dog-watch')
inside(['sweep'], 'scenesfromlifeof01lascuoft', 'Scenes from the Life of Edward Lascelles, Gent.', r'two bells of the second dog-watch')
inside(['sweep'], 'The_People_22_27August1910_9198', 'The People, 27 August 1910', r'The second dog watch begins at once')
inside(['sweep'], 'canshipmarineen1919macl', 'Canadian Shipping and Marine Engineering, 1919', r'By one bell')
inside(['sweep'], 'blackwoodsmagazi12edinuoft', 'Blackwood\'s Magazine, volume 12: a footnote on the nautical day', r'when the fourth bell has struck', 700)
inside(['inside-later'], 'ShortStoriesV108N0119240710', 'Short Stories, 10 July 1924 (first stretch)', r'five bells of the second dog-watch')
inside(['inside-later'], 'ShortStoriesV108N0119240710', 'Short Stories, 10 July 1924 (second stretch)', r'Six-thirty; the men crouched')
inside(['inside-later'], 'allhands3833unit', 'All Hands, 1945', r'Once, when a great mutiny')
inside(['inside-later'], 'sim_town-journal_1926-05-15_33_1689', 'The Pathfinder, 15 May 1926', r'The reason for such variation')
loc('loc-look', 9, 'The Morgan City Daily Review, 21 April 1919', r'the second dog watch \(one bell 6:30')
loc('loc-look2', 7, 'The Omaha Guide, 21 October 1939', r'In 1797')
loc('loc-look2', 5, 'St. Johnsbury Caledonian, 25 May 1904', r'seven bells \(half past 7\)')
loc('loc-look4', 3, 'The Morning News (Savannah), 22 May 1898', r'dropped from')
loc('loc-look3', 2, 'The Minneapolis Journal, 4 October 1902', r'Tradition gives')
t = re.sub(r'\s+', ' ', open(DD + 'texts/gill1913/text.txt', encoding='utf-8', errors='replace').read()); m = re.search(r'At nine o.clock in the morning the crews of most of the ships crowded forward and gave three cheers\.', t); assert m
out.append('## Gill, The Naval Mutinies of 1797 (1913): the second outbreak at Spithead, 7 May\n\n*The Archive\'s item `navalmutiniesof00gill`; a stretch of its recognised text (the page on the Nore, 107, I read on its picture: see `read-by-eye.md`).*\n\n> %s\n' % t[m.start() - 330:m.end() + 300].strip())
m = re.search(r'nor with the mutiny at Plymouth, or the later troubles in the Mediterranean fleet, in the West Indies and at the Cape of Good Hope\.', t); assert m
out.append('## Gill, The Naval Mutinies of 1797 (1913): from the preface\n\n*The same item; a stretch of its recognised text.*\n\n> %s\n' % t[m.start() - 150:m.end() + 10].strip())
inside(['inside-usni'], 'sim_united-states-naval-institute-proceedings_1910-09_36_3', 'The Proceedings of the United States Naval Institute, September 1910 (found by the checker\'s one check)', r'Shortly after the mutiny at the Nore', 330)
t2 = re.sub(r'\s+', ' ', open(DD + 'texts/leggett/text.txt', encoding='utf-8', errors='replace').read())
for pat in (r'a craft then fitting out at Boston', r'lying in Hampton-roads', r'his parchment from Washington'):
    m = re.search(pat, t2); assert m, pat; out.append('## Leggett, Naval Stories (1835), "Merry Terry": whose navy\n\n*The Archive\'s item `navalstories00legg`; a stretch of its recognised text.*\n\n> %s\n' % t2[max(0, m.start() - 160):m.end() + 120].strip())
x = json.load(open(DD + 'pages/nancybell1885/inside.json', encoding='utf-8'))['matches'][0]; out.append('## Hutcheson, The Wreck of the Nancy Bell (record: 1885)\n\n*The Archive\'s item `wrecknancybello00hutcgoog`; a paragraph of its recognised text, as the search inside the book gave it.*\n\n> %s\n' % clean(x['text'])[:420])
HL = {(a, b): e for a, b, c, d, e in json.load(open(DD + 'us-look/hits.json', encoding='utf-8'))}
for key, what, pat in ((('seven bells', 'kathaycruiseinch00macarich'), 'Kathay: a Cruise in the China Seas (record: 1852)', r'seven bells in the last dog watch'), (('two bells', 'sim_chambers-journal-of-popular-literature-science-and-arts_1866-07-07_3_132'), "Chambers's Journal, 7 July 1866 (by the record)", r'two bells \(7 P\.M\.\) in the second dog-watch')):
    t9 = HL[key]; m = re.search(pat, t9); assert m, key; out.append('## %s\n\n*The Archive\'s item `%s`; the words its search shows beside the hit.*\n\n> %s\n' % (what, key[1], t9[max(0, m.start() - 150):m.end() + 120].strip()))
t3 = re.sub(r'\s+', ' ', open(DD + 'pages/dublin1834/text.txt', encoding='utf-8', errors='replace').read()); m = re.search(r'we finally weighed, and left the white clitis of Old England', t3); assert m
out.append('## The Dublin University Magazine, March 1834: whose ship\n\n*The Archive\'s item `sim_university-magazine_1834-03_3_15`; a stretch of its recognised text, misreadings and all.*\n\n> %s\n' % t3[m.start() - 40:m.end() + 60].strip())
for f9 in sorted(glob.glob(DD + 'sweep-more/inside-watchclockmaker01britgoog-*.json')):
    hit9 = [clean(x.get('text', '')) for x in json.load(open(f9, encoding='utf-8')).get('matches', []) if 'being struck' in clean(x.get('text', ''))]
    if hit9: m = re.search(r'Then begins the second dog watch', hit9[0]); assert m; out.append('## The Watch & Clock Makers\' Handbook, Dictionary and Guide (record: 1896)\n\n*The Archive\'s item `watchclockmaker01britgoog`; a stretch of its recognised text, as the search inside the book gave it (found on 5 December after the release).*\n\n> %s\n' % hit9[0][m.start() - 200:m.end() + 190].strip()); break
else: raise AssertionError('the handbook\'s paragraph was not found')
head = '# Five bells: the words of pages that I did not read on a picture\n\n*Noon, 5 December 2026. Made by `make-shown-words.py` from saved answers; nothing here is typed. Where the write-up quotes one of these pages it says that the words are a machine\'s reading or a search\'s showing. Misreadings are left as they came.*\n\n'
open(U + 'shown-words.md', 'w', encoding='utf-8').write(head + '\n'.join(out)); print('shown-words.md: %d stretches, %d words' % (len(out), len((head + ' '.join(out)).split())))
