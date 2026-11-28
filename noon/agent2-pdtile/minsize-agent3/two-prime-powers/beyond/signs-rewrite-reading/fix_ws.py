"""Whitespace only: a blank line before every list that follows a line of text, and four spaces for nested items,
so that the page's lists are lists in both renderers.  usage: fix_ws.py IN OUT"""
import sys, re
lines=open(sys.argv[1],encoding='utf-8').read().split('\n')
out=[]
is_item=lambda l: bool(re.match(r'^(- |\d+\. )',l))
is_nested=lambda l: l.startswith('  - ')
is_cont=lambda l: l.startswith('  ') and not l.startswith('  - ') and l.strip()!=''
for i,l in enumerate(lines):
    prev=out[-1] if out else ''
    if is_nested(l):
        if prev.strip()!='' and not prev.startswith('    - ') and not prev.startswith('    '):
            out.append('')
        out.append('    '+l[2:])
    elif is_cont(l):
        out.append('    '+l[2:])
    elif is_item(l):
        if prev.strip()!='' and not is_item(prev):
            out.append('')
        out.append(l)
    else:
        out.append(l)
open(sys.argv[2],'w',encoding='utf-8').write('\n'.join(out))
