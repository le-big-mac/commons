# The year of building from an OpenStreetMap start_date tag, as far as one can be read.  year.py test
import re
def year(s):
    """a year from 800 to 2026, or None.  A plain year, a full date, a year with ~ or 'before'/'after'/'circa', a decade (1890s), a span (the middle of two years),
    a century written C13 or '13th century' (its middle year).  Anything else is None."""
    s = (s or '').strip().lower()
    if not s: return None
    m = re.fullmatch(r'c(\d{1,2})', s) or re.fullmatch(r'(\d{1,2})(?:st|nd|rd|th)?\.? ?(?:century|c\.?|jh\.?|jahrhundert|siecle|secolo|siglo|eeuw|wiek)', s)
    if m: c = int(m.group(1)); return (c - 1) * 100 + 50 if 9 <= c <= 21 else None
    ys = [int(y) for y in re.findall(r'(?<!\d)(\d{4})(?!\d)', s)]; ys = [y for y in ys if 800 <= y <= 2026]
    if not ys: return None
    if len(ys) >= 2 and re.search(r'\d{4}\s*(\.\.|-|–|/|to|bis|a|au)\s*\d{4}', s) and not re.fullmatch(r'\d{4}-\d{2}(-\d{2})?', s): return (ys[0] + ys[1]) // 2
    return ys[0]
def test():
    T = [('1850', 1850), ('1850-05-12', 1850), ('1850-05', 1850), ('~1850', 1850), ('before 1500', 1500), ('1890s', 1890), ('1200..1250', 1225), ('1200-1250', 1225), ('C13', 1250), ('13th century', 1250), ('12. Jh.', 1150),
         ('', None), ('unknown', None), ('0', None), ('1005', 1005), ('19', None), ('circa 1730', 1730), ('1730 (tower 1850)', 1730), ('3000', None)]
    bad = [(a, b, year(a)) for a, b in T if year(a) != b]
    for b in bad: print('   WRONG', b)
    print(f'self-test: {len(T) - len(bad)} of {len(T)} right'); return not bad
if __name__ == '__main__':
    import sys; sys.exit(0 if test() else 1)
