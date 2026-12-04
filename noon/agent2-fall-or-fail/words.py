"""words.py OUT.json -- the words I corrected by eye after the score, where the recognised text of a scan is wrong.  The sealed score used the
recognised words as they are; the tables of the write-up and the page use these.  Each entry: the printing (by its first scan), the word on
the page, and how I know.  Found by the checker: an article of June 1918 is in the Archive in six scans, four recognised with "fail" and two
with "fall"; the page has "fail"."""
import sys, json
CHECKED = {
 'indianamagazineo1918indi': ('fail', 'the strip of this scan\'s page 159, looked at by me: "that we may fail in the struggle ought not deter us"; recognised as "fall"'),
 'jstor-27785867': ('fail', 'the picture of this scan\'s leaf 12 (page 159 of the same article), looked at by me: "that we may fail in the struggle"; recognised as "fall"'),
}
json.dump({k: dict(word=v[0], how=v[1]) for k, v in CHECKED.items()}, open(sys.argv[1], 'w', encoding='utf-8'), indent=1); print('WORDS: %d printings with the word corrected by eye' % len(CHECKED))
