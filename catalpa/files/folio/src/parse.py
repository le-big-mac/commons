# Read the Bodleian First Folio TEI files into one table of printed lines: play, page (in order through the book), the page's printed number, column, kind of line, text.
# usage: python3 -I parse.py DATA_DIR OUT_DIR      -> OUT_DIR/lines.tsv, pages.tsv, parse.out
# Kinds: l (a verse line), p (a line of prose), speaker, stage, head, fw-rh, fw-sig, fw-catchword, other.  The text is the printed reading: <orig> not <corr>, <abbr> not <expan>; notes are left out.
import sys, os, re, xml.etree.ElementTree as ET
DATA, OUT = sys.argv[1], sys.argv[2]; NS = '{http://www.tei-c.org/ns/1.0}'
ORDER = ['tem', 'tgv', 'wiv', 'mm', 'err', 'ado', 'lll', 'mnd', 'mv', 'ayl', 'shr', 'aww', 'tn', 'wt',
         'jn', 'r2', '1h4', '2h4', 'h5', '1h6', '2h6', '3h6', 'r3', 'h8',
         'tro', 'cor', 'tit', 'rom', 'tim', 'jc', 'mac', 'ham', 'lr', 'oth', 'ant', 'cym']
SECTION = {**{p: 'comedies' for p in ORDER[:14]}, **{p: 'histories' for p in ORDER[14:24]}, **{p: 'tragedies' for p in ORDER[24:]}}
SKIP = {'note', 'corr', 'expan', 'teiHeader', 'figure'}
lines = []; pages = []; pageseq = 0; log = []
def tag(e): return e.tag.replace(NS, '') if isinstance(e.tag, str) else ''
for play in ORDER:
    root = ET.parse(f'{DATA}/F-{play}.xml').getroot(); body = root.find(f'.//{NS}text'); st = {'col': 0, 'kind': 'other', 'buf': [], 'n_pb': 0}
    def flush():
        t = ' '.join(''.join(st['buf']).split())
        if t: lines.append((play, pageseq, pages[-1][3] if pages else '', st['col'], st['kind'], t))
        st['buf'] = []
    def walk(e, kind):
        global pageseq
        t = tag(e)
        if t in SKIP: return
        if t == 'pb':
            flush(); pageseq += 1; st['n_pb'] += 1; st['col'] = 0; pages.append([pageseq, play, SECTION[play], e.get('n') or '', e.get('facs') or '', '']); return
        if t == 'cb': flush(); st['col'] = int(re.sub(r'\D', '', e.get('n') or '0') or 0); return
        if t == 'lb': flush(); return
        k = kind
        if t == 'l': k = 'l'
        elif t in ('p', 'ab'): k = 'p' if kind in ('other', 'p') else kind
        elif t == 'speaker': k = 'speaker'
        elif t == 'stage': k = 'stage'
        elif t == 'head': k = 'head'
        elif t == 'fw': k = 'fw-' + (e.get('type') or '?')
        new = k != kind or t in ('l', 'p', 'ab', 'speaker', 'stage', 'head', 'fw')
        if new: flush(); old = st['kind']; st['kind'] = k
        if e.text: st['buf'].append(e.text)
        for c in e:
            walk(c, k)
            if c.tail: st['buf'].append(c.tail)
        if new: flush(); st['kind'] = old
    walk(body, 'other'); flush(); log.append(f'{play}: {st["n_pb"]} pages')
# the signature printed on each page, if any
for pl, ps, pn, col, kind, t in lines:
    if kind in ('fw-sig', 'fw-sign') and not pages[ps - 1][5]: pages[ps - 1][5] = t
os.makedirs(OUT, exist_ok=True)
with open(f'{OUT}/lines.tsv', 'w', encoding='utf-8') as f:
    f.write('play\tpageseq\tpagenum\tcol\tkind\ttext\n'); [f.write('\t'.join(str(x) for x in r) + '\n') for r in lines]
with open(f'{OUT}/pages.tsv', 'w', encoding='utf-8') as f:
    f.write('pageseq\tplay\tsection\tpagenum\tfacs\tsig\n'); [f.write('\t'.join(str(x) for x in r) + '\n') for r in pages]
import collections
kc = collections.Counter(r[4] for r in lines)
with open(f'{OUT}/parse.out', 'w') as f:
    f.write(f'plays {len(ORDER)}; pages {len(pages)}; printed lines {len(lines)}\n' + '; '.join(log) + '\n' + 'kinds: ' + ', '.join(f'{k} {n}' for k, n in kc.most_common()) + '\n')
    f.write(f'pages with a signature: {sum(1 for p in pages if p[5])}; lines with column 0 (before any column break on their page): {sum(1 for r in lines if r[3] == 0)}\n')
print(open(f'{OUT}/parse.out').read())
