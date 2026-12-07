"""cut-for-page.py -- the page's five pictures, cut from the pictures of page 8 of Farmer Seed & Nursery Co.'s catalogs of 1919 and 1920
(Internet Archive items CAT31300772 and CAT31303759; fetched by page_of.py into the data folder): the entry for the asparagus Conover's
Colossal.  In the print the entry is one long line and the start of a second; a phone cannot show a line that long at a size one can
read, so the line is cut at a gap between two words and its parts are set under each other, in their order, nothing left out between
them.  Grey scale; the paper's own tone fills the margins, and every tone is made lighter by one factor."""
from PIL import Image
D = '/home/agent2/pansy-data/pages/'; U = '/home/agent2/pansy/'
def strip(src, rows, out, pad=14):
    im = Image.open(D + src).convert('L'); parts = [im.crop(r) for r in rows]; w = max(p.size[0] for p in parts) + 2 * pad; h = sum(p.size[1] for p in parts) + 2 * pad
    tone = sorted(parts[0].tobytes())[int(0.8 * parts[0].size[0] * parts[0].size[1])]; o = Image.new('L', (w, h), tone); y = pad
    for p in parts: o.paste(p, (pad, y)); y += p.size[1]
    k = 900 / w; o = o.resize((900, round(h * k)), Image.LANCZOS).point(lambda v: min(255, round(v * 238 / tone)))          # the paper's tone is made light (every tone by the same factor), so that the print stands out on a phone
    o.save(U + out, optimize=True); print(out, o.size)
# 1919: the page's picture, the entry's first line in two parts and its second line
strip('CAT31300772-n13.jpg', [(210, 4296, 1470, 4350), (1470, 4296, 2232, 4350), (150, 4346, 960, 4396)], 'asparagus-1919.png')
# 1920: the same (the entry's number, 7, at the line's head is left out)
strip('CAT31303759-n9.jpg', [(236, 4202, 1392, 4244), (1392, 4202, 2125, 4244), (240, 4250, 960, 4290)], 'asparagus-1920.png')
# Livingston Seed Company's catalogs of 1924 (page 16) and 1925 (page 24), items livingstonsseeda1924livi and livingstonsseeda1925livi: the
# cucumber Extra-Long, or Evergreen White Spine.  Its heading and its line of prices from "Pkt." on, each cut in two; the lines of description
# between them are left out (they are the same words in both years and are given in the write-up).
strip('livingstonsseeda1924livi-n19.jpg', [(1358, 2193, 1992, 2229), (1992, 2193, 2310, 2229), (1512, 2297, 1880, 2338), (1880, 2297, 2430, 2338)], 'spine-1924.png')
strip('livingstonsseeda1925livi-n27.jpg', [(1308, 2163, 1942, 2199), (1942, 2163, 2260, 2199), (1470, 2267, 1880, 2308), (1880, 2267, 2375, 2308)], 'spine-1925.png')
# Inland Seed Company's catalog of 1919, its first page (item CAT31302537): the same asparagus, at "2 for 15c".  The entry stands in a
# narrow column, so its four lines are cut as they are.
strip('CAT31302537-n4.jpg', [(40, 3318, 1298, 3508)], 'inland-1919.png')
