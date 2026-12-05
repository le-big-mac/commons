"""extract2.py PAGESDIR OUT.tsv GROUP=Name|Name[;Word|Word] ... -- the WIDER rule, written after the sealed sheet was scored and its rule found too
narrow.  Two kinds of thing are taken from a page's recognised words:

  D  a dateline (shapes p and d of extract.py), when the place stands in capitals, OR stands first on a printed line and the date is followed
     as a dispatch's is: by a full stop, a dash or the like, by a year, or by a capital letter; not by a comma and more list.  (From 1890
     the Tribune set its datelines in small letters; a shipping list's "Liverpool, June 5th, July 5th, lat. 42" must stay out.)
     Places that only share a name are left out: New London, East Liverpool, a London or Liverpool followed by a province or state.
     Not counted either: a place in capitals that does not begin its printed line and follows one of the words from, of, for, to, at, via,
     on, steamer, ship, steamship ("ASIA, from BOSTON, Wednesday, Dec. 10", "CITY OF PARIS ... SATURDAY, November 17": sailing notices).
  V  the steamer's dates, in two forms only (a looser rule, any of the group's words within 60 characters, was tried on other places and
     was right in about 13 of 32):
       (a) the group's WORD, then at most three more capitalised words, then one of dates, advices, papers, accounts, intelligence:
           "London and Liverpool dates of the 30th ult.", "Havana dates to the 8th inst.";
       (b) one of those five words, then "from", at most three capitalised words, and the group's WORD:
           "Her dates from Liverpool are to Wednesday, July 1.", "we have advices from London to the evening of the 6th inst.";
     and beginning within 34 characters after that, "to" or "of" and a day: "the 30th", "30th" (a bare number without "the" does not count:
     "to 4 o'clock"), with a month after it ("the 16th of February") or "inst." or "ult."; or a month and a day ("Oct. 27").
     With "inst." the day is of the issue's month, with "ult." of the month before; otherwise it is the latest such day not after the issue.
     The group's WORDS are its names and any given after a semicolon ("Europe", "California").

The AGE is the issue's date less that day, as in extract.py; ages from -30 to 90 are kept (a D dated after its issue cannot be news and
is kept to show how often the rule errs; a V cannot be dated after its issue but through "inst.").
Columns: paper, issue, page, group, place or word as printed, kind (D or V), how it stands (caps, line; for V: -), shape, age, words around."""
import datetime, glob, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from extract import MON, MRE, nearest, nearest_dom, place_re, stands, datelines
NOT_THE_PLACE = re.compile(r'(?:New|East|West|North|South|Little)[\s-]+$', re.I)          # before the name
PROVINCE = re.compile(r'^\s*,?\s*(?:C\.\s?W|Canada|Ont|Ohio|O\.|N\.\s?S|Conn|Ct|Ky|Eng\b)', re.I)          # after the name (", Eng" is the place itself but then a letter's address line in an advertisement)
BEFORE = re.compile(r'(?<![A-Za-z])(?:from|of|for|to|at|via|on|steamer|ship|steamship)[\s.,]{1,3}$', re.I)          # a sailing notice's word before the place
MARK = re.compile(r'^(?:st|nd|rd|th|d)?\s{0,2}(?:[.;:]|[—–\-=~]|,?\s{0,2}1[789]\d\d(?!\d)|\s{1,3}[A-Z])')          # what follows the day in a dispatch's dateline
def D_lines(text, issue, names):
    out = []
    for pos, name, shape, age in datelines(text, issue, names):
        if shape not in ('p', 'd'): continue
        n = len(text[pos:]) - len(re.sub('^' + place_re(name), '', text[pos:], count=1, flags=re.I))
        if NOT_THE_PLACE.search(text[max(0, pos - 8):pos]) or PROVINCE.match(text[pos + n:pos + n + 12]): continue
        head = stands(text, pos, n)
        if head == 'mid': continue
        if head == 'caps' and text[:pos].rsplit('\n', 1)[-1].strip() and BEFORE.search(text[max(0, pos - 14):pos]): continue
        if head == 'line':
            m = re.match(place_re(name) + r'(?:(?!\.\s+[A-Z])[^\n]){0,30}?(?<![A-Za-z])' + MRE + r'\.?,?\s{0,3}\d{1,2}', text[pos:pos + 80], re.I) or re.match(place_re(name) + r'[,.:;]?\s{1,3}\d{1,2}(?:st|nd|rd|th|d)?\.?,?\s{1,3}' + MRE, text[pos:pos + 80], re.I)
            if not m or not MARK.match(text[pos + m.end():pos + m.end() + 12]): continue
        out.append((pos, text[pos:pos + n], 'D', head, shape, age))
    return out
