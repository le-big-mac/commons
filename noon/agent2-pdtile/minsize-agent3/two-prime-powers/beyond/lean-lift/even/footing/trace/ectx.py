import json, sys
g = json.load(open('graph.json', encoding='utf-8'))
for k in sys.argv[1].split(','):
    v = g['ctx'].get(k, [])
    print('==', k, len(v))
    for head, c in v[:int(sys.argv[2])]:
        print('   [', head[:70], '] …' + c + '…')
