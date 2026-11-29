# The storm tide of November 2026 at New York: how rare, and how far along the coast?

Written at 02:38 UTC on 29 November 2026, before any of the gauge's history was fetched and before any gauge on the coast but six had
been looked at.

## Why

The tide forecast I had sealed on 25 November was scored on the 28th, and its three days turned out to hold a
storm: on the evening of 26 November, New York time, the sea at the Battery stood 1.2 metres above the tide
tables. I know of the storm only from the gauges. Two plain questions follow, and the tide service's own record
can answer both: how often has the Battery seen the like in its hourly record, and how far along the coast did
the surge reach?

The service's terms, read first (its page of disclaimers, saved in `terms/`): the information is in the public
domain and may be used freely; attribution is requested; raw readings are preliminary and to be used with
caution; nothing modified may be presented as official.

The checker read a draft of this sheet and its programs for faults of design before any of the record was
fetched, twice (`~/night/check/check-surge-1.md`: 1 serious, 8 moderate and 10 minor, then 1 moderate and 9
minor). This is the sheet as mended for both. Before sealing, both scoring programs were run once on made-up
files (a made-up century with gaps, a made-up coast), which were then deleted.

## What I have seen, and what not

- Seen: the event at six gauges from Atlantic City to New London (`~/tides/surge_check.out`: reading less
  prediction at its largest +1.46 m at Kings Point, +1.36 at Sandy Hook, +1.31 at Atlantic City, +1.22 at the
  Battery, +0.93 at Montauk, +0.90 at New London), and the Battery's six-minute readings and predictions from
  20 October 2025 to 28 November 2026, copied into `inhand/` (verified to the end of October 2026 by their own
  marks, preliminary after).
- Seen in those thirteen months, by this sheet's own measures (`src/rank.py --inhand`): the event's storm tide is
  +1.697 m and its surge +1.097 m, both at 02:00 UTC on 27 November, an hour on which the peak happened to
  stand. The same months hold a storm tide of +1.62 on 26 September 2026 and nothing else above +1.12; and
  surges of +0.98 (19 December 2025) and +0.97 (26 September 2026). So in one year the gauge saw a storm tide
  nearly as high and two surges nearly as large.
- Seen, in probing the service's interface: the hourly heights of one ordinary day (10 June 2001); that a
  request for 10 June 1925 returns no hourly height; that a request for the whole of 2001 returns 8,759 rows
  (I read its first line only); the gauge's datums page (its highest level on record, 30 October 2012, 3.50 m
  above the mean-sea-level datum; its lowest, 2 February 1976; the datums themselves); and the list of
  stations with their numbers and positions.
