"""made_up.py OUT.tsv -- a made-up table of finds whose lines can be worked by reading it, to try the scorer before any real find exists.
Seven rows.  C: 1843 (title-page, Britain), 1871 (record: does not count).  N: 1899 (title-page, America, hedged), 1921 (newspaper-date, LOC,
America, not hedged), 1935 (newspaper-date, LOC).  D: 1948 (title-page).  X: 1962 (title-page)."""
import sys
H = 'id\tyear\tbasis\tcollection\tplace\tkind\thedged\twhere\twords\n'
R = [('book-a', 1843, 'title-page', 'IA', 'Britain', 'C', 'n'), ('book-b', 1871, 'record', 'IA', 'Britain', 'C', 'n'), ('book-c', 1899, 'title-page', 'IA', 'America', 'N', 'y'), ('paper-d', 1921, 'newspaper-date', 'LOC', 'America', 'N', 'n'),
     ('paper-e', 1935, 'newspaper-date', 'LOC', 'America', 'N', 'y'), ('book-f', 1948, 'title-page', 'IA', 'Britain', 'D', 'n'), ('book-g', 1962, 'title-page', 'IA', 'Britain', 'X', 'n')]
open(sys.argv[1], 'w', encoding='utf-8').write(H + ''.join('%s\t%d\t%s\t%s\t%s\t%s\t%s\tp. 1\tmade up\n' % r for r in R))
print('''WORKED by reading the seven made-up rows:
  six rows count (C 1, N 3, X 1, D 1); one row's year is only a record's
  line 1: the earliest C that counts is 1843, not after 1860. FAILED
  line 2: the earliest N is 1899, after 1890. HELD
  line 3: 1899 less 1843 is 56 years. HELD
  line 4: the N of 1899 is hedged. HELD
  line 5: the D of 1948 is before 1950 (the X of 1962 is not). HELD
  line 6: the N of 1921 is in the Library of Congress's newspapers, before 1930. HELD
  line 7: the C of 1843 is before 1850. FAILED
  line 8: N from 1900 to 1949: two (1921, 1935); before 1900: one (1899). HELD
  line 9: no N before 1850. HELD
  line 10: the N of 1899 was published in America. FAILED
  so: 10 scored, 7 held, 3 failed, none void; the odds of the seven held are 0.70 0.55 0.55 0.45 0.50 0.80 0.85
''')
