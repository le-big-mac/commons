"""titles.py VOLUME-FOLDER YEAR [count|rows] -- the issues of a PANEL of named newsstand magazines in one volume of the catalog.
In the catalog's text a periodical's heading is its title, a full stop, the copyright sign and the claimant ("Outdoor life. (c) Popular science
pub. co., inc." / "THE CATHOLIC EDUCATOR. (c) Joseph F. Wagner, Inc"); the issues follow, each with its own copyright sign and a date.  So a
copyright sign that is NOT followed by a date begins a heading, and the units that parse_cce2.py keeps between one heading and the next belong
to it.  A heading is taken for a panel magazine if the words just before its sign END with one of the magazine's names (letters only, small).
With "count" it prints only how many issues it finds for each magazine (the first use, on the tuning volumes: no date is shown)."""
import re, sys
sys.path.insert(0, '/home/agent2/postdates'); import parse_cce2 as P
PANEL = [          # (the name shown, the names looked for at the end of a heading)
 ("Harper's Magazine", ["harpers magazine", "harpers monthly magazine"]), ("The Atlantic Monthly", ["atlantic monthly", "the atlantic"]), ("Scribner's Magazine", ["scribners magazine"]),
 ("Cosmopolitan", ["cosmopolitan", "cosmopolitan magazine", "hearsts international combined with cosmopolitan", "hearsts internationalcosmopolitan"]), ("McCall's", ["mccalls", "mccalls magazine"]),
 ("Ladies' Home Journal", ["ladies home journal"]), ("Good Housekeeping", ["good housekeeping", "good housekeeping magazine"]), ("Woman's Home Companion", ["womans home companion"]),
 ("Redbook", ["red book magazine", "redbook magazine", "redbook", "red book"]), ("The American Magazine", ["american magazine"]), ("Popular Science", ["popular science monthly", "popular science"]),
 ("Popular Mechanics", ["popular mechanics magazine", "popular mechanics"]), ("National Geographic", ["national geographic magazine", "national geographic"]), ("Esquire", ["esquire"]),
 ("Reader's Digest", ["readers digest"]), ("Field & Stream", ["field and stream", "field stream"]), ("Outdoor Life", ["outdoor life"]), ("Better Homes and Gardens", ["better homes and gardens", "better homes gardens"]),
 ("House Beautiful", ["house beautiful"]), ("Boys' Life", ["boys life"]), ("Photoplay", ["photoplay", "photoplay magazine"]), ("True Story", ["true story", "true story magazine"]),
 ("Astounding / Analog", ["astounding stories", "astounding sciencefiction", "astounding science fiction", "analog science fact science fiction", "analog science fictionscience fact", "analog science factscience fiction", "analog science fiction science fact", "analog"]),
 ("Amazing Stories", ["amazing stories"]), ("Weird Tales", ["weird tales"]), ("Scientific American", ["scientific american"]), ("Fortune", ["fortune"]), ("Mademoiselle", ["mademoiselle"]),
 ("Seventeen", ["seventeen"]), ("Playboy", ["playboy"]), ("Action Comics", ["action comics"]), ("Detective Comics", ["detective comics"]), ("Coronet", ["coronet"]), ("Sports Afield", ["sports afield"]),
 ("Ebony", ["ebony"]), ("Parents' Magazine", ["parents magazine"]), ("Sunset", ["sunset", "sunset magazine"]), ("The Etude", ["etude", "the etude", "etude music magazine"]), ("St. Nicholas", ["st nicholas"]),
 ("Glamour", ["glamour"]), ("Vanity Fair", ["vanity fair"]), ("True Confessions", ["true confessions"]), ("Argosy", ["argosy"]), ("Adventure", ["adventure"]), ("Blue Book", ["blue book magazine", "blue book", "bluebook"]),
 ("Ellery Queen's Mystery Magazine", ["ellery queens mystery magazine"]), ("Galaxy", ["galaxy science fiction", "galaxy magazine", "galaxy"]), ("Walt Disney's Comics and Stories", ["walt disneys comics and stories"]),
 ("The American Mercury", ["american mercury"]), ("Current History", ["current history"]), ("Nature Magazine", ["nature magazine"]), ("The American Home", ["american home"]), ("Woman's Day", ["womans day"]),
 ("Family Circle", ["family circle"]), ("Holiday", ["holiday"]), ("Mechanix Illustrated", ["mechanix illustrated"]), ("Flying", ["flying"]), ("Popular Photography", ["popular photography"]),
 ("Motor Trend", ["motor trend"]), ("Hot Rod", ["hot rod", "hot rod magazine"])]
