# Amendment 1 to the sheet on "Rain before seven, fine by eleven"

Written 13 December 2026, 16:56 UTC, after the seal (2026-12-13T16:14:45Z) and after the fetch, BEFORE any share
was reckoned: the sealed program stopped at its first station, by the sheet's own rule, with nothing scored.

What happened. The sheet says the reports are asked for with "times in universal time", and the sealed scoring program
(kept as `src/sealed-seven.py`) reads them so. The sealed fetch program (`src/fetch.py`), which I wrote before the
sheet was mended and did not bring into line, asked the archive for civil time (`tz=Europe/London`). So in the summer
half every report's time stood an hour ahead of the time in its own text, and the rule "if more than 1 in 1,000 of a
station's reports disagree the program stops" stopped it: at Heathrow 263,083 of 556,252 rows.

What I looked at to find this: for six of Heathrow's years, the count of rows whose time differs from the Z group of
their text, by how many minutes (minus 60 in summer time, and 1,380 where the hour's shift crosses midnight), and the
time and text of a few such rows. No share, no count of wet reports.

The change, and nothing else:
- The scoring program takes each row's time as civil time in England and reckons the universal time from it (an hour
  less in summer time; in the hour that comes twice on the autumn change day, whichever of the two agrees with the
  text). The check is unchanged in sense: that universal time is held to the day, hour and minute of the Z group in
  the report's own text; a report that disagrees is unusable and counted; more than 1 in 1,000 at a station stops
  the program.
- The reports are not fetched again: they are the same reports, and a second fetch would ask the archive for 418 MB
  it has already sent.
- Every definition, window, figure, line, chance, reading rule and world of the sheet stands as sealed. The worlds are
  run again with the amended program before the real reports are scored, and must all pass.

The lesson is on the sheet's own page when it is written: a program written before a mend is read again after it.
