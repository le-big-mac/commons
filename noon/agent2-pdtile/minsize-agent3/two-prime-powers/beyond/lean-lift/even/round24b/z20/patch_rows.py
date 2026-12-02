"""one-off edit of rows_after.py (last replacements): four more sums, and the output goes to a file."""
p = 'rows_after.py'; s = open(p).read()
old = " ('Remark 10, the record',"
new = (" ('Theorem 7, (8,6,6) with 452', E[(8, 6, 6)] + 452 + 4544, 32228), ('Theorem 7, (8,8,4) with 1120', E[(8, 8, 4)] + 1120 + 4512, 32288),\n"
       " ('Remark 10, 3206100 - 3205724', 3206100 - 3205724, 376), ('Remark 10, 3206110 - 3205724', 3206110 - 3205724, 386), ('Remark 10, 3206110 - 3205734', 3206110 - 3205734, 376),\n"
       " ('Remark 10, 3206100 - 3205596', 3206100 - 3205596, 504), ('Remark 10, 3206100 - 3205588', 3206100 - 3205588, 512),\n") + old
assert s.count(old) == 1; open(p, 'w').write(s.replace(old, new)); print('patched')
