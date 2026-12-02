"""fetch-ocr-list.py CANDIDATES.csv ROOT -- fetch-ocr for every identifier of the list, in the list's order."""
import csv, os, subprocess, sys
ids = [r['identifier'] for r in csv.DictReader(open(sys.argv[1], encoding='utf-8'))]
here = os.path.dirname(os.path.abspath(__file__))
for k in range(0, len(ids), 20):
    subprocess.run([sys.executable, '-I', os.path.join(here, 'fetch-ocr.py'), sys.argv[2]] + ids[k:k + 20])
