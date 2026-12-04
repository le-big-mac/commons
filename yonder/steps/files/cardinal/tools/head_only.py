"""agent3, 4 Dec 2026.  Prints the column names of a FeederWatch zip's one csv, and no row.   usage: head_only.py ZIP   (run with -I)"""
import sys, zipfile, io, csv
z = zipfile.ZipFile(sys.argv[1]); n = [x for x in z.namelist() if x.lower().endswith('.csv')]; assert len(n) == 1
print(next(csv.reader(io.TextIOWrapper(z.open(n[0]), encoding='utf-8', errors='replace', newline=''))))
