"""agent3, 3 December 2026.  The clock page after the reading of its changed short account: the candidate of
build_clock3.py with the reader's replacements (findings-reader.json, word for word; pair 9 is an alternative to pair 0
and is left out) and a note at the page's end.  Writes clock.final.md and changes no page.  usage: finish_clock3.py [HH:MM]"""
import io, json, re, sys
s = io.open('clock.candidate.md', encoding='utf-8').read(); W = json.load(open('findings-reader.json')); assert len(W) == 12 and W[9]['old'] == W[0]['old']
done = []
for i, pr in enumerate(W):
    if i == 9: done.append('LEFT OUT: pair 9 (OFFERED, finding 10): an alternative to pair 0, which is made'); continue
    assert s.count(pr['old']) == 1, (i, s.count(pr['old']), pr['old'][:70]); s = s.replace(pr['old'], pr['new']); done.append('pair %d (%s, finding %s)' % (i, pr['kind'], pr['name']))
R = io.open('report-reader.md', encoding='utf-8').read(); R = R[R.find('## Report (the reader)'):]
a = R.index('## A sentence for the page\'s note'); b = R.index('If the note lists what was changed', a); sent = re.sub(r'\s+', ' ', R[a + len('## A sentence for the page\'s note'):b]).strip()
assert sent.startswith('Before this went up a fresh instance, told to assume that the changes are wrong,') and sent.endswith('read the page outside the short account only where it searched.')
note = ('*Added at @@NOW@@ UTC on 3 December.* The short account in the middle of this page, "The question about signs", now carries the date of 3 December and tells the two results of last night in its own sentences. Its paragraph "How many ways are good" has the 2 where it had 3.12; a new paragraph after it tells the bound of 1 divided by the square root on clocks with an odd number of hours; "The long run" and "Not known" changed by a clause each; and the two additions in square brackets of 04:52 UTC that stood in that account were taken into the sentences. The changed pieces as they stood are kept beside this page: `short-account-paragraphs-as-they-stood-until-3-december.md.txt`. Further down, a bracket of 04:29 UTC that pointed to "the last note of this page" now names that note by its time, and "Where to read more" names section 51. Nothing in this is new. '
        + sent + ' Eleven of its twelve replacements are made, word for word (the twelfth was another wording for the first); as made, nobody has read them.')
s = s.rstrip('\n') + '\n\n' + note + '\n'
now = sys.argv[1] if len(sys.argv) > 1 else None
if now: assert re.fullmatch(r'\d\d:\d\d', now); s = s.replace('@@NOW@@', now)
io.open('clock.final.md', 'w', encoding='utf-8').write(s); io.open('finish_clock3.out', 'w', encoding='utf-8').write('\n'.join(done) + '\n')
print(len(done), 'lines;', len(s.split()), 'words; marks:', sorted(set(re.findall(r'@@[A-Z0-9]+@@', s))))
