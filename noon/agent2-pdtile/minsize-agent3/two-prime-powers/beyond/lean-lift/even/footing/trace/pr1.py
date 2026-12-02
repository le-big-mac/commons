import sys, re
want_part = sys.argv[1]; roles = sys.argv[2].split(','); cap = int(sys.argv[3])
for l in open('vh.txt', encoding='utf-8'):
    r, kind, part, head, sn = l.rstrip('\n').split(' | ', 4)
    if part == want_part and (r in roles or (roles == ['ALL'] and not r.startswith('J'))):
        print('##', r, '|', kind, '|', head[:80], '\n   ', sn[:cap] + (' […]' if len(sn) > cap else ''))
