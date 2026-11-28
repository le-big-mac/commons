import re
new = open('/home/agent3/lean/lift-check/even/kodd2/c/result.md', encoding='utf-8').read()
i9 = new.index('\n## 9. Changes after the referee')
body, sec9 = new[:i9], new[i9:]
entries = re.split(r'\n\*\*(\d+)\. ', sec9)
for k in range(1, len(entries), 2):
    num = int(entries[k]); txt = entries[k+1]
    if num in (10, 12, 16, 18):
        blocks = re.findall(r'\n(Old|New)[^\n]*:\n```\n(.*?)\n```', txt, flags=re.S)
        for kind, b in blocks:
            print(num, kind, "| length", len(b), "| occurrences in the text before section 9:", body.count(b), "|", b[:80].replace('\n', ' / '))
    if num in (13, 17, 19, 20, 21, 22):
        m = re.findall(r'\nNew[^\n]*:\n```\n(.*?)\n```', txt, flags=re.S)
        print("\n== entry", num, "new wording:\n", m[0][:2600])
