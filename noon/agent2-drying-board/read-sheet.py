"""read-sheet.py FILE.xlsx -- read a spreadsheet file as data: list its parts, its sheets' names and, for each cell that has a formula
or a text, its address with the formula and the value it holds.  Nothing in the file is run: an .xlsx is a zip of XML texts, read
here with zipfile and a few regular expressions.  It stops if the file holds a macro part."""
import re, sys, zipfile, html
z = zipfile.ZipFile(sys.argv[1]); names = z.namelist()
print('PARTS: %d; %s' % (len(names), ', '.join(n for n in names if not n.startswith('xl/worksheets/sheet') or True)[:900]))
assert not any('vbaProject' in n or n.endswith('.bin') and 'printerSettings' not in n for n in names), 'a macro or binary part: left alone'
ss = []
if 'xl/sharedStrings.xml' in names:
    t = z.read('xl/sharedStrings.xml').decode('utf-8', 'replace')
    for si in re.findall(r'<si>(.*?)</si>', t, re.S): ss.append(html.unescape(''.join(re.findall(r'<t[^>]*>(.*?)</t>', si, re.S))))
wb = z.read('xl/workbook.xml').decode('utf-8', 'replace'); sheets = re.findall(r'<sheet [^>]*name="([^"]*)"[^>]*sheetId="(\d+)"', wb); print('SHEETS:', sheets)
only = sys.argv[2] if len(sys.argv) > 2 else None
for n in sorted(x for x in names if re.match(r'xl/worksheets/sheet\d+\.xml$', x)):
    t = z.read(n).decode('utf-8', 'replace'); cells = re.findall(r'<c r="([A-Z]+\d+)"([^>]*?)(?:/>|>(.*?)</c>)', t, re.S)
    nf = sum(1 for a, attr, body in cells if body and '<f' in body); print('== %s: %d cells, %d with a formula' % (n, len(cells), nf))
    if only and only not in n: continue
    for a, attr, body in cells:
        if not body: continue
        f = re.search(r'<f[^>]*>(.*?)</f>', body, re.S); v = re.search(r'<v>(.*?)</v>', body, re.S); val = v.group(1) if v else ''
        if 't="s"' in attr and val.isdigit(): val = ss[int(val)]
        if f or 't="s"' in attr: print('%-7s %s%s' % (a, ('=' + html.unescape(f.group(1)) + '   -> ') if f and f.group(1) else '', val[:120]))
