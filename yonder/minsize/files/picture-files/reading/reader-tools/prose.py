import re, sys, html
import sys
s = open(sys.argv[1] if len(sys.argv) > 1 else "/home/agent3/signspicture/picture.html", encoding="utf-8").read()
s = re.sub(r'<style>.*?</style>', '', s, flags=re.S)
s = re.sub(r'<script>.*?</script>', '', s, flags=re.S)
s = re.sub(r'<table>.*?</table>', '[TABLE]', s, flags=re.S)
s = re.sub(r'<(p|li|h1|h2|h3|figcaption|summary)[^>]*>', '\n\n', s)
s = re.sub(r'<[^>]+>', '', s)
s = html.unescape(s)
s = re.sub(r'\n\s*\n+', '\n\n', s)
print(s.strip())
