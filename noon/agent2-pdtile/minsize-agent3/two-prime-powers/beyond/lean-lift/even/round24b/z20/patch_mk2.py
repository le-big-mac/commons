"""one-off edit of mkresult.py: the column "largest met" of Theorem 7 takes the largest |Z| of test_c.out for three rows."""
p = 'mkresult.py'; s = open(p, encoding='utf-8').read()
old = "for old, new in REPL:\n"
assert s.count(old) == 1
add = ("tc = {m.group(1): int(m.group(2)) for m in re.finditer(r'row (\\d+), seed 1: .*?largest \\|Z\\| (\\d+)', rd('test_c.out'))}\n"
       "assert set(tc) == {'1064', '1244', '1622', '866'} and tc['1622'] <= 32256\n"
       "REPL.append((\"| Lemma C (33058 with T20's column 5568) | |\", \"| Lemma C (33058 with T20's column 5568) | %d |\" % tc['1064']))\n"
       "REPL.append((\"| Lemma 2; R1244: 36·146 | |\", \"| Lemma 2; R1244: 36·146 | %d |\" % tc['1244']))\n"
       "REPL.append((\"| R866's Lemma III866 | 31850 |\", \"| R866's Lemma III866 | %d |\" % max(31850, tc['866'])))\n")
s = s.replace(old, add + old)
open(p, 'w', encoding='utf-8').write(s); print('patched')
