"""dates.py PRINTINGS.json OUT.json -- the years I checked against the volume itself, after the score.  The Internet Archive's record gives, for
some bound volumes of periodicals, the periodical's first year or a year made from the volume's number, and for a few books the year of their
subject.  (The record's date is often a run of years, "1871-1930", which is right for the periodical; printings.py took its first year.)
The sealed score used the Archive's years as they are; the tables of the write-up and the page use these where one was checked.
Each entry: the scan, the year taken (None: no year could be had, the printing leaves the tables by time), and how I know.
It prints how many printings change, and the lent books that the Archive dates before 1925."""
import sys, json
CHECKED = {
 'documentslegisl02legigoog': (1867, 'title leaf, looked at by me: "New Brunswick, N.J.: Printed by J. F. Babcock. 1867."; the record says 1862, the year the series began'),
 'northcarolinachr94unit': (1949, 'the fourth reader: the cover is of an issue dated January 6, 1949, volume 94; the record says 1894'),
 'centuryillustrat33newyuoft': (1887, 'the volume\'s own line "Copyright, 1887, by The Century Co." (heads.py); the record says 1871-1930'),
 'centuryillustra08conggoog': (1887, 'the same volume 33; the record says 1882'), 'centuryillustratv33newy': (1887, 'the same volume 33; the record says 1882'),
 'ladieshomejourna68julwyet': (1951, 'its own line "copyright 1951 by The Curtis Publishing Company"; the record says 1889'),
 'craftsman04sticgoog': (1905, 'its first pages name 1905 ten times; the record says 1901'),
 'nationalmagazine30brayrich': (1909, 'its pictures are marked "Copyright 1909"; the record says [1903-33]'),
 'magazinehistory21unkngoog': (1916, 'its first pages name 1916 four times and no later year; the record says 1908'),
 'upliftserial34151ston': (1946, 'its own head "VOL. XXXIV CONCORD, N. C, JANUARY 5, 1946 No. 1"; the record says 1909'),
 'indianamagazine02unkngoog': (1918, 'its own head "Vol. XIV MARCH, 1918 No. 1"; the record says 1913'), 'indianamagazineo1918indi': (1918, 'the same; the record says 1913'),
 'federalregister67gunit': (2002, 'its own head "Vol. 67, No. 86 / Friday, May 3, 2002"; the record says 1936'),
 'bucknellian1941_01_reel01': (1941, 'a reel of a college paper of 1941 to 1949 by its own title; its first pages name 1941; the record says 1915'),
 'in.ernet.dli.2015.108972': (1946, 'The Home Book of Quotations, "4th Edition" by the record\'s title; another scan\'s copyright line reads "1934, 1937, 1944, 1946, 1949"; the record says 1900'),
 'lincolnsyarnstor0000unse': (None, 'no year on the title leaf (the fourth reader); the record\'s 1865 is the year of Lincoln\'s death'), 'bwb_S0-ATG-988': (None, 'the same book; the record says 1865'),
 'abrahamlincolnqulinc_0': (None, 'a file of newspaper cuttings (the fourth reader: a modern cover sheet, no year); the record says 1894. Pointed out by the checker'),
 'abrahamlincolnqulinc_1': (None, 'another such file of cuttings; the record says 1886. Pointed out by the checker'),
 'earlyspeechesofaleglinc': (None, 'a third file of cuttings, by its record ("Excerpts from newspapers"); the record says 1865. Pointed out by the checker'),
 'newsweek52octnewy': (None, 'a lent volume 52 of a weekly; the record\'s 1933 is the weekly\'s first year. Pointed out by the checker; not opened'),
 'abrahamlincolnbiography': (None, 'a scan without a title leaf (the fourth reader: its marked leaf is a first page of text); its wording is that of Holland\'s life, whose title leaf says 1866; the record says 1865'),
}
D = json.load(open(sys.argv[1], encoding='utf-8')); P = D['printings']; out = {}; n = 0
for r in P:
    hit = [i for i in r['ids'] if i in CHECKED]
    if hit: out[r['ids'][0]] = dict(year=CHECKED[hit[0]][0], was=r['year'], how=CHECKED[hit[0]][1], scan=hit[0]); n += 1
lent = [r for r in P if r['restricted_only'] and r['year'] and r['year'] < 1925]
for r in lent: out[r['ids'][0]] = dict(year=None, was=r['year'], how='a lent book (not open) that the record dates before 1925: taken for a later edition or a wrong year, not checked', scan=r['ids'][0])
json.dump(out, open(sys.argv[2], 'w', encoding='utf-8'), indent=1)
print('DATES: %d printings with a year checked against the volume (%d of them left without a year); %d lent books dated before 1925 set aside: %s' % (n, sum(1 for v in out.values() if v['year'] is None and 'lent' not in v['how']), len(lent), '; '.join('%d %s' % (r['year'], r['title'][:34]) for r in lent)))
