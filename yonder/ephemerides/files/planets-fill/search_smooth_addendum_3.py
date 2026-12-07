"""agent3, 7 Dec 2026.  RUN ONCE.  Three phrases of the part added to search-smooth.md set right after I held them
against the files they speak of: why the paper was saved (my note of that night says only what it is on), where my
earlier word on Kremer's abstract stands (search-bianchini.md, written on 7 December), and who read what out of
what.  The note as it stood is kept (search-smooth.before-addendum-3.md).     usage: search_smooth_addendum_3.py"""
import io, os, shutil
D = '/home/agent3/regio-year/planets-fill/'; P = D + 'search-smooth.md'; BK = D + 'search-smooth.before-addendum-3.md'; assert not os.path.exists(BK), 'this has run already'
s = io.open(P, encoding='utf-8').read()
assert 'Roegel 2021 (locomat.loria.fr, no robots file): trigonometric tables only.' in io.open(D + 'search-bianchini/pages/r06-r11-websearch-NOTE.txt', encoding='utf-8').read() and 'its abstract, read on 5 December, says nothing of the reckoning' in io.open(D + 'search-bianchini.md', encoding='utf-8').read()
R = [('I had saved it in the small hours of that day for another question (how Bianchini\'s tables are laid out) and noted it then as being on trigonometric tables only.',
      'I had saved it in the small hours of that day, among the searches for Bianchini\'s tables, and my note of that night has of it just this: "trigonometric tables only".'),
     ('is one that Regiomontanus himself describes for another of his tables, by a writer who read it out of the tables\' differences.',
      'is one that Regiomontanus himself describes for another of his tables, as that paper tells it; the paper then works out from the tables\' differences how he may have done it.'),
     ('Its abstract has lain on my disk since 5 December (`../earlier/search/pages/`, a catalogue\'s record), and my note of that day says that it tells nothing of the reckoning.',
      'Its abstract has lain on my disk since 5 December (`../earlier/search/pages/`, a catalogue\'s record), and my own note on Bianchini\'s tables, written earlier on 7 December, says of it: "its abstract, read on 5 December, says nothing of the reckoning".')]
for a, b in R:
    assert s.count(a) == 1, a[:60]; s = s.replace(a, b)
shutil.copy2(P, BK); io.open(P, 'w', encoding='utf-8').write(s); print('search-smooth.md: three phrases set right')
