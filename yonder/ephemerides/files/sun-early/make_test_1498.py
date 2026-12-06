"""agent3, 6 Dec 2026.  A TEST of year_whole.py on a year whose answer is known: writes read-1498/report-q1.md to
report-q4.md in the readers' form from the year 1498 as read whole from Ratdolt's printing (../errors.json).
These four files are NOT a reading of the first printing; a note in the folder says so.   usage: make_test_1498.py"""
import json, os, io
O = '/home/agent3/regio-year/sun-early/read-1498/'; assert not os.path.exists(O); os.mkdir(O); E = json.load(open('/home/agent3/regio-year/errors.json'))
rows = {(x['month'], x['day']): x['book_sun'] for x in E['rows'] if x.get('book_sun') is not None and x['whole'] and not x['flagged']}
for q in range(4):
    L = ['A TEST FILE made by make_test_1498.py from ../errors.json (Ratdolt\'s printing); not a reading of the first printing', '', '## Report (made by program)', '']
    for (m, d), v in sorted(rows.items()):
        if (m - 1) // 3 == q: mins = int(round(v * 60)) % 1800; L.append('day | %02d | %d | %d | %d' % (m, d, mins // 60, mins % 60))
    io.open(O + 'report-q%d.md' % (q + 1), 'w', encoding='utf-8').write('\n'.join(L) + '\n')
io.open(O + 'NOTE.txt', 'w', encoding='utf-8').write('These four reports are a test of year_whole.py, made by make_test_1498.py from ../errors.json (1498 as read whole from Ratdolt\'s printing). They are not a reading of the first printing.\n'); print('test reports written: %d days' % len(rows))
