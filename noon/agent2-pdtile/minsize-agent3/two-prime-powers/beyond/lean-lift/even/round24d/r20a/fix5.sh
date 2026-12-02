set -e
# the comparison of the first and the second runs goes by the place of the line in its family (labels repeat in family C)
sed -i "16s/.*/    for pos, r in enumerate(got):/; 17s/.*/        r['fam'] = fam; r['pos'] = pos; rows.append(r)/" mkpart3b.py
sed -i "21s/.*/            r = ast.literal_eval(l); first[(fam, len([1 for q in first if q[0] == fam]))] = r/" mkpart3b.py
sed -i "49s/.*/same = sum(1 for r in rows if (r['fam'], r['pos']) in first and first[(r['fam'], r['pos'])]['label'] == r['label'] and all(first[(r['fam'], r['pos'])][k] == r[k] for k in KEYS))/; 50s/.*/both = sum(1 for r in rows if (r['fam'], r['pos']) in first)/" mkpart3b.py
sed -n '16,17p;21p;49,50p' mkpart3b.py | cut -c1-200
