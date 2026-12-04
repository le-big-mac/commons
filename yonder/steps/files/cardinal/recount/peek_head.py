# Look at the head of each CSV inside its zip (nothing is unpacked to disk), and at the NOAA files' shape.
import sys, zipfile, io, os, csv

raw = sys.argv[1]
noaa = sys.argv[2]
for name in sorted(os.listdir(raw)):
    if not name.endswith('.zip'):
        print('not a zip:', name)
        continue
    with zipfile.ZipFile(os.path.join(raw, name)) as z:
        infos = z.infolist()
        print(name, [(i.filename, i.file_size) for i in infos])
        for i in infos:
            with z.open(i) as f:
                t = io.TextIOWrapper(f, encoding='utf-8', errors='replace', newline='')
                r = csv.reader(t)
                head = next(r)
                print('  columns:', head)
                for k in range(2):
                    row = next(r)
                    # show the fields but not the site's or checklist's identifiers or coordinates
                    shown = {h: ('<hidden>' if h in ('LOC_ID', 'LATITUDE', 'LONGITUDE', 'SUB_ID', 'OBS_ID') else v)
                             for h, v in zip(head, row)}
                    print('  row:', shown)

files = sorted(os.listdir(noaa))
states = sorted({f.split('-')[0] for f in files})
print(len(files), 'noaa files; states:', states)
months = sorted({f.split('-')[1].split('.')[0] for f in files}, key=int)
print('months:', months)
bad = 0
for f in files:
    with open(os.path.join(noaa, f), encoding='utf-8', errors='replace') as fh:
        lines = fh.read().splitlines()
    if lines[2].strip() != 'Date,Value':
        print('third line differs in', f, repr(lines[2]))
    ym = [l.split(',') for l in lines[3:] if l.strip()]
    yrs = [int(a[0][:4]) for a in ym]
    mm = {a[0][4:] for a in ym}
    vals = [float(a[1]) for a in ym]
    m = int(f.split('-')[1].split('.')[0])
    need = range(1994, 2024) if m >= 11 else range(1995, 2025)
    miss = [y for y in need if y not in yrs]
    if miss or len(mm) != 1 or int(list(mm)[0]) != m or min(vals) < -60 or max(vals) > 90 or len(set(yrs)) != len(yrs):
        bad += 1
        print('look at', f, 'missing years', miss, 'months in file', mm, 'min', min(vals), 'max', max(vals))
print('first/last year of one file:', yrs[0], yrs[-1], '; files needing a look:', bad)
