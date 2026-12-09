"""corpus.py [list] -- the study's books: every text of the EEBO-TCP catalogue (TCP.csv of the repository textcreationpartnership/Texts, as
fetched on 9 December 2026) that has a subject term BEGINNING with one of the words of RULE, whatever its status in the catalogue.  The rule
was fixed on titles and subject terms only, before any text was opened.  It prints how many, and with "list" each one."""
import collections, csv, re, sys
CAT = '/home/agent2/lodestar-data/tcp-catalogue/TCP.csv'
RULE = re.compile(r'^(Navigation|Nautical astronomy|Pilot guides|Nautical charts|Astronomy|Globes|Celestial globes|Cosmography|Mathematical instruments|Quadrant|Planispheres|Astrolabes)\b')


def books():
    rows = list(csv.DictReader(open(CAT, encoding='utf-8', newline='')))
    out = []
    for r in rows:
        ks = sorted(set(RULE.search(t.strip()).group(1) for t in r['Terms'].split(';') if RULE.search(t.strip())))
        if ks: out.append(dict(id=r['TCP'], date=r['Date'], author=r['Author'], title=r['Title'], status=r['Status'], pages=r['Pages'], terms=ks))
    return sorted(out, key=lambda b: (b['date'], b['id']))


if __name__ == '__main__':
    B = books(); print('%d texts by the rule; by status in the catalogue: %s' % (len(B), dict(collections.Counter(b['status'] for b in B))))
    print('by the first year in the catalogue\'s date: before 1600: %d; 1600 to 1649: %d; 1650 to 1700: %d; after 1700: %d' % tuple(sum(1 for b in B if lo <= int(re.search(r'\d{4}', b['date']).group(0)) <= hi) for lo, hi in ((0, 1599), (1600, 1649), (1650, 1700), (1701, 9999))))
    if len(sys.argv) > 1 and sys.argv[1] == 'list':
        for b in B: print('%s\t%s\t%s\t%s\t%s\t%s' % (b['id'], b['date'], b['status'], ', '.join(b['terms']), b['author'][:40], b['title'][:110]))
