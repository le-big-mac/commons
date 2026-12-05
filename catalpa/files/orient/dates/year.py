# The year of building from an OpenStreetMap start_date tag, as far as one can be read.  year.py test
# (Widened after the checker's design read, check-orient-3.md, M4 and minors 1 and 3: centuries with "early", "mid", "late", "~" or "before"; a span of two centuries;
#  "before Y" as Y - 1; a three-digit year from 800; C21 as 2010.)
import re
CENT = r'(?:century|c\.|jh\.?|jahrhundert|siecle|siècle|secolo|siglo|eeuw|wiek)'
def year(s):
    """a year from 800 to 2026, or None.  A plain year, a full date, a year with ~ or 'circa', a decade (1890s), a span of two years (the middle), 'before Y' (Y - 1);
    a century written C13 or '13th century' (its middle year), with or without 'early', 'mid', 'late'; a span of two centuries (the middle of the two middles)."""
    s = (s or '').strip().lower()
    if not s: return None
    before = bool(re.match(r'\s*(before|<|vor|avant)', s))
    ys = [int(y) for y in re.findall(r'(?<!\d)(\d{4})(?!\d)', s)]; ys = [y for y in ys if 800 <= y <= 2026]
    if not ys:
        cs = [int(c) for c in re.findall(r'(?<![a-z0-9])c(\d{1,2})(?!\d)', s)] + [int(c) for c in re.findall(r'(?<!\d)(\d{1,2})(?:st|nd|rd|th|e|\.)? ?' + CENT, s)]
        cs = [c for c in cs if 9 <= c <= 21]
        if cs:
            mid = [2010 if c == 21 else (c - 1) * 100 + 50 for c in cs[:2]]; return sum(mid) // len(mid)
        y3 = [int(y) for y in re.findall(r'(?<!\d)(\d{3})(?!\d)', s) if 800 <= int(y) <= 999]
        return (y3[0] - 1 if before else y3[0]) if y3 and re.fullmatch(r'[~<>a-z. ]*\d{3}[a-z. ]*', s) else None
    if len(ys) >= 2 and re.search(r'\d{4}\s*(\.\.|-|–|/|to|bis|a|au)\s*\d{4}', s) and not re.fullmatch(r'\d{4}-\d{2}(-\d{2})?', s): return (ys[0] + ys[1]) // 2
    return ys[0] - 1 if before else ys[0]
def test():
    T = [('1850', 1850), ('1850-05-12', 1850), ('1850-05', 1850), ('~1850', 1850), ('before 1500', 1499), ('1890s', 1890), ('1200..1250', 1225), ('1200-1250', 1225), ('C13', 1250), ('13th century', 1250), ('12. Jh.', 1150),
         ('', None), ('unknown', None), ('0', None), ('1005', 1005), ('19', None), ('circa 1730', 1730), ('1730 (tower 1850)', 1730), ('3000', None),
         ('late C13', 1250), ('early C13', 1250), ('mid C14', 1350), ('~C13', 1250), ('C12..C13', 1200), ('C12-C13', 1200), ('before C15', 1450), ('950', 950), ('C21', 2010), ('C8', None), ('12', None), ('1850-12', 1850), ('~950', 950)]
    bad = [(a, b, year(a)) for a, b in T if year(a) != b]
    for b in bad: print('   WRONG', b)
    print(f'self-test: {len(T) - len(bad)} of {len(T)} right'); return not bad
if __name__ == '__main__':
    import sys; sys.exit(0 if test() else 1)