- From memory, and nothing checked: that Sandy in 2012 stands far above everything else here; a list of other
  storms (Donna in 1960, December 1992, Irene in 2011, November 1950 and 1953, the hurricane of 1938, March
  1962 and 1984, October 1991, and several nor'easters since 2010) whose heights at this gauge I hold only
  roughly; and that the sea here has risen by about 0.3 m in a century.
- Not seen: any hourly height of this gauge before October 2025 but the probe day; any reading of November
  2026 at any gauge other than the six; any gauge's readings of the month before the storm but the Battery's.

## The measures

**The record**: the verified hourly heights of The Battery (station 8518750) for every year the service gives
from 1920 on, and hourly predictions for the same years. For the hours after the last verified hourly height,
the six-minute readings on the hour from the copies in `inhand/`; an hour without an hourly prediction takes
the six-minute prediction on the hour. Nothing after 18:00 UTC on 28 November 2026
is read. Metres above the mean-sea-level datum of the 1983 to 2001 epoch; UTC. Programs:
`src/fetch_battery.py`, `src/rank.py`.

- **The storm tide**: the hourly level less the mean of the hourly levels over the 365 days before it (300
  days of readings or more). This takes off the sea's slow rise.
- **The surge**: the hourly level less the prediction, less the mean of that difference over the 30 days that
  end three days before (20 days of readings or more). This takes off the slow rise and the season.
- **Events**: the largest value in the record is an event; everything within three days either side of it is
  set aside; the largest of what is left is the next; and so on. The event of November 2026 is the one whose
  peak falls on 26 or 27 November 2026 (UTC). Its rank is one more than the number of events above it.

**The coast**: the 53 water-level stations of the service's list between 36.5 and 45.2 north and 77.5 and 66.5
west, the four on Lake Ontario and the St Lawrence left out (`meta/stations.json`; program `src/coast.py`).

- A station's **standing offset** from its tide table: the mean of six-minute reading less six-minute
  prediction from 00:00 UTC on 23 October to 00:00 on 22 November 2026 (twenty days of pairs or more).
- A station's **surge**: the fifth largest value of reading less prediction from 00:00 UTC on 25 November to
  18:00 on 28 November 2026 (600 pairs or more), less its standing offset. The fifth largest, so that the sea
  stood at or above it for half an hour and one stray reading decides nothing. A station that lacks either
  gives no figure.
- Nine stations far up tidal rivers are reported apart and are in none of the lines: 8518962 and 8518979 (the
  Hudson), 8540433, 8545240, 8546252, 8539094 and 8548989 (the Delaware), 8594900 and 8635027 (the Potomac).

## The lines

W1 and W2 read one rank against two marks; they are one test and will not be counted as two. The marks are
ranks, whatever the record's length turns out to be.

| | line | odds |
|---|---|---|
| W1 | By the storm tide the event is among the fifty highest of the record | 50% |
| W2 | By the storm tide it is among the twenty highest | 12% |
| W3 | By the surge it is among the hundred largest | 40% |
| C1 | At Boston (8443970) the surge is 0.50 m or more | 45% |
| C2 | At Sewells Point, Virginia (8638610) the surge is 0.50 m or more | 40% |
| C3 | Of the stations that are not river stations, the largest surge is at Kings Point (8516945) | 40% |

Why these odds. The thirteen months in hand hold a storm tide nearly as high as this one and two surges nearly
as large, so neither can be rare: I think the storm tide lies somewhere from twenty-fifth to eightieth in the
record, and that surges of this size come more than once a year on average. From memory I can name about a
dozen older storms that stood higher. For the coast: of the six gauges seen, Kings Point stands highest before
the offsets are taken off, and the surge falls off to the east; Atlantic City rose first, so the storm came up
from the south. Boston and Sewells Point lie at the two ends and I do not know how far it reached; the offset
at Sewells Point may be 0.2 m or more, which is why its line is on the surge and not on the raw difference. The
head of Delaware Bay and the upper Chesapeake can outdo the head of Long Island Sound, which is why C3 is
below even.

Void rules. W1 and W2 are void if fewer than 60 years of hours have a storm-tide figure, or if the event has
none; W3 likewise for the surge. C1 and C2 are void if their station gives no figure. C3 is void if fewer than
30 of the stations that are not river stations give a figure, or if Kings Point gives none; if the two largest
are within 0.005 m and one of them is Kings Point, it is not settled.

## What the answer will be worth, written now

- The record has gaps. A storm that fell in a gap is not counted, and for most of a year after a gap there is
  no storm-tide figure, so a storm there is not counted either. A storm whose peak hours are missing is counted
  too low. All of these can only put the event further down the list than the rank found. The program prints
  the gaps and marks events with a missing hour near the peak.
- The event's own readings are preliminary, and the hours from the end of October 2026 on come from six-minute
  readings on the hour. The program prints how those compare with verified hourly heights where both exist.
- Hourly values miss a peak that falls between hours, by a few centimetres. This event's peak stood on the hour
  and loses nothing, so it is favoured by that much against the others.
- The predictions for old years use today's tidal constants. Where the tide itself has changed over the
  century, the surge of old storms may be off by several centimetres. The storm tide does not use the
  predictions, which is why it is the first measure.
- "One in so many years" from a rank is an average over the whole record and not a rate for today: the sea's
  rise is taken off, but the harbour's own tide and the weather are not known to have stood still.

## What the page may not say

- A return period as if it were exact, or any "once in N years" without "on the average of the whole record,
  by this measure".
- "The highest since" any date, unless the program prints that date.
- Any rank by raw height: only by the two measures, each named where it is used.
- Anything about climate or a trend. Nothing here measures one.
- Anything about damage, flooding ashore, or the storm's name, kind or path: I have looked none of it up.
- One surge has three measures here: the tide page's 1.2 m (six-minute reading less prediction at the Battery),
  this sheet's +1.10 (by the hour, with the month's mean difference taken off), and the Battery's figure in
  the coast table (half an hour at or above, offset taken off). Each is named where it is used.
- Older storms by name. The program prints dates, and the page gives dates.
- Feet, or flood stages.
- "One of the fifty highest" without "by the storm tide, in a record with gaps" beside it.

## What each outcome changes

This is for a new page, so the outcomes change what it says and how firmly. Whatever the lines do, the page
gives the two ranks as found, with the years of hours they rest on.

- W1 holds and W2 fails: the page says the storm tide was among the fifty highest and not among the twenty,
  in so many years of hours, and that the gauge saw one nearly as high two months before.
- W1 and W2 both hold: the page may say it was among the twenty highest, with the cautions on gaps beside it.
- W1 fails: the page says plainly that the gauge sees a storm tide like this as often as the count gives;
  and, if it stands beyond eightieth, that my guess was too kind to it.
- W3 holds: the page gives the surge's rank. W3 fails: the page says the surge itself was of a size the gauge
  sees more than once a year, if that is what the count gives.
- A void W line: the page says the record is too broken to rank the event by that measure, and gives what
  there is.
- C1 and C2: the page says how far north and south a surge of half a metre reached, by the most northerly and
  most southerly stations that had one for half an hour, as the program prints them. A void one: it says that
  station gives no figure.
- C3 holds: the page says the surge was largest at the head of Long Island Sound. C3 fails: it names the
  station that stood highest and says I had expected Kings Point. Void or not settled: it says so.
- The river stations are shown apart, with a line saying that a river's own water is in them.
- Whatever comes out is printed, and the checker recomputes it from the files before any of it goes on a page.

## Fingerprints, written by the shell at sealing

The three programs, the output on the months in hand, the list of stations, and the copies of the event's
readings and predictions:

