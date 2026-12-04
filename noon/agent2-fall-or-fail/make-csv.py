"""make-csv.py PRINTINGS.json DATES.json OUT.csv [WORDS.json [NAMES-LEFT-OUT.txt]] -- the table of printings as it is published: one row for each printing, with its scans' names at
the Internet Archive, the Archive's year and the year I checked (where I checked one), the word, the wording at each place, the program's sorting
(alone or with neighbours: faulty, see the write-up), the marks in the paragraph, and the sentence as recognised, where the scan is open and its
paragraph was read.  The line that the open search shows for a lent book is not copied.  A few scans' names are left out (one is a long hexadecimal
number that my own scans for stray identifiers would stop at, one names a site I would rather not point to); each such scan is given by its title
alone.  Which names: a list in a file that is not published, given as the last argument; without it no name is left out."""
import sys, json, csv, re
D = json.load(open(sys.argv[1], encoding='utf-8')); C = json.load(open(sys.argv[2], encoding='utf-8')); W = json.load(open(sys.argv[4], encoding='utf-8')) if len(sys.argv) > 4 else {}
OUT = set(open(sys.argv[5], encoding='utf-8').read().split()) if len(sys.argv) > 5 else set()
def name(i): return '(name left out)' if i in OUT else i
n = 0
with open(sys.argv[3], 'w', encoding='utf-8', newline='') as f:
    w = csv.writer(f); w.writerow(['scans', 'title', 'year_by_the_archive', 'year_checked', 'word_as_recognised', 'word_by_eye_where_it_differs', 'read_from', 'lent_only', 'opens', 'ought', 'after_a_cause', 'goes_on', 'later_sentence', 'sorting_by_program', 'marks', 'sentence_as_recognised'])
    for r in sorted(D['printings'], key=lambda r: (r['year'] or 9999, r['title'])):
        para = 'paragraph' in r['sources']; c = C.get(r['ids'][0])
        w.writerow([' '.join(name(i) for i in r['ids']), r['title'][:120], r['year'] or '', ('' if c is None else ('none' if c['year'] is None else c['year'])), r['word'], next((W[i]['word'] for i in r['ids'] if i in W), ''), 'paragraph' if para else 'search line', 'yes' if r['restricted_only'] else '',
                    r['opens'], r['ought'], r['cause'], r['goes'], r['later'], r['form'], ' '.join(m.replace(' ', '-') for m in r['marks']), re.sub(r'\s+', ' ', r.get('words') or '')[:300] if para else '']); n += 1
print('printings.csv: %d rows' % n)
