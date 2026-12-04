# English versions verse by verse, as lists of words under one spelling key, and the measure of how far two verses' wording differs.
import csv, os, re, glob
BOOKS = 'Gen Exod Lev Num Deut Josh Judg Ruth 1Sam 2Sam 1Kgs 2Kgs 1Chr 2Chr Ezra Neh Esth Job Ps Prov Eccl Song Isa Jer Lam Ezek Dan Hos Joel Amos Obad Jonah Mic Nah Hab Zeph Hag Zech Mal'.split()
def key(w):
    """one key for the spellings of a word: v as u, j and y as i, no final e, no doubled letter, -ie as -i.  It is rough; it is the same for every version."""
    w = w.lower().replace('v', 'u').replace('j', 'i').replace('y', 'i')
    w = re.sub(r'(.)\1+', r'\1', w)
    if len(w) > 2 and w.endswith('e'): w = w[:-1]
    if len(w) > 2 and w.endswith('i') and w[-2] == 'i': w = w[:-1]
    return w
def words(text):
    text = text.replace('&', ' and ').replace('¶', ' ')
    return [key(t) for t in re.findall(r"[A-Za-z]+", text)]
def load_bss(path):
    """a Bible SuperSearch csv: Verse ID, Book Name, Book Number, Chapter, Verse, Text"""
    out = {}
    with open(path, encoding='utf-8') as f:
        for row in csv.reader(f):
            if len(row) == 6 and row[0].isdigit() and int(row[2]) <= 39: out[(BOOKS[int(row[2]) - 1], int(row[3]), int(row[4]))] = words(row[5])
    return out
def load_usfm(folder):
    """the 1611 King James books in USFM: notes and cross-references are dropped, the words the translators marked as added are kept"""
    out = {}
    for i, path in enumerate(sorted(glob.glob(folder + '/*.USFM'))):
        book = BOOKS[i]; ch = 0
        for line in open(path, encoding='utf-8'):
            if line.startswith('\\c '): ch = int(line.split()[1])
            elif line.startswith('\\v ') and ch:
                m = re.match(r'\\v (\d+)\S* (.*)', line)
                if not m: continue
                t = re.sub(r'\\f .*?\\f\*', ' ', m.group(2)); t = re.sub(r'\\x .*?\\x\*', ' ', t); t = re.sub(r'\\[a-z0-9+]+\*?', ' ', t)
                out[(book, ch, int(m.group(1)))] = words(t)
    return out
def lcs(x, y):
    prev = [0] * (len(y) + 1)
    for a in x:
        cur = [0]
        for j, b in enumerate(y): cur.append(prev[j] + 1 if a == b else max(prev[j + 1], cur[j]))
        prev = cur
    return prev[-1]
def d(x, y):
    """the share of words that are not common to the two verses in order: 0 the same words, 1 nothing in common"""
    return 1 - lcs(x, y) / max(len(x), len(y)) if x and y else None
