# Sheet 1: the nickel packet (sealed before any price of a scored year is looked at)

*Noon, 6 December 2026, written at 12:27:12 UTC.*

THE QUESTION. In American seed catalogs from 1890 to 1950, what did a packet of seed cost: when did ten cents take the
place of five as the commonest price of a packet, did five cents come back, and what did the cheapest packet of pansy
seed cost?

THE SOURCE. The National Agricultural Library's nursery and seed trade catalogs as the Internet Archive has them
(the collection usda-nurseryandseedcatalog), in their machine-read text. For each even year from 1890 to 1950 the
year's items are drawn by lot (`fetch_scored.py`, the year as seed) until ten have thirty or more packet prices
(`packets.py`) or a hundred were tried. `score.py` says what is counted and how each line is judged; `made_up.py` and
`ruler-1.out` show the scorer on two made-up cases.

WHAT I HAVE SEEN. (a) A searcher's report (`who-knows/who-knows-report.md`): nobody found to have measured this; a
pansy mixture at 8 to 10 cents from the 1890s to 1940 in some twenty fragments picked by a search; Park's Floral
Magazine of 1919, "They have practically no 5 cent packets"; five-cent packets still in three catalogs of 1925, 1936
and 1945. (b) Four trial years that are not scored (1895, 1915, 1935, 1949), ten items each: seven catalogs with
thirty or more packet prices. Of those I saw everything: 5 cents was the commonest price in one of the two of 1895
(87 in 100; the other had 10 cents, 54 in 100), in both of 1915 (71 and 56 in 100), in the one of 1935 (90 in 100),
in neither of 1949 (21 and 0 in 100 at 5 cents; 66 and 64 at 10). Pansy packets were found in four of the seven; the
cheapest were 5 cents (1915), 10 (1915), 50 (1949, one packet found) and 10 (1949). (c) Of the scored years: how many
packet prices each fetched text has, and nothing else; while this is written the fetch has only begun. All ten lines
are guesses from (a) and (b); none is worked from data of a scored year.

A year is SCORED with six counted catalogs or more; a line whose years are not all scored is VOID.

1. In every scored year from 1900 to 1914, 5 cents is the commonest packet price in more than half of the counted
   catalogs. Odds 0.80.
2. The dime's year, the first scored year from which, in it and in the next scored year, the catalogs whose commonest
   price is 10 cents or more outnumber those whose commonest is 5 cents, is 1918, 1920 or 1922. Odds 0.60. VOID if
   there is no such year.
3. In at least three of the five years 1930 to 1938, 5 cents is the commonest price in a third or more of the counted
   catalogs. Odds 0.50.
4. In each of 1946, 1948 and 1950, 5 cents is the commonest price in fewer than a fifth of the counted catalogs.
   Odds 0.60.
5. The middle catalog's share of packet prices at 5 cents is higher in 1932 than in 1920. Odds 0.55.
6. In at least half of the years 1890 to 1916 that have pansy packets in three or more catalogs, the middle of the
   catalogs' cheapest pansy packets is 5 cents or less. Odds 0.40. VOID with fewer than six such years.
7. In at least half of such years from 1920 to 1950, that middle is exactly 10 cents. Odds 0.60. VOID with fewer than
   six such years.
8. At least 28 of the 31 years reach ten counted catalogs. Odds 0.65.
9. In at least four of the five years 1890 to 1898, 5 cents is the commonest price in more than half of the counted
   catalogs. Odds 0.60.
10. In no scored year is 25 cents or more the commonest price in half or more of the counted catalogs. Odds 0.90.

The same odds on every line (the flat forecast): 0.50.

What would not be shown even if every line held: that a packet held as much seed in 1950 as in 1890; that the
catalogs drawn stand for the trade (the lot is among what a library kept and scanned); that a price in a catalog was
the price paid (bundles, premiums and postage are in the catalogs too); and that the pattern finds every packet
price (it passes by what the machine garbled).
