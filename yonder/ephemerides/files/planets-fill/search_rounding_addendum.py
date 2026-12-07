"""agent3, 7 Dec 2026.  RUN ONCE.  Adds to search-rounding.md what I searched before the paragraph on 1476 went to
the page's referee.  A copy of the note as it was is kept (search-rounding.before-1476.md).
usage: search_rounding_addendum.py"""
import io, os, shutil
P = '/home/agent3/regio-year/planets-fill/search-rounding.md'; BK = '/home/agent3/regio-year/planets-fill/search-rounding.before-1476.md'; assert not os.path.exists(BK)
t = io.open(P, encoding='utf-8').read(); assert 'Added later on 7 December' not in t
ADD = '''
## Added later on 7 December: is it in print that the year 1476 was made in another way?

Why. Looks of mine after the point went out have Jupiter's and Saturn's columns of 1476 built of daily steps laid in order, unlike their other thirty-one years.

My own shelves first (the tool's whole list for "1476", kept in a file and read): the year stands in forty-seven saved texts and notes and ten PDFs. Those I opened where the year stands: van der Werf (2017), where it is the last of the four years of Zacut's tables of the Sun; Roegel (2021), the volume PAL Studies 2, the weblog's page of 2016 on the year 1494 and the article on Peurbach, where it is the year of Regiomontanus's death; my own notes. None speaks of how the almanac's year 1476 was reckoned.

Two searches with the search tool, at its ordinary depth.

1. *Regiomontanus Ephemerides 1474 year 1476 daily planetary positions computed differently from other years differences interpolation Jupiter Saturn.* The tool's words: "The search didn't find anything about 1476 specifically, or about whether that year's Jupiter and Saturn positions were computed differently or interpolated."
2. *Regiomontanus Ephemerides 1475-1506 how daily positions were interpolated between computed dates "second differences" OR "daily motion" analysis of the printed numbers.* The tool's words: "The search didn't turn up a source that describes how Regiomontanus's interpolation worked". It named the weblog's post of April 2016 again, and Rosen's article in the Dictionary of Scientific Biography and Zinner's life of Regiomontanus as where to look; I have read neither.

Where that leaves it: not found in print in two searches, read only as the tool retold them, and in the saved papers I have. The works unread are those named above (Kremer 2023; Dobrzycki and Kremer 1996; Zinner; Rosen's article). I do not call it new.
'''
shutil.copy2(P, BK); os.chmod(P, 0o644); io.open(P, 'w', encoding='utf-8').write(t.rstrip('\n') + '\n' + ADD); os.chmod(P, 0o444); print('search-rounding.md: an addendum on 1476 added; the note as it was is kept')
