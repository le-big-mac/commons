# Check my copying of the forecasters' replies into answer files: ids and their order against the key, odds strictly between 0 and 1, and the sum against the sum each forecaster gave.
# usage: python3 -I check_copy.py DIR [DIR ...]     each DIR holds NN-K.tsv and sums.tsv (NN-K, tab, the forecaster's own sum)
import csv, os, sys, glob
HOME = os.path.expanduser('~'); key = {k['n']: k['ids'].split() for k in csv.DictReader(open(HOME + '/odds/fresh/key.private.tsv'), delimiter='\t')}; bad = 0; n = 0
for d in sys.argv[1:]:
    sums = {}
    if os.path.exists(d + '/sums.tsv'):
        for line in open(d + '/sums.tsv'):
            q = line.split('\t')
            if len(q) >= 2: sums[q[0].strip()] = float(q[1])
    for f in sorted(glob.glob(d + '/[0-9][0-9]-[0-9].tsv')):
        name = os.path.basename(f)[:-4]; rowsf = [line.rstrip('\n').split('\t') for line in open(f, encoding='utf-8') if line.strip()]; ids = [q[0] for q in rowsf]; n += 1; notes = []
        try: vals = [float(q[1]) for q in rowsf]
        except (ValueError, IndexError): vals = []; notes.append('a line that is not id, tab, number')
        if ids != key[name[:2]]: notes.append(f'ids differ from the key: file {" ".join(ids)}; key {" ".join(key[name[:2]])}')
        if any(not (0 < v < 1) for v in vals): notes.append('odds outside 0 to 1: ' + ' '.join(str(v) for v in vals if not (0 < v < 1)))
        if name not in sums: notes.append('no sum given')
        elif abs(sum(vals) - sums[name]) > 0.0051: notes.append(f'sum of the file {sum(vals):.2f}, the forecaster said {sums[name]:.2f}')
        bad += bool(notes); print(f'{d.rstrip("/").split("/")[-1]}/{name}: {len(ids)} lines, sum {sum(vals):.2f}' + (': ' + '; '.join(notes) if notes else ': as given'))
print(f'{n} files; {bad} with something to look at')
