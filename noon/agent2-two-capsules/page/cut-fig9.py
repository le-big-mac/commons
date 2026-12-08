"""cut-fig9.py PAGE.png OUT.png : Chapman's figure 9 as the page shows it, cut from a picture of the report's page (NACA TN 4276, 1958, the
scan's page 77, as NASA's reports server has it, document 19930085059; a work of the United States government; pdftoppm at 200 dots to the
inch).  The cut takes the frame with its scales and key (from 230 to 1400 across and 200 to 1590 down, in the page picture's pixels) and
makes it 650 wide; nothing else is done to the picture.  make-fig9.py lays this page's points on it by the same numbers."""
import sys
from PIL import Image
BOX = (230, 200, 1400, 1590); im = Image.open(sys.argv[1]).convert('L').crop(BOX); w = 650; h = round(im.height * w / im.width); im.resize((w, h), Image.LANCZOS).save(sys.argv[2]); print('%s: %d by %d, from the box %s' % (sys.argv[2], w, h, BOX))
