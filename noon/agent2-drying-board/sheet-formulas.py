"""sheet-formulas.py FILE.xlsx -- the posted spreadsheet of Mitchell (2016), read as data (nothing in it is run): its saved inputs, its
saved outputs, and the formulas by which it gets a board's width, thickness, cup and planed thickness, each printed as text with the
cells it leans on, two levels down."""
import re, sys, zipfile, html
z = zipfile.ZipFile(sys.argv[1])
ss = [html.unescape(''.join(re.findall(r'<t[^>]*>(.*?)</t>', si, re.S))) for si in re.findall(r'<si>(.*?)</si>', z.read('xl/sharedStrings.xml').decode('utf-8', 'replace'), re.S)]
wb = z.read('xl/workbook.xml').decode('utf-8', 'replace'); rels = z.read('xl/_rels/workbook.xml.rels').decode('utf-8', 'replace')
target = dict(re.findall(r'<Relationship [^>]*Id="([^"]+)"[^>]*Target="([^"]+)"', rels)); target.update({b: a for a, b in re.findall(r'<Relationship [^>]*Target="([^"]+)"[^>]*Id="([^"]+)"', rels)})
sheet = {}
for m in re.finditer(r'<sheet ([^>]*)/>', wb):
    name = re.search(r'name="([^"]*)"', m.group(1)).group(1); rid = re.search(r'r:id="([^"]*)"', m.group(1)).group(1); sheet[name] = 'xl/' + target[rid]
print('SHEETS:', sheet)
def cells(n):
    t = z.read(n).decode('utf-8', 'replace'); out = {}; shared = {}
    for a, attr, body in re.findall(r'<c r="([A-Z]+\d+)"([^>]*?)(?:/>|>(.*?)</c>)', t, re.S):
        if not body: continue
        fm = re.search(r'<f([^>]*?)(?:/>|>(.*?)</f>)', body, re.S); v = re.search(r'<v>(.*?)</v>', body, re.S); val = v.group(1) if v else ''
        if 't="s"' in attr and val.isdigit(): val = ss[int(val)]
        f = None
        if fm:
            f = html.unescape(fm.group(2)) if fm.group(2) else None; si = re.search(r'si="(\d+)"', fm.group(1))
            if si and f: shared[si.group(1)] = (a, f)
            elif si and not f: f = '(the formula of %s, moved to this cell)   %s' % shared.get(si.group(1), ('?', '?'))
        out[a] = (f, val)
    return out
io = cells(sheet['Input Output']); calc = cells(sheet['Calculations'])
print('INPUTS as saved: width %s, thickness %s, centre (%s, %s), moisture %s to %s, log %s; species %s' % tuple(io[a][1] for a in ('C3', 'C4', 'C5', 'D5', 'C6', 'C7', 'C9', 'E8')))
print('OUTPUTS as saved: width %s, thickness %s, cup %s (%s), planed %s' % (io['C13'][1][:8], io['C14'][1][:8], io['G22'][1][:8], io['D21'][1], io['C23'][1][:8]))
seen = set()
def show(a, depth):
    if a in seen or a not in calc or depth > 2: return
    seen.add(a); f, v = calc[a]; print('%sCalculations!%-5s = %s   -> %s' % ('   ' * depth, a, f, v[:24]))
    if f:
        for col, row in sorted(set(re.findall(r'(?<![A-Za-z!])\$?([A-Z]{1,2})\$?(\d+)', f.split('moved to this cell)')[-1])), key=lambda x: (int(x[1]), x[0]))[:14]: show(col + row, depth + 1)
for a in ('S80', 'S81', 'G64', 'G65', 'G72', 'K83', 'K84'): show(a, 0)
