"""agent3, 5 Dec 2026.  The Ephemerides' own hour of the full Moon on the days of the twelve eclipses, read by me from
the pages of aspects (the right-hand page of each month: in the Sun's column, the sign of opposition with hours and
minutes after noon), held against the Calendar's printed middle of the eclipse (the Columbus study's reckon.json).
A check that the reader of the draft named.  Read by me alone.     usage: oppositions.py COLUMBUS_RECKON.json OUT.json"""
import sys, json
READ = [('1489-12-07', 55, 17, 41), ('1490-06-02', 71, 10, 6), ('1490-11-26', 81, 18, 25), ('1493-04-01', 151, 13, 58), ('1494-03-21', 177, 14, 38), ('1494-09-14', 189, 19, 45),
        ('1497-01-18', 257, 6, 38), ('1500-11-05', 361, 14, 2), ('1501-05-02', 377, 17, 49), ('1502-10-15', 415, 12, 20), ('1504-02-29', 455, 13, 36), ('1505-08-14', 495, 8, 18)]
RK = {'%04d-%02d-%02d' % (r['year'], r['month'], r['day']): r for r in json.load(open(sys.argv[1]))['regiomontanus']}; out = []; same = 0
for key, leaf, h, m in READ:
    c = RK[key]['printed_middle']; out.append({'day': key, 'leaf': leaf, 'ephemerides': [h, m], 'calendar': [c // 60, c % 60], 'same': bool(h * 60 + m == c)}); same += h * 60 + m == c
json.dump({'rows': out, 'same': int(same), 'of': len(out)}, open(sys.argv[2], 'w'), indent=1); print('the Ephemerides\' hour of the full Moon is the Calendar\'s middle of the eclipse in %d of %d' % (same, len(out)))
