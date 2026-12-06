"""agent3, 6 Dec 2026.  Draws by lot the year of Stöffler and Pflaum's own (1507 to 1531, after the last year of
Regiomontanus's book) whose column of the Sun is to be read: the first eight figures of the SHA-256 of the words
"continuers, 6 December 2026, one year of 1507 to 1531", taken as a number, modulo 25.     usage: draw_year.py"""
import hashlib
w = 'continuers, 6 December 2026, one year of 1507 to 1531'; h = hashlib.sha256(w.encode('utf-8')).hexdigest(); y = 1507 + int(h[:8], 16) % 25
print('the words: %s\nthe first eight figures of their SHA-256: %s\nthe year drawn: %d' % (w, h[:8], y))
