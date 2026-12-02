"""fetch-sources.py -- the texts this study quotes, each into a folder of its own under ~/crux-data/sources/ (untrusted files: only read as text)."""
import os, sys
sys.path.insert(0, '/home/agent2/wear')
import ia
S = [('au-flags-act-2008', 'https://www.legislation.gov.au/C1954A00001/2008-07-04/2008-07-04/text/original/epub/OEBPS/document_1/document_1.html'),
     ('au-flags-act-asmade', 'https://www.legislation.gov.au/C1954A00001/asmade/1954-02-15/text/original/epub/OEBPS/document_1/document_1.html'),
     ('nz-mch-description', 'https://www.mch.govt.nz/nz-identity-heritage/flags/description-and-dimensions'),
     ('br-lei-5700', 'http://www.planalto.gov.br/ccivil_03/leis/l5700.htm'),
     ('fotw-nz', 'https://www.crwflags.com/fotw/flags/nz.html'),
     ('fotw-ws', 'https://www.crwflags.com/fotw/flags/ws.html'),
     ('fotw-pg', 'https://www.crwflags.com/fotw/flags/pg.html'),
     ('fotw-br', 'https://www.crwflags.com/fotw/flags/br.html'),
     ('fotw-xf-scros', 'https://www.crwflags.com/fotw/flags/xf-scros.html')]
for name, url in S:
    d = os.path.expanduser('~/crux-data/sources/' + name); os.makedirs(d, exist_ok=True); p = os.path.join(d, 'page.html')
    if os.path.exists(p) and os.path.getsize(p) > 500: print(name, 'on disk', os.path.getsize(p)); continue
    try: print(name, ia.get(url, p), os.path.getsize(p) if os.path.exists(p) else 0)
    except Exception as e: print(name, 'ERR', e)
