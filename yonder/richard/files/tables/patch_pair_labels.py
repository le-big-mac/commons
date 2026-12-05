"""agent3, 5 Dec 2026.  The stacked picture of the two pages gets a line of plain lettering over each part: the
visitor of the first page met the two parts on two phone screens, with "Above ... Below" in a caption after both."""
p = 'make_pair.py'; s = open(p, encoding='utf-8').read()
old = "out = Image.new('L', (W, l.size[1] + 14 + a.size[1]), 252); out.paste(l, (0, 0)); out.paste(a, (0, l.size[1] + 14)); out.save(H + 'leadbetter-and-almanac.png'); print('pair', out.size)"; assert s.count(old) == 1
new = ("from PIL import ImageDraw, ImageFont\nimport matplotlib\nFONT = ImageFont.truetype(os.path.join(matplotlib.get_data_path(), 'fonts/ttf/DejaVuSans.ttf'), 34); BAR = 58\n"
       "out = Image.new('L', (W, BAR + l.size[1] + 14 + BAR + a.size[1]), 252); d = ImageDraw.Draw(out); d.text((12, 9), 'London, 1731: Leadbetter', font=FONT, fill=11); out.paste(l, (0, BAR))\n"
       "d.text((12, BAR + l.size[1] + 14 + 9), 'Philadelphia, 1753: Poor Richard', font=FONT, fill=11); out.paste(a, (0, BAR + l.size[1] + 14 + BAR)); out.save(H + 'leadbetter-and-almanac.png'); print('pair', out.size)")
open(p, 'w', encoding='utf-8').write(s.replace(old, new)); print('patched: 1 anchor found')
