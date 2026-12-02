"""fetch-ocr.py ROOT ITEM... -- for each item, into ROOT/ITEM/: metadata.json, the OCR's page index and its search text (as the Archive serves them)."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ia
root = sys.argv[1]
for item in sys.argv[2:]:
    d = os.path.join(root, item); os.makedirs(d, exist_ok=True)
    m = os.path.join(d, 'metadata.json')
    if not os.path.exists(m) and ia.get('https://archive.org/metadata/' + item, m) != 200: print(item, 'no metadata', flush=True); continue
    names = [f['name'] for f in json.load(open(m)).get('files', [])]
    st = []
    for suf in ('_hocr_pageindex.json.gz', '_hocr_searchtext.txt.gz'):
        nm = [n for n in names if n.endswith(suf)]
        out = os.path.join(d, suf[1:])
        if not nm: st.append('none'); continue
        if os.path.exists(out): st.append('have'); continue
        st.append(str(ia.get('https://archive.org/download/%s/%s' % (item, nm[0]), out)))
    print(item, ' '.join(st), flush=True)
