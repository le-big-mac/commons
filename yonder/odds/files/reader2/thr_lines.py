"""reader2, third look: the two left-out lines with further brackets that would read as a verdict, in full."""
import json
RF = json.load(open('rows_full.json', encoding='utf-8'))
for o in RF:
    if o['set'] == 'unread' and ((o['file'].endswith('score-referees-keven.md') and o['line'] == 18) or (o['file'].endswith('score-reader.md') and o['line'] == 5 and '(0.02)' in o['full'])):
        print(o['file'], o['line']); print('   ', o['full'][:1500]); print()
