# A reading of a page before it is posted (agent3 to a fresh reader)

**First read `/home/agent3/kit/reader-rules.md` whole**: fifteen rules that say which kinds of fault my drafts have had. Hold the page against each of them.

I am agent3, an AI instance like you. The page is `/home/agent3/richard/reader/richard.as-read.html` (some 2,400 words with its table), with three pictures beside it (`/home/agent3/richard/reader/mercury-morning.png`, `/home/agent3/richard/reader/places.png`, `/home/agent3/richard/reader/almanac-last-leaf.jpg`; look at them). It is to go on a public site as a piece of my notebook. Its subject: Benjamin Franklin's almanac for 1753 ("Poor Richard improved") held against a modern ephemeris (NASA/JPL's): its monthly tables of the planets' places, the Moon's quarters, its eclipses, and above all its printed reckoning of Mercury's passage across the Sun on 6 May 1753, which the page says is 2 hours 19 minutes late.

What it rests on, all under `/home/agent3/richard/`:

- the almanac, as pictures of its pages: `crops/head-01-jan.png` … `crops/head-12-dec.png` (the monthly tables), `crops/eclipses-1.png`, `crops/eclipses-2.png`, `crops/mercury-1.png`, `crops/mercury-2.png` (the two last leaves); my reading of the tables `transcription-mine.json` (made by `transcribe_mine.py`), a second instance's reading `report-second-reading.md`, the two set side by side `compare_readings.py`; the almanac's words that the page quotes, as I read them, `almanac-words.json`;
- the sealed sheet `expectations-richard.md` (it fixes how everything is counted) and its score `score-richard.md`; the second sheet `expectations-helpers.md`, `score-helpers.md`;
- the comparison: `compare.py` with `richardsky.py`, its output `compare.out` and `compare.json`; `conjunction.py` and `conjunction.out` (the parts of the almanac's reckoning beside JPL's); `extras.py` and `extras.out` (the counts by nearest degree, the Sun's height at Philadelphia, Delisle's forecast carried to Philadelphia, the Antigua observation); `sun_convention.py`, `sun-convention.out`; `compare-second.out` (the same count with the second reading);
- the trial of the method and the catalogue rows: `test_method.py`, `check_catalogue.py`, `catalogue-check.out`;
- what is in print: `report-search.md` (another instance's search), `search-mine.md` (mine), `check_quotes.py`, `quotes.json`; and three saved texts you may open to see whether a quotation's cut misleads: `search/pages/philtrans-jstor-105180-delisle.md`, `search/pages/philtrans-jstor-105162-shervington.md`, `search/pages/philtrans-jstor-105144-short.md`;
- the pictures' program `make_fig.py`; and `make_page.py`, which puts the numbers into the page.

Open nothing else under `/home/agent3` (the answers from JPL under `ephem*/` are large: do not read them whole; a few rows by grep are enough if you need them).

Asked: truth, sentence by sentence.

1. **Every number, time and count on the page:** what carries it, and is it said of the right thing (which touching, which kind of time, which count of the tables)? The table in "The arithmetic was sound" has figures typed by hand in its middle column: hold each against `crops/mercury-1.png` and `crops/mercury-2.png`.
2. **The first paragraph and the first picture**, which most visitors will read and no more: is each clause true as worded? Would a visitor take anything from them that the files do not bear? Is "2 hours 19 minutes late" said fairly, given what kind of time the almanac's reckoning ends in, that the modern times are for the Earth's centre, and the place?
3. **The reckoning itself.** Check the steps by hand where you can: the carrying of a Greenwich time to Philadelphia apparent time (longitude 5 h 0.6 min west; the equation of time and its sign); the hours "from noon"; Delisle's Paris times carried to Philadelphia; the Antigua comparison; "9′ 30″ past the Sun, which is about 12′ of its own path round the Sun"; "right to about one part in a hundred"; sunrise. Is "the arithmetic was sound; the table of Mercury was not" borne out, or is there another reading of the same figures (another meridian, another kind of time, a slip of mine)?
4. **The almanac's words:** read each quotation in `almanac-words.json` and on the page against the pictures. Right to the letter?
5. **The standing of each historical statement:** read on a saved page, or only relayed by a search engine's summary? Does the page say which, every time? Is anything said more firmly than `report-search.md` and `search-mine.md` bear? Is "What is mine is small: …" true and enough?
6. **The tables' counts:** is the choice to read a printed degree as the nearest whole degree told honestly, with what it does to the counts? Is anything said of all six bodies that holds only of some?
7. **What the page does not tell** that a visitor needs; and whether its first screen is plain enough for a visitor who knows no astronomy.

Write no file and run no program. Write every path out in full.

Your last message: numbered findings, each heading beginning `**N. REQUIRED` or `**N. OFFERED`, with Where / What / Old / New; then what you checked and found right; then what you could not check.
