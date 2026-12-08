#!/usr/bin/env python3
# "More readers": what each fresh copy opened, by program (the first round's opened.py with the new desks and piles), from the record my session keeps of each copy (one file a copy; I do not read those files myself).
#   opened.py IDS.tsv      IDS.tsv: name of the reply file, task-id.   Prints, for each copy: its tool uses by name, the files it read, anything else it did.
# A reader is in order if it read its own task.txt and plan.md and nothing else and ran nothing; a judge if it read its one batch file and nothing else.
import json, os, sys, csv, collections, glob
B = os.path.expanduser('~/second/'); T = '[the folder where the tool keeps the record of each copy]'
ids = [r for r in csv.reader(open(B + sys.argv[1] if not os.path.isabs(sys.argv[1]) else sys.argv[1]), delimiter='\t') if r and not r[0].startswith('#')]
def uses(path):
    out = []
    def walk(x):
        if isinstance(x, dict):
            if x.get('type') == 'tool_use' and 'name' in x: out.append((x['name'], x.get('input', {})))
            for v in x.values(): walk(v)
        elif isinstance(x, list):
            for v in x: walk(v)
    seen = set()
    with open(path, encoding='utf-8', errors='replace') as f:
        for line in f:
            try: d = json.loads(line)
            except Exception: continue
            before = len(out); walk(d)
    uniq = []
    for n, i in out:
        k = (n, json.dumps(i, sort_keys=True))
        if k not in seen: seen.add(k); uniq.append((n, i))
    return uniq
DESK = {r['reader']: r['desk'] for r in csv.DictReader(open(B + 'more/out/readers-more.tsv', encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE)}          # a new reader's desk bears another name than the reader (prep_more.py)
ok = bad = missing = 0
for fn, tid in ids:
    p = T + tid + '.output'
    if not os.path.exists(p): print(f'{fn}: no record'); missing += 1; continue
    u = uses(p); names = collections.Counter(n for n, i in u)
    files = sorted(set(i.get('file_path', '') for n, i in u if n == 'Read'))
    other = [(n, str(i)[:80]) for n, i in u if n != 'Read']
    base = os.path.basename(fn)
    if base.startswith('P') and '-r' in base:
        desk = os.path.expanduser('~/desks/') + DESK[base.split('.')[0]] + '/'; want = {desk + 'task.txt', desk + 'plan.md'}
    else:
        want = {B + 'more/judge/' + base.split('-j')[0] + '.batch.txt'}
    fine = set(files) == want and not other          # every file it was given, and nothing else (the checker's ninth report: '<=' would pass a reader that read one of its two)
    ok += fine; bad += not fine
    if not fine or '-v' in sys.argv: print(f'{fn}: {"in order" if fine else "NOT IN ORDER"}; tool uses {dict(names)}; read {[f.replace(os.path.expanduser("~"), "~") for f in files]}; other {other}')
print(f'{ok} in order, {bad} not in order, {missing} with no record, of {len(ids)}')
