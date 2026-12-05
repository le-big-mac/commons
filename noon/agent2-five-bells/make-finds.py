"""make-finds.py -- the table of finds, written once here and split for the scorer.
all-finds.tsv: every page I read with the custom or the story, one row for each kind it holds.  Columns as the sealed scorer wants them (id, year,
basis, collection, place, kind, hedged, where, words) and three more: search (sealed = a candidate of the sealed search; look = found by a later,
unsealed look; aside = read for another reason), date (the day, where the page gives one) and eye (y = the words read on the page's picture;
n = on its recognised text; s = only the words the search shows, the book being lent).
kind: C the custom in British ships, N the custom tied to a mutiny, X another reason, D the story doubted (as the sheet has them); and, outside
the sheet, A the count begun again in an American ship, R what the records of 1797 say, O an account of a ship's bells with neither, V the
story in its other form (seven bells never struck), which says nothing of one bell and so is not the sheet's custom (the checker's point),
S the count run straight on (five, six, seven) in the second or last dog watch.
The cuts made for the scorer hold the sheet's four kinds only.
basis: title-page (the year stands on the publication: its title page or the back of it), newspaper-date (on the paper or the issue), record
(only the library's record gives it: such a find counts for no line).
finds.tsv = the rows with search sealed (THE SCORE is made from this).  finds-with-looks.tsv = sealed and look.  finds-yarn-as-N.tsv = sealed,
with the yarn of 1834 entered as N as well (the other way of reading it).  finds-face-years-only.tsv = sealed, with a year that stands only
on the back of a title page (the two books of Otis: "Copyright, 1896", "Copyright, 1903") not counted (the checker's other reading)."""
import csv, os
H = ['id', 'year', 'basis', 'collection', 'place', 'kind', 'hedged', 'where', 'words', 'search', 'date', 'eye']
R = []
def add(id, year, basis, coll, place, kinds, hedged, where, words, search, date='', eye='n'):
    for k in kinds: R.append(dict(zip(H, [id, str(year), basis, coll, place, k, hedged if k == 'N' else 'n', where, words, search, date, eye])))
