"""arrival_signals.py BOXDIR BOX.tsv -- for each issue of the year, which signs of a fresh arrival of news from Europe stand in the recognised
words of pages 2 and 3: H a heading "... LATER FROM EUROPE" in capitals; A "ARRIVAL OF THE <steamer>" in capitals; W "arrived at her
wharf / at Boston / at this port" within 150 characters of a steamer's name; E Wilmer and Smith's "European Times" (the paper each steamer
brought); T "Telegraph" within 200 characters of a steamer's name or of "Europe"; D "Liverpool|London dates|papers|advices to|of the
Nth" (the day is printed after it); S "the steamer's news", "news by the <steamer>", "accounts per <steamer>".  One line for each issue
that has any, with the box's Liverpool day that morning and a mark where the box moved."""
import csv, os, re, sys
B = sys.argv[1]; R = sorted(csv.DictReader(open(sys.argv[2], encoding='utf-8', newline=''), delimiter='\t', quoting=csv.QUOTE_NONE), key=lambda r: r['date'])
SHIP = r'(?:Hibernia|Cambria|Britannia|Caledonia|Acadia|Great\s+Western|Great\s+Britain|Unicorn)'
P = [('H', re.compile(r'[A-Z-]{3,12}\s+DAYS?\s+LATER\s+FROM\s+EUROPE|LATER\s+FROM\s+EUROPE')), ('A', re.compile(r'ARR[A-Z]VAL\s+OF\s+THE\s+(?:STEAM\w*\s+)?' + SHIP.upper().replace('\\S+', r'\s+'))),
     ('W', re.compile(r'(?i)' + SHIP + r'[^.]{0,150}arrived\s+at\s+(?:her\s+wharf|Boston|this\s+port|East\s+Boston)|arrived\s+at\s+(?:her\s+wharf|Boston|East\s+Boston)[^.]{0,150}' + SHIP)),
     ('E', re.compile(r'(?i)European\s+Times')), ('T', re.compile(r'(?i)Telegraph[^.]{0,200}(?:' + SHIP + r'|from\s+Europe|foreign\s+news)|(?:' + SHIP + r'|foreign\s+news)[^.]{0,200}Telegraph')),
     ('D', re.compile(r'(?i)(?:Liverpool|London)\s+(?:dates|papers|advices|accounts)\s+(?:are\s+)?(?:to|of)\s+(?:the\s+)?(\d{1,2}(?:st|d|th)?|[A-Z][a-z]+\.?\s+\d{1,2})|advices\s+(?:are\s+)?from\s+Liverpool\s+to\s+(?:the\s+)?(\d{1,2}(?:st|d|th)?|[A-Z][a-z]+\.?\s+\d{1,2})')),
     ('S', re.compile(r"(?i)steamer's\s+news|news\s+(?:by|per)\s+the\s+(?:steamer\s+)?" + SHIP + r'|accounts\s+per\s+' + SHIP + r'|advices\s+(?:by|per)\s+(?:the\s+)?' + SHIP))]
prev = None
for r in R:
    codes = []
    for pg in (2, 3):
        f = os.path.join(B, r['date'], 'p%02d.txt' % pg)
        if not os.path.exists(f): continue
        t = open(f, encoding='utf-8', errors='replace').read()
        for c, rx in P:
            m = rx.search(t)
            if m:
                extra = ''
                if c == 'D': extra = '(' + re.sub(r'\s+', ' ', (m.group(1) or m.group(2) or '')) + ')'
                if c in ('H', 'A'): extra = '(' + re.sub(r'\s+', ' ', m.group(0))[:28] + ')'
                if c in ('W', 'S'): k = re.search('(?i)' + SHIP, m.group(0)); extra = '(' + re.sub(r'\s+', ' ', k.group(0)) + ')' if k else ''
                codes.append('%s%d%s' % (c, pg, extra))
    moved = prev is not None and r['liverpool'] != prev
    if codes or moved: print('%s box %s%s | %s' % (r['date'][5:], r['liverpool'][5:], ' MOVED' if moved else '      ', ' '.join(codes)))
    prev = r['liverpool']