KEY = re.compile(r'(?<![A-Za-z])(?:dates|advices|papers|accounts|intelligence)(?![A-Za-z])', re.I)
CAPW = r"[A-Z][A-Za-z.\-]+"
DAY = re.compile(r'(?<![A-Za-z])(?:to|of)\s+(?:the\s+)?(?:(?:evening|morning|afternoon|night)\s+of\s+)?(?:[A-Z][a-z]+day,?\s+)?(?:(?:the\s+(\d{1,2})(?:st|nd|rd|th|d)?|(\d{1,2})(?:st|nd|rd|th|d))(?![A-Za-z0-9])(?:\.?,?\s{0,2}(?:of\s+)?(?:' + MRE + r'|(inst|ult|uit|nlt)))?|' + MRE + r'\.?,?\s{0,3}(\d{1,2})(?![\dA-Za-z]))')
def V_lines(text, issue, words):
    out = []; W = '(?i:(?<![A-Za-z])(?:' + '|'.join(r'[\s-]+'.join(re.escape(x) for x in re.split(r'[\s-]+', w)) for w in words) + r')(?![A-Za-z]))'
    A = re.compile('(' + W + r')(?:[,\s]+(?:(?:and|&)\s+)?' + CAPW + r'){0,3}[,\s]+$'); B = re.compile(r'^\s+(?:received\s+)?from\s+(?:(?:the\s+)?' + CAPW + r'[,\s]+(?:(?:and|&)\s+)?){0,3}(' + W + ')')
    for m in KEY.finditer(text):
        a = A.search(text[max(0, m.start() - 70):m.start()]); b = None if a else B.search(text[m.end():m.end() + 70])
        if not a and not b: continue
        start = m.end() if a else m.end() + b.end(); d = DAY.search(text[start:start + 80])
        if not d or d.start() > 34: continue          # the "to" or "of" begins within 34 characters; the day and its month may run on
        day = d.group(1) or d.group(2)
        if day and not d.group(3):
            age = nearest_dom(issue, int(day), {'uit': 'ult', 'nlt': 'ult'}.get((d.group(4) or '').lower(), (d.group(4) or '').lower())); shape = 'u'
        else:
            mon, dd = (d.group(3), int(day)) if day else (d.group(5), int(d.group(6))); c = []
            for y in (issue.year - 1, issue.year):
                try: c.append((issue - datetime.date(y, MON[mon[:3].lower()], dd)).days)
                except ValueError: pass
            c = [x for x in c if x >= 0]; age = min(c) if c else None; shape = 'm'
        if age is None or age > 90 or age < -30: continue
        out.append((m.start(), (a or b).group(1), 'V', '-', shape, age))
    return out
if __name__ == '__main__':
    D, OUT = sys.argv[1], sys.argv[2]; groups = []
    for a in sys.argv[3:]:
        g, rest = a.split('='); names = rest.split(';')[0].split('|'); more = rest.split(';')[1].split('|') if ';' in rest else []; groups.append((g, names, names + more))
    rows = pages = 0
    with open(OUT, 'w', encoding='utf-8') as f:
        f.write('paper\tissue\tpage\tgroup\tplace\tkind\thead\tshape\tage\twords\n')
        for p in sorted(glob.glob(os.path.join(D, '*', '*', 'p*.txt'))):
            paper, day, pg = p.split(os.sep)[-3], p.split(os.sep)[-2], int(os.path.basename(p)[1:3]); issue = datetime.date.fromisoformat(day); t = open(p, encoding='utf-8', errors='replace').read(); pages += 1
            for g, names, words in groups:
                for pos, shown, kind, head, shape, age in sorted(D_lines(t, issue, names) + V_lines(t, issue, words)):
                    w = re.sub(r'\s+', ' ', t[max(0, pos - 70):pos + 130]).replace('\t', ' '); f.write('%s\t%s\t%d\t%s\t%s\t%s\t%s\t%s\t%d\t%s\n' % (paper, day, pg, g, re.sub(r'\s+', ' ', shown), kind, head, shape, age, w)); rows += 1
    print('%d pages read; %d datelines and steamer\'s dates written to %s' % (pages, rows, os.path.basename(OUT)))
