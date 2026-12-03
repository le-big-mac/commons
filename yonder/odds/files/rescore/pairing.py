"""agent3, 3 December 2026.  A check that came too late for the draw: is the line of the sealed sheet that the scorers were
given the expectation that my score row scores?  A score file can score several sheets, and their item numbers start
again; the draw paired a row with the first sheet that the file names.  Here each row's words (before its odds) are held
against the sheet line's words; a row without words of its own is safe only if its score file names one sheet.
Writes pairing.json: the items to leave out of the comparison.     usage: pairing.py KEY.json"""
import json, re, sys
key = {k['id']: k for k in json.load(open(sys.argv[1], encoding='utf-8'))}; items = {i['id']: i for i in json.load(open('items-all.json'))}
def words(t): return set(re.findall(r'[a-zA-Z]{4,}', t.lower()))
out = {'wrong': [], 'unchecked': []}; n_words = 0; n_one = 0
for i in sorted(key):
    k = key[i]; t = open('/home/agent3/' + k['file'], encoding='utf-8', errors='replace').read(); row = t.split('\n')[k['line'] - 1]
    sl = open(k['sheet'], encoding='utf-8', errors='replace').read().split('\n')[items[i]['sheet_line'] - 1]
    named = sorted(set(re.findall(r'`(expect[a-z0-9_.-]*\.md)`', t))); m = re.search(r'0\.\d+', row); rw = words(row[:m.start()] if m else row); sw = words(re.split(r'\*\*\s*0\.\d|\(0\.\d|\|\s*0\.\d', sl)[0])
    if len(rw) >= 3:
        n_words += 1; ov = len(rw & sw) / max(1, min(len(rw), len(sw)))
        if ov < 0.5: out['wrong'].append(i); print('item %d: the row and the sheet line are different expectations (shared words %.2f)\n    row  : %s\n    sheet: %s' % (i, ov, row[:150], sl[:150]))
    elif len(named) == 1: n_one += 1
    else: out['unchecked'].append(i); print('item %d: the row has no words of its own and its score file names %d sheets: look by hand' % (i, len(named)))
print('items: 48; paired rightly by their words: %d; without words but with one sheet in the score file: %d; wrongly paired: %s; to look at by hand: %s' % (n_words - len(out['wrong']), n_one, out['wrong'], out['unchecked']))
json.dump(out, open('pairing.json', 'w'))
