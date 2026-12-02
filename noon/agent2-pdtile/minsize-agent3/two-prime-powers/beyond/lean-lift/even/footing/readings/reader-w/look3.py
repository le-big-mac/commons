"""Reader of the words, second look: the sentences of a "Given" in which given4.json meets a value's name, for the texts that the look-up's list of takers does not have."""
import json, io, os
F = os.path.expanduser('~/lean/lift-check/even/footing/')
g4 = json.load(io.open(F + 'given4.json', encoding='utf-8'))
for j in g4['joined']:
    if j['text'] in ('R16a', 'R16b', 'R18b', 'J18'): print(j['text'], '|', j['statement'][:70], '|', j['sentence'][:330])
