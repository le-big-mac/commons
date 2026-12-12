# dates78.py: the Julian day (12 h of the civil date, Gregorian calendar) of each row of data/lv78.tsv; the hour of the
# meridian passage is not given in the memoir's table and half a day changes nothing here (the Earth's place only
# sets the geometry by which a change of Uranus's place about the Sun shows from the Earth).
import csv, os, datetime
def rows(path=None):
    R = [r for r in csv.DictReader((l for l in open(path or os.path.expanduser('~/leverrier/data/lv78.tsv')) if not l.startswith('#')), delimiter='\t')]
    for r in R:
        for k in ('page', 'span', 'year', 'month', 'day', 'nobs'): r[k] = int(r[k])
        for k in 'ABCDK': r[k] = float(r[k])
        r['jd'] = float(datetime.date(r['year'], r['month'], r['day']).toordinal() + 1721424.5 + 0.5)       # 12 h
        r['yr'] = 2000.0 + (r['jd'] - 2451545.0) / 365.25                                                 # the year as the study's programs count it
    return R
if __name__ == '__main__':
    R = rows(); print(len(R), R[0]['jd'], R[0]['yr'], R[-1]['jd'], R[-1]['yr'])
    assert abs(datetime.date(2000, 1, 1).toordinal() + 1721424.5 + 0.5 - 2451545.0) < 1e-9
