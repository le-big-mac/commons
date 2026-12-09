"""life_in_paris.py DATADIR -- an unsealed look: Houssaye's letters to the New-York Tribune as a book of 1879 (Life in Paris; Letters on
Art, Literature and Society, New York, R. Worthington; the Internet Archive's scan lifeinparislette00hous, its machine reading kept
in DATADIR/archive-lifeinparis/text.txt).  Prints the title page as the machine reads it, the letters' date lines, and whether the
book has the dinner at Hugo's, a translator's name, or the word Tribune as a paper's name.  A line beginning FIG is read by
make-numbers.py."""
import re, sys
D = sys.argv[1].rstrip('/') + '/'; t = open(D + 'archive-lifeinparis/text.txt', encoding='utf-8', errors='replace').read(); f = re.sub(r'\s+', ' ', re.sub(r'-\s*\n\s*', '', t))
i = f.find('IFE IN'); print('the title page, as the machine reads it: ...%s...' % f[i - 2:i + 130])
MON = {'jan': 1, 'feb': 2, 'mar': 3, 'apr': 4, 'may': 5, 'jun': 6, 'jul': 7, 'aug': 8, 'sep': 9, 'oct': 10, 'nov': 11, 'dec': 12}
ds = re.findall(r'Paris, ([A-Z][a-z]{2,8})\.? (\d{1,2}), (18\d\d)', f); days = sorted((int(y), MON[m[:3].lower()], int(d)) for m, d, y in ds)
print('date lines with a year: %d; %s' % (len(ds), '; '.join('%s %s, %s' % x for x in ds)))
for name, pat in (('the dinner at Hugo\'s (atheists, believers, eternal spring)', r'(?i)atheis|believers|eternal spring'), ('a translator (translated by, translator)', r'(?i)translated by|translator'), ('the Tribune as a paper (New-York Tribune, the Tribune,)', r'New-?York Tribune|THE TRIBUNE|N\. ?Y\. Tribune')):
    print('%s: %d places' % (name, len(re.findall(pat, f))))
fmt = lambda x: '%d %s %d' % (x[2], ['', 'January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December'][x[1]], x[0])
print('FIG letters %d' % len(ds)); print('FIG first %s' % fmt(days[0])); print('FIG last %s' % fmt(days[-1])); print('FIG dinner %d' % len(re.findall(r'(?i)atheis|believers|eternal spring', f))); print('FIG translator %d' % len(re.findall(r'(?i)translated by|translator', f)))