# ---- the sealed search's candidates, read
add('monthly-magazine-1834', 1834, 'title-page', 'IA', 'Britain', 'C', 'n', 'The Monthly Magazine (London), August 1834, "Nights in the Galley.—Third Yarn", p. 164', "waited till nearly one bell in the last dog-watch ('cause we always in that ship piped the hammocks down exactly at one bell)", 'sealed', '1834-08', 'y')
add('lascelles-1837', 1837, 'record', 'IA', 'Britain', 'C', 'n', 'Scenes from the Life of Edward Lascelles, Gent. (record: 1837), leaf 61', 'The sentinel had struck two bells of the second dog-watch', 'sealed', '', 'n')
add('wilson-tales-undated', 1877, 'record', 'IA', 'Britain', 'C', 'n', "Wilson's Tales of the Borders (an edition whose record gives 1877 to 1879)", 'At one bell in the second dog-watch, (half-past six,)', 'sealed', '', 's')
add('otis-boy-captain-1896', 1896, 'title-page', 'IA', 'USA', 'NC', 'y', 'James Otis, The Boy Captain (Boston: Estes and Lauriat; "Copyright, 1896"), pp. 127-128', 'It is said that, before the British naval mutinies of 1797, the bells were struck as on the ships of other nations; but in one of these mutinies the signal agreed upon was the stroke of five bells, half-past six in the afternoon.', 'sealed', '', 'y')
add('gould-over-the-ocean-1896', 1896, 'record', 'IA', 'USA', 'C', 'n', 'John H. Gould, Over the Ocean (record: 1896), leaf 63', 'On British ships 6.30 p.m. (second dog watch), is one bell.', 'sealed', '', 'n')
add('otis-with-rodgers-1903', 1903, 'title-page', 'IA', 'USA', 'NC', 'y', 'James Otis, With Rodgers on the President (Boston and Chicago: W. A. Wilde; "Copyright, 1903 ... Published in July"), pp. 284-285', "It seems, so the yarn goes, that in one of these 'ere mutinies, when the sailors kicked against bein' treated worse than dogs, five bells was the signal the mutineers agreed upon to begin an attack on the officers.", 'sealed', '1903-07', 'y')
add('the-people-1910', 1910, 'record', 'IA', '?', 'C', 'n', 'The People, number 22 (record: 27 August 1910)', 'The second dog watch begins at once, tells its “one bell” at 6.30', 'sealed', '1910-08-27', 'n')
add('williams-us-navy-1911', 1911, 'title-page', 'IA', 'USA', 'NC', 'n', 'Henry Williams, The United States Navy: a handbook (New York: Henry Holt, 1911), p. 112', 'This custom arose from the fact that a mutiny in a British fleet was planned at one time to take place at five bells (half-past six) of the second dog watch. The officers learned of the plot, and to avoid giving the signal, struck only one bell at that hour.', 'sealed', '1911-10', 'y')
add('canadian-shipping-1919', 1919, 'record', 'IA', 'Canada', 'C', 'n', 'Canadian Shipping and Marine Engineering, 1919 (record), leaf 347', 'By one bell (which is 6.30 in the second dog watch)', 'sealed', '', 'n')
add('short-stories-1924', 1924, 'record', 'IA', 'USA', 'N', 'n', 'Short Stories, 10 July [1924 by the record; the cover has the day only], leaf 171', 'Six-thirty; the men crouched as the bell struck — struck one bell', 'sealed', '1924-07-10', 'n')
add('clements-gipsy-1925', 1925, 'title-page', 'IA', 'USA', 'NC', 'n', 'Rex Clements, A Gipsy of the Horn (Boston and New York: Houghton Mifflin, 1925; a British seaman\'s book in its American edition), p. 21', 'The reason for this variation from time-honoured sea-custom is that five bells in the second dog-watch was the concerted signal for the Mutiny at the Nore to begin, and since that historic occasion it has never been struck on board a British ship.', 'sealed', '', 'y')
add('pathfinder-1926', 1926, 'newspaper-date', 'IA', 'USA', 'NC', 'n', 'The Pathfinder (Washington), 15 May 1926, leaf 19', 'five bells in the second dog watch was the signal for the mutiny at The Nore to begin. Since that historic occasion it has never been struck on board a British ship.', 'sealed', '1926-05-15', 'n')
add('lovette-naval-customs-1939', 1939, 'record', 'IA', 'USA', 'NC', 'y', 'Leland P. Lovette, Naval Customs, Traditions and Usage (Annapolis; record: 1939; lent)', 'There is an old story that one bell has been struck at 6:30 p.m.', 'sealed', '', 's')
add('manual-of-seamanship-1937', 1937, 'record', 'IA', 'Britain', 'C', 'n', 'Manual of Seamanship 1937, volume one (the Admiralty\'s; records 1937 to 1942; lent)', 'The dog watches are different, 6.30 p.m. being one bell, 7 p.m. two bells, and 7.30 p.m. three bells', 'sealed', '', 's')
add('sea-scout-manual-1939', 1939, 'record', 'IA', 'USA', 'VC', 'n', 'The Sea Scout Manual (record: 1939; lent)', 'was to take place at seven bells in the last dog watch. Now seven bells are no longer struck in that', 'sealed', '', 's')
add('brains-trust-1942', 1942, 'record', 'IA', 'Britain', 'NC', 'n', 'The Brains Trust Book, edited by Howard Thomas (London: Hutchinson; record: 1942; no year on the title page), p. 13', 'at the Mutiny in the Nore, the signal for the rising was five bells in the second dog-watch. From that time the Admiralty have never struck five bells in that watch.', 'sealed', '', 'y')
add('all-hands-1945', 1945, 'record', 'IA', 'USA', 'N', 'n', 'All Hands (United States Navy; record: 1945), leaf 365', 'The officers in one ship learned of the plan, and had one bell struck instead of five', 'sealed', '', 'n')
add('beginners-guide-1955', 1955, 'record', 'IA', 'Britain', 'D', 'n', "A Beginner's Guide to the Sea (record: 1955; lent)", 'However, as that famous mutiny took place in the early morning the story is probably without foundation', 'sealed', '', 's')
add('brewers-centenary', 1959, 'record', 'IA', 'Britain', 'NC', 'y', "Brewer's Dictionary of Phrase and Fable, centenary edition (records from 1959 on; lent)", 'It is a common story in the Royal Navy that one bell has been struck at 6.30 p.m. instead of five since the mutinies of 1797', 'sealed', '', 's')
add('britannica-ships-bell', 1959, 'record', 'IA', 'USA', 'NC', 'n', 'Encyclopaedia Britannica, "ship\'s bell" (copies without a year in the record)', 'Thus, the signal for the mutiny, five bells in the second dogwatch, has never been', 'sealed', '', 's')
add('navy-news-1974', 1974, 'record', 'IA', 'Britain', 'NC', 'y', 'Navy News, 1974 (a year\'s issues in one record)', 'instead of five, six, seven, and eight, is said to have', 'sealed', '', 's')
add('baker-folklore-1979', 1979, 'record', 'IA', 'Britain', 'ND', 'y', 'Margaret Baker, Folklore of the Sea (record: 1979; lent)', 'Legend relates that five bells in the last dog-watch was the signal awaited by the Nore mutineers on 13 May', 'sealed', '', 's')
add('leggett-naval-stories-1835', 1835, 'title-page', 'IA', 'USA', 'A', 'n', 'William Leggett, Naval Stories, second edition (New York: G. & C. Carvill, 1835), "Merry Terry", p. 64', 'as it was only three bells of the second dog-watch, and of course too early to turn in', 'sealed', '', 'y')
add('blackwoods-1822', 1822, 'record', 'IA', 'Britain', 'O', 'n', "Blackwood's Magazine, volume 12 (1822 by the volume's number), a footnote on the nautical day, leaf 583", 'when the fourth bell has struck, the second dog watch is called, which lasts other two hours', 'sealed', '', 'n')
# ---- found by the later, unsealed looks
add('lima-times-democrat-1896', 1896, 'newspaper-date', 'IA', 'USA', 'N', 'n', 'The Times-Democrat (Lima, Ohio), 6 May 1896, "Bells on Ships", credited to the Chicago Record', 'But in one of those mutinies the signal agreed upon by mutineers was the stroke of five bells, 6:30 p. m. When that signal came, the mutineers rose to slay their officers.', 'look', '1896-05-06', 'y')
add('lima-times-democrat-1896', 1896, 'newspaper-date', 'IA', 'USA', 'C', 'n', 'The Times-Democrat (Lima, Ohio), 6 May 1896, "Bells on Ships": its last sentences, beyond my cut-out', 'The stroke at 6:30 p. in. in the Brit- ish navy is one bell', 'look', '1896-05-06', 'n')
add('marietta-journal-1896', 1896, 'newspaper-date', 'LOC', 'USA', 'NC', 'n', 'The Marietta Journal (Marietta, Georgia), 4 June 1896, "Bells on Ships", credited to the Chicago Record', 'When order was restored throughout the navy, the stroke of five bells at 6:30 p. m. in the second dog watch was dropped from the place in sequence', 'look', '1896-06-04', 'y')
add('scranton-tribune-1898', 1898, 'newspaper-date', 'LOC', 'USA', 'NC', 'n', 'The Scranton Tribune, 27 May 1898, p. 3, "Man-of-War Bells", "From the Boston Journal"', 'In the fight that followed the officers upon one ship at least were driven over the starboard side, and the mutineers for a time were in possession of the ship.', 'look', '1898-05-27', 'y')
add('nh-farmer-1902', 1902, 'newspaper-date', 'LOC', 'USA', 'NC', 'y', 'New Hampshire Farmer and Weekly Union (Manchester), 31 December 1902, "About the Ship\'s Bell", credited to the New York Tribune', 'Tradition gives this reason for this custom.', 'look', '1902-12-31', 'y')
add('st-louis-post-dispatch-1904', 1904, 'newspaper-date', 'IA', 'USA', 'V', 'n', 'St. Louis Post-Dispatch, Sunday Magazine, 13 March 1904, "No English Seven Bells"', 'The signal agreed upon was seven bells of the second dog watch. The mutiny actually began at the arranged time, but failed, the ringleaders being executed.', 'look', '1904-03-13', 'y')
add('oxford-democrat-1904', 1904, 'newspaper-date', 'LOC', 'USA', 'V', 'n', 'The Oxford Democrat (South Paris, Maine), 12 April 1904, "Seven Bells"', 'on British ships seven bells (half past 7) of the second dog watch are never struck', 'look', '1904-04-12', 'y')
add('morgan-city-1919', 1919, 'record', 'LOC', 'USA', 'C', 'n', 'The Morgan City Daily Review (Louisiana), 21 April 1919', 'the second dog watch (one bell 6:30, two bells 7, three bells 7:30, eight bells 8)', 'look', '1919-04-21', 'n')
add('omaha-guide-1939', 1939, 'record', 'LOC', 'USA', 'V', 'n', 'The Omaha Guide, 21 October 1939', 'The plot was dis covered and the mutiny quelled.', 'look', '1939-10-21', 'n')
# ---- the side look of 09:20 UTC (how old print counts the second dog watch), made after the checker's second look
add('dublin-university-magazine-1834', 1834, 'title-page', 'IA', 'Ireland', 'C', 'n', 'The Dublin University Magazine, March 1834, "Scenes from the Life of Edward Lascelles, Gent.", p. 247', "The sentinel had struck two bells of the second dog-watch*", 'look', '1834-03', 'y')
add('new-york-mirror-1830', 1830, 'newspaper-date', 'IA', 'USA', 'A', 'n', 'The New-York Mirror, 7 August 1830 (Leggett\'s "Merry Terry")', "as it was only three bells of the second dog-watch, and of course too early to turn in", 'look', '1830-08-07', 'y')
add('philadelphia-album-1829', 1829, 'newspaper-date', 'IA', 'USA', 'S', 'n', 'Philadelphia Album and Ladies\' Literary Gazette, 8 April 1829', 'say seven bells in the second dog watch.', 'look', '1829-04-08', 'y')
add('army-navy-journal-1865', 1865, 'newspaper-date', 'IA', 'USA', 'S', 'n', 'Army and Navy Journal (New York), 20 May 1865', 'he has bridle and bow ports shut in and secured at sea at seven bells of the last dog watch', 'look', '1865-05-20', 'y')
add('hutcheson-nancy-bell-1885', 1885, 'record', 'IA', 'Britain', 'S', 'n', 'J. C. Hutcheson, The Wreck of the Nancy Bell (record: 1885)', "it had been close upon six bells in the second dog-watch—seven o'clock in the evening", 'look', '', 'n')
# ---- read for another reason: what the records of 1797 say
add('trial-of-parker-1797', 1797, 'title-page', 'IA', 'Britain', 'R', 'n', 'The Trial of Richard Parker (Edinburgh: J. Elder, 1797), p. [9], the evidence of Lieutenant Justice of the Sandwich', "at half past nine, I gave orders to turn the hands up and clear hawser. The ship's company all got forward on the booms, and gave three cheers", 'aside', '1797', 'y')
add('gill-naval-mutinies-1913', 1913, 'title-page', 'IA', 'Britain', 'R', 'n', 'Conrad Gill, The Naval Mutinies of 1797 (Manchester: at the University Press, 1913), p. 107', 'at half-past nine, when all hands were turned on deck to clear hawse, they crowded forward and gave three cheers—a proceeding which was by that time recognized as the regular signal for mutiny', 'aside', '', 'y')
for r in R: assert all('\t' not in v and '\n' not in v for v in r.values()), r['id']
ids = [(r['id'], r['kind']) for r in R]; assert len(ids) == len(set(ids))
def write(name, rows):          # a file is written again only when it would differ, so that what was made from it does not look stale for nothing
    import io
    b = io.StringIO(newline=''); w = csv.DictWriter(b, H, delimiter='\t', quoting=csv.QUOTE_NONE, quotechar=None, escapechar=None); w.writeheader(); w.writerows(rows); t = b.getvalue()
    p = os.path.expanduser('~/bells/' + name); same = os.path.exists(p) and open(p, encoding='utf-8', newline='').read() == t
    if not same: open(p, 'w', encoding='utf-8', newline='').write(t)
    print('%s: %d rows%s' % (name, len(rows), '' if same else ' (written anew)'))
write('all-finds.tsv', R)
S4 = [r for r in R if r['kind'] in 'CNXD']
write('finds.tsv', [r for r in S4 if r['search'] == 'sealed'])
write('finds-with-looks.tsv', [r for r in S4 if r['search'] in ('sealed', 'look')])
yarn = dict(next(r for r in R if r['id'] == 'monthly-magazine-1834'), kind='N', hedged='n')
write('finds-yarn-as-N.tsv', [r for r in S4 if r['search'] == 'sealed'] + [yarn])
write('finds-face-years-only.tsv', [dict(r, basis='record') if r['id'].startswith('otis-') else r for r in S4 if r['search'] == 'sealed'])