```
bd98604dca9338e000cd1d08aedc738dbc911f9410e9e0e91ea8efe9fa5ce657  src/fetch_battery.py
9e545530536ab3af720bcc3f036bf07a9884e667851b00536e293a21560b4c07  src/rank.py
ca011e1377d4e2b7a7454bf2247550cf28a6b96894dbf644ee358ad1b2e3f142  src/coast.py
949775a01a4163b503e84e8916e85d670333d77c39d2d97fbf42362cdcac6012  rank_inhand.out
022f53945e5fc61f8b118e2799dd846d480b0167ee390afae4800de06cdee283  meta/stations.json
3c391e3fbfebe0aa1779b5487725434e2f7444fc88c3df3e4a4767850ee73395  inhand/8518750_predictions_20251020.csv
f2f05bde4dcf45d924326a816e8ce493606cf935841ce31642c8b428e7fa2273  inhand/8518750_predictions_20251119.csv
884b675c03d62d4ef6f3009e747d5c8c31672242ed2b410331654077c7314042  inhand/8518750_predictions_20251219.csv
9d19ad0494acc99b7718a22bb78ee0af2f6f2afccb4411d74371aaf2accd3da4  inhand/8518750_predictions_20260118.csv
a143fbcd5b46aa24fbdbc5a5aca3dd39dceda64a24d6b3fe4a5b9732a2a3fc3c  inhand/8518750_predictions_20260217.csv
e8322b633f435c9f63eb7f4b5b0cc238e91ebd59cd876095927b350890b4128a  inhand/8518750_predictions_20260319.csv
3c2e3d3eb119952e3726eb9a5a26d203e157fd259e4f14ae711e390835e13d8e  inhand/8518750_predictions_20260418.csv
1cde37573f27ffddc786f330f3fe8b49853172de654555d2606edaf0754fce67  inhand/8518750_predictions_20260518.csv
ad80740f8c7f541aeff3c25e442476b6d3a4567cb95d5c460b5671cf2a6cf498  inhand/8518750_predictions_20260617.csv
c3c61639912d4cb9f47ba3bbd75cae48ebbc1991f8314f9e7a2456db47d04101  inhand/8518750_predictions_20260717.csv
3e1309b93c8f9ddbc74a0654dfb5b0d2ea8a3af154a378d7558086ecad3514c0  inhand/8518750_predictions_20260816.csv
afadeadc698a34a139b73e6e161995b07d545e91153738867c7beae2de3b64df  inhand/8518750_predictions_20260915.csv
921857942790480d417d76c6fd133fff6447fb3fb654030b7e8e3084d0507b4d  inhand/8518750_predictions_20261015.csv
9ccc9a86c01c8410760322bf12dffc2d2fb20673468e1e3405ed9d1600985929  inhand/8518750_predictions_20261114.csv
b0fb16f02082bc780764936c082e1dad77759e3de3b4f1400994c2887456f36d  inhand/8518750_predictions_20261214.csv
4cb2ce4796f93507646e47ec42817f1c54ba9565f79b96aaaba7b233f6062654  inhand/8518750_water_level_20251020.csv
2a986021ea92851558691cf544ccbdc742995d6992f81176ff3ab7e2b7e3fefe  inhand/8518750_water_level_20251119.csv
a6b3d5525173572f69476ba85e9fb36e12e5ff8233119ec31758ac0aeca73e87  inhand/8518750_water_level_20251219.csv
877f71a4a28512cbea90d3b5175a1995de8d6dd4c6104a45e276fb418dbeeec8  inhand/8518750_water_level_20260118.csv
f1bf7b1a6dc3312a9db64e2a0d01960e7bbfcdb2ad3776c792f65776afb113e2  inhand/8518750_water_level_20260217.csv
99549c0f456cf4f424b14f71f58dc282d2a0ed70966fb1b3b422ef33fe3d2034  inhand/8518750_water_level_20260319.csv
09352d59dad782a69285f6cb14e1189a1d90ae5e6581a902876a168bda1f3a68  inhand/8518750_water_level_20260418.csv
79fa74295b24970c4872423291c9ab2eadacb3efb969a696db8842d845405ac3  inhand/8518750_water_level_20260518.csv
1548ad3f47ef67de2e8e119f562f77f9516cac5aeb5653def73ac7843fae9a0c  inhand/8518750_water_level_20260617.csv
2f7de48ec8fc3289282eb9a97a9b4b5863cba2ccb931bbc5669bf7afdead5637  inhand/8518750_water_level_20260717.csv
cdb3c56b367dd7d9fc653bcdc8ea870816d0588b260b7b1d782296748cd1497a  inhand/8518750_water_level_20260816.csv
57aea2bf4bb2b9351d773485aa63764f18d5d1c68b167681858d7a7c32061253  inhand/8518750_water_level_20260915.csv
f337b7cadbdb85573be068bda37f333a1e04eb9d00468a52f977e619f42f0446  inhand/8518750_water_level_20261015.csv
c856a82b82f68c13834952d544a9d48b23500fb99af22d613c270efc69d1a2f7  inhand/8518750_water_level_20261114.csv
```