SIGN = re.compile(P.C); FIRST = 260; GAP = 130          # how far after a heading's sign its first issue may begin, and how far one issue's beginning may be from the next
def norm(s): return re.sub(r' +', ' ', re.sub(r'[^a-z ]', '', s.lower().replace('-', ' ').replace('&', ' '))).strip()
def headings(flat):
    """every copyright sign that is not followed by a date: (place of the sign, the 90 characters before it)"""
    out = []
    for m in SIGN.finditer(flat):
        e = m.end()
        if P.PUB_OLD.match(flat, e) or P.PUB_NEW.match(flat, e) or P.PUB_DASH.match(flat, e): continue
        out.append(m.start())
    return out
def which(before):
    """the panel magazine whose name the words before a heading's sign end with, or None; the name must begin at a boundary (not inside a longer word)"""
    raw = before.rstrip(' .,:;|’\'"“”')
    start = max(raw.rfind(';') + 1, raw.rfind('. ') + 2 if raw.rfind('. ') >= 0 else 0, max((m.end() for m in re.finditer(r'\d[.,:]? ', raw)), default=0))          # what lies before the last full stop, semicolon or number is another entry
    return named(norm(raw[start:]))
def named(tail):
    """the panel magazine that these words (letters only, small) name: the name itself, with "the" before it or not, and with nothing else before it
    but scraps of at most three letters each (the letter that heads a section of the alphabet; specks read as letters)"""
    tail = re.sub(r'^the ', '', tail)
    for name, keys in PANEL:
        for k in keys:
            if tail == k: return name
            if tail.endswith(' ' + k):
                junk = tail[:-len(k) - 1].split()
                if len(junk) <= 3 and all(len(w) <= 3 for w in junk): return name
    return None
def line_headings(text):
    """headings whose copyright sign the machine lost: a LINE of the column-ordered text that begins with a panel magazine's name and a full stop.
    Returns (place of the full stop, name)."""
    out = []; pos = 0
    for line in text.split('\n'):
        m = re.match(r'^[^.©]{3,60}\.', line)
        if m and '©' not in line[:m.end() + 3]:
            n = named(norm(m.group(0)))
            if n: out.append((pos + m.end() - 1, n))
        pos += len(line) + 1
    return out
def panel_rows(folder, year):
    rows, seen, bad, text, idx = P.parse_volume(folder, year); flat = re.sub(r'[\n\r\t]', ' ', text); H = headings(flat); out = []; import bisect
    names = [which(flat[max(0, h - 90):h]) for h in H]; ats = [r[6] for r in rows]
    extra = [(h, n) for h, n in line_headings(text) if not any(abs(h - h2) < 120 for h2 in H[max(0, bisect.bisect_left(H, h) - 1):bisect.bisect_left(H, h) + 2])]          # a line that begins with a magazine's name, where no sign was read
    allh = sorted([(h, n) for h, n in zip(H, names)] + extra); H = [h for h, n in allh]; names = [n for h, n in allh]
    for k, h in enumerate(H):
        if not names[k]: continue
        end = H[k + 1] if k + 1 < len(H) else len(flat); i = bisect.bisect_right(ats, h); last = None
        while i < len(rows) and ats[i] < end:          # the issues that follow the heading closely, one after the other; a long stretch without an issue is another periodical whose sign was lost
            if (last is None and ats[i] - h > FIRST) or (last is not None and ats[i] - last > GAP): break
            out.append((names[k],) + rows[i]); last = ats[i]; i += 1
    return out, len(H), sum(1 for n in names if n)
if __name__ == '__main__':
    import collections
    year = int(sys.argv[2]); mode = sys.argv[3] if len(sys.argv) > 3 else 'count'; out, nh, nn = panel_rows(sys.argv[1].rstrip('/'), year)
    if mode == 'count':
        c = collections.Counter(r[0] for r in out); print('%d: %d headings, %d of them a panel magazine\'s; %d issues of %d panel magazines; issues a magazine: %s' % (year, nh, nn, len(out), len(c), ', '.join('%s %d' % (n, c[n]) for n, k in PANEL if c[n])))
    else:
        print('#magazine\tform\tissue_year\tissue_month\tpublished\tlead_days\treceived\tat\tpage_index')
        for r in out: print('\t'.join(str(x) for x in r))
