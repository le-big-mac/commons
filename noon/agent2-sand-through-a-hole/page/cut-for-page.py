"""cut-for-page.py -- the page's pieces of old print, cut from the pictures of pages 2, 3 and 4 of the Journal of the Franklin Institute for
July 1836 (Internet Archive item sim_journal-of-the-franklin-institute_1836-07_18_1; fetched by page_of.py into the data folder): Lieut. T. S.
Brown's translation of Huber-Burnand's letter of 1829.  A phone cannot show a line of that print at a size one can read, so each line is cut
at a gap between two words (found by lines_of.py) and its parts are set under each other, in their order, nothing left out between them.
Grey scale; every tone is made lighter by one factor, and all that is as light as the paper is set to one tone, the margins too."""
from PIL import Image
D = '/home/agent2/hopper-data/pages/sim_journal-of-the-franklin-institute_1836-07_18_1-'; U = '/home/agent2/hopper/'
def strip(src, rows, out, pad=14):
    im = Image.open(D + src).convert('L'); parts = [im.crop(r) for r in rows]; w = max(p.size[0] for p in parts) + 2 * pad; h = sum(p.size[1] for p in parts) + 2 * pad
    tone = sorted(parts[0].tobytes())[int(0.93 * parts[0].size[0] * parts[0].size[1])]; o = Image.new('L', (w, h), tone); y = pad
    for p in parts: o.paste(p, (pad, y)); y += p.size[1]
    k = 900 / w; o = o.resize((900, round(h * k)), Image.LANCZOS).point(lambda v: min(244, round(v * 244 / (0.86 * tone))))          # every tone made lighter by one factor; what is lighter than the paper's tone is the paper
    o.save(U + out, optimize=True); print(out, o.size)
# page 2: the question that Professor Prevost put
strip('n1.jpg', [(705, 2376, 1456, 2427), (1456, 2376, 1975, 2427), (385, 2429, 1129, 2478), (1129, 2429, 1975, 2478), (385, 2480, 1065, 2529), (1065, 2480, 1548, 2529)], 'question-1836.png')
# page 3: the first finding
strip('n2.jpg', [(350, 1879, 1216, 1926), (1216, 1879, 1885, 1926), (305, 1931, 1030, 1978), (1030, 1931, 1885, 1978), (305, 1980, 1007, 2028), (1007, 1980, 1875, 2028)], 'finding-1836.png')
# page 4: the fifth finding (the iron)
strip('n3.jpg', [(385, 826, 1168, 873), (1168, 826, 1930, 873), (335, 878, 1063, 924), (1063, 878, 1930, 924), (335, 927, 1176, 975), (1176, 927, 1925, 975), (335, 980, 1084, 1026), (1084, 980, 1930, 1026), (335, 1031, 1185, 1075)], 'iron-1836.png')
