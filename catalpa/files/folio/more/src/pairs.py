# The pairs of spellings under test, by class.  Made by rule from whole-book totals (candidates.py, both forms 40 times or more) and then weeded by hand, with no regard to place:
# a pair is kept only when the two forms are spellings of one word.  The second form of each pair is the "marked" one (the longer; -ie; y for i; the apostrophe).
KIN = [('here\'s', 'heere\'s'), ('does', "do's")]     # the same words as two of Hinman's three, in tokens of their own: checks of the instrument
KIN2 = [("he's", "hee's"), ("she's", "shee's")]   # he/hee and she/shee in tokens of their own: reported, and left out of the counts of pairs
PAIRS = {
 'e': [('he', 'hee'), ('me', 'mee'), ('be', 'bee'), ('she', 'shee'), ('we', 'wee')],
 'e2': [('meet', 'meete'), ('sweet', 'sweete'), ('indeed', 'indeede'), ('answer', 'answere'), ('madam', 'madame'), ('need', 'neede'), ('read', 'reade'), ('foot', 'foote'), ('find', 'finde'), ('child', 'childe'),
        ('speak', 'speake'), ('old', 'olde'), ('lead', 'leade'), ('mind', 'minde'), ('kind', 'kinde'), ('back', 'backe'), ("wee'l", "wee'le"), ('think', 'thinke'), ('maid', 'maide'),
        ('beat', 'beate'), ('deed', 'deede'), ('suit', 'suite'), ('fly', 'flye'), ('black', 'blacke'), ('down', 'downe')],
 'y': [('very', 'verie'), ('maiesty', 'maiestie'), ('lady', 'ladie'), ('marry', 'marrie'), ('heauy', 'heauie'), ('enemy', 'enemie'), ('euery', 'euerie'), ('beauty', 'beautie'), ('twenty', 'twentie'), ('company', 'companie'),
       ('duty', 'dutie'), ('pitty', 'pittie'), ('city', 'citie'), ('deny', 'denie'), ('mercy', 'mercie'), ('merry', 'merrie'), ('mighty', 'mightie'), ('ready', 'readie'), ('happy', 'happie'), ('honesty', 'honestie')],
 'iy': [('die', 'dye'), ('saies', 'sayes'), ('lies', 'lyes'), ('eies', 'eyes'), ('lie', 'lye'), ('voice', 'voyce'), ('eie', 'eye'), ('daies', 'dayes'), ('traitor', 'traytor'), ('noise', 'noyse')],
 'll': [('wil', 'will'), ('shal', 'shall'), ('wel', 'well')],
 'ee': [('deare', 'deere'), ('griefe', 'greefe'), ('yeares', 'yeeres')],
 'ou': [('honor', 'honour'), ('yong', 'young'), ('blood', 'bloud'), ('humor', 'humour')],
 'nn': [('son', 'sonne'), ('sun', 'sunne'), ('run', 'runne'), ('dog', 'dogge'), ('sin', 'sinne'), ('beg', 'begge'), ('win', 'winne')],
 'ap': [('has', "ha's"), ('ore', "o're"), ('dost', "do'st"), ('nere', "ne're"), ('didst', "did'st"), ('hadst', "had'st")],
 'other': [('beene', 'bin'), ('prethee', 'prythee'), ('mistris', 'mistresse'), ('houre', 'howre'), ('cosin', 'cousin'), ('farewell', 'farwell'), ('master', 'maister'), ('shew', 'show'), ('diuell', 'deuill'), ('sirra', 'sirrah'), ('power', 'powre')],
}
CLASS_NAME = {'e': 'a doubled e in he, me, be, she, we', 'e2': 'a final e on other words (finde, speake, sweete)', 'y': '-ie for -y (verie, ladie)', 'iy': 'y for i (dye, sayes, eyes)', 'll': 'will, shall, well against wil, shal, wel',
              'ee': 'ee against ea or ie (deere, greefe, yeeres)', 'ou': 'ou against o or oo (honour, young, bloud)', 'nn': 'a doubled consonant and e (sonne, sunne)', 'ap': 'an apostrophe (ha\'s, o\'re, do\'st)', 'other': 'others (bin, prythee, mistresse)'}
LEFT_OUT = "the/thee on/one her/here vs/vse mad/made or/ore not/note for/fore m/me writ/write hast/haste th/the win/wine ther/there y/ye quit/quite fat/fate hid/hide wast/waste heare/heere sea/see met/meet dead/deed peace/peece nere/neere steale/steele meate/meete seas/sees or/our foole/foule fore/foure bond/bound fond/found as/asse an/anne princes/princesse wast/was't"
STRUCK = "been/beene bene/beene"     # one word in four spellings with bin; beene/bin has it (a form can stand in one pair only)
