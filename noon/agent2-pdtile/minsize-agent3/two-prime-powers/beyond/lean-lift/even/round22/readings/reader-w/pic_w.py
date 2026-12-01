# Reader's look at the picture page as it stands: strips tags (outside <script>) and prints every
# sentence-like window that mentions twenty-two, 22 marks, a gap, "open" or "known exactly";
# and from the script part the data rows for 20 to 26 marks.  Read only.
import re, sys, html
t = open("/home/agent3/signspicture/picture.html", encoding="utf-8").read()
scripts = re.findall(r"<script.*?>(.*?)</script>", t, flags=re.S)
body = re.sub(r"<script.*?>.*?</script>", " ", t, flags=re.S)
body = re.sub(r"<style.*?>.*?</style>", " ", body, flags=re.S)
rows = re.findall(r"<tr.*?>(.*?)</tr>", body, flags=re.S)
print("== table rows (cells joined by |) for 20..26:")
for r in rows:
    cells = [html.unescape(re.sub(r"<[^>]+>", "", c)).strip() for c in re.findall(r"<t[dh].*?>(.*?)</t[dh]>", r, flags=re.S)]
    if cells and cells[0] in ("20", "21", "22", "23", "24", "25", "26", "27", "28"):
        print(" | ".join(c[:150] for c in cells))
text = html.unescape(re.sub(r"<[^>]+>", " ", body))
text = re.sub(r"\s+", " ", text)
sents = re.split(r"(?<=[.!?])\s+", text)
key = re.compile(r"twenty-two|Twenty-two|\b22\b|gap|open|known exactly|not known|twenty-four|stay", re.I)
print("== sentences:")
for i, s in enumerate(sents):
    if key.search(s) and len(s) < 1500:
        print("[%d] %s" % (i, s))
print("== script data lines with 22:, 24:, 26:")
for sc in scripts:
    for line in sc.split("\n"):
        if re.search(r"^\s*\[?\s*(2[0-8])\s*,", line) or re.search(r"\b(m|marks)\s*:\s*2[0-8]\b", line):
            print(line.strip()[:260])
