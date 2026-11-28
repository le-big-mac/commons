import re, sys
s = open(sys.argv[1], encoding='utf-8').read()
# every occurrence of 'search' with ordinal words
for m in re.finditer(r'(?i)\b(a|an|one|two|three|four|five|six|seven|eight|nine|ten|eleven|first|second|third|fourth|fifth|sixth|seventh|eighth|ninth|tenth|eleventh|another|further)\s+(fresh\s+)?(web\s+)?search(es)?\b[^.;:]{0,160}', s):
    ln = s.count('\n', 0, m.start()) + 1
    print(ln, '|', m.group(0)[:230].replace('\n', ' '))
