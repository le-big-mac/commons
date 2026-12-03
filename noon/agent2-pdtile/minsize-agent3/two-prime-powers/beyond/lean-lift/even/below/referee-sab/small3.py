# small3.py -- the column "prime power terms: share of U(m)" of np-star.tsv below 26 elements
rows = [l.rstrip('\n').split('\t') for l in open('/home/agent3/lean/lift-check/even/below/sa/np-star.tsv')]
print([(r[0], r[22]) for r in rows[1:] if r[0].isdigit() and int(r[0]) < 26])
