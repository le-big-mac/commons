import sys
from PIL import Image
src, dst, x0, y0, x1, y1 = sys.argv[1], sys.argv[2], *map(int, sys.argv[3:7])
im = Image.open(src); print(src, im.size)
x1 = min(x1, im.size[0]); y1 = min(y1, im.size[1]); im.crop((x0, y0, x1, y1)).save(dst)
