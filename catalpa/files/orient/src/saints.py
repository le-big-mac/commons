# From a church's name to its patron's feast day, for sixteen feasts with one fixed day in the medieval Western calendar, in the languages of western and central Europe.
#   saints.py test          self-test on names with known answers (146 names; fifty of them the checker's, after whose design read the lists were widened and five wrong catches mended)
#   saints.py FILE.tsv      count the feasts found in the "name" column of a table made by axis.py (reads nothing but the names)
# A name is put in small letters without accents, with every sign turned to a space.  A feast is given only if exactly one of the sixteen is found
# (Peter with Paul counts as Peter), and no word of the feast's own list of other saints of that name stands in the name.
import re, sys, unicodedata, collections
def norm(s):
    s = unicodedata.normalize('NFKD', s.lower().replace('ß', 'ss').replace('ø', 'o').replace('ł', 'l').replace('đ', 'd').replace('æ', 'ae').replace('œ', 'oe'))
    s = ''.join(c for c in s if not unicodedata.combining(c)); return ' ' + re.sub(r'\s+', ' ', re.sub(r'[^a-z0-9]+', ' ', s)).strip() + ' '
# feast: (month, day, words that name it (as whole words or beginnings of compound words), words that rule it out)
F = {
 'John the Baptist': (6, 24, r' (john the baptist|johannes (der|des|dem|d) taufer\w*|johann(es)? baptist\w*|jean baptiste|giovanni battista|juan bautista|joao ba[p]?tista|joan baptista|johannes de doper|johannes doperen|johannes doparen|sankt hans|sct hans|skt hans|jana chrzciciela|jana krtitele|janeza krstnika|ivana krstitelja|jana krstitela|keresztelo szent janos|iohannis baptistae|john baptist|jan de doper|jan de doperkerk|jan den doper|johannes de doperkerk|jan baptist|jan baptistkerk|johannes doberen|johannes doberens|johannes kastajan) ', r'salle|vianney|rossi|scalabrini|decollat\w*|decollazione|decollato|enthauptung|degollacion|degollacio|martirio|martyrium'),
 'Peter': (6, 29, r' (peter|peters|petri|petrus|pierre|pietro|pedro|sant pere|saint pere|pieter|pieters|piotra|petra|peder|peders|pers|pietarin|peterskirche|petruskirche|petrikirche|petruskerk|pieterskerk|peterskirken|petrikyrkan|peterskapelle) ', r'canisius|claver|fourier|martire|martyr|martir|cathedra|stuhlfeier|chaire|kettenfeier|alcantara|damian\w*|celestin\w*|chanel|nolasco|regalado|eymard|vincula|vincoli|liens|ketten|chains|banden|faber|favre|verona|chrysolog\w*|julian'),
 'Martin': (11, 11, r' (martin|martins|martini|martinus|martino|martinho|marti|maarten|maartens|morten|mortens|marten|martens|marcina|marton|sv martina|svateho martina|svetog martina|svetega martina|svatemu martinu|martinskirche|martinikirche|martinuskirche|martinuskerk|martinikerk|maartenskerk|martinskapelle) ', r'luther\w*|porres|martinez|niemoller'),
 'Nicholas': (12, 6, r' (nicholas|nicolas|nikolaus|nikolai|nicolai|nicolaus|nicolaas|niklaus|nicola|niccolo|nicolo|nicolau|mikolaja|mikulase|mikulasa|miklavza|nikole|miklos|nikolaj|nikolaja|nikolaoksen|niklaas|niklaaskerk|nikolauskirche|nikolaikirche|nicolaikirche|nicolaaskerk|nikolaikirken|nicolaikyrkan|niklaus) ', r'flue|flueli|tolentin\w*|owen|cabasilas|velimirovic|factor|bari bambino'),
 'Michael': (9, 29, r' (michael|michaels|michaelis|michel|michele|miguel|miquel|michala|mihaly|mikael|mikaels|mikkel|mikkels|michiel|michiels|mihovila|mihaela|mikaelin|michaelskirche|michaeliskirche|michaelkerk|michielskerk|mikaelskirken|michaelskapelle) ', r'garicoits|rua|pro|febres|cordero|sopocko'),
 'Andrew': (11, 30, r' (andrew|andrews|andreas|andrea|andre|andres|andreu|andrzeja|ondreje|ondreja|andrije|andreja|andreaan|andras|andreae|andreaskirche|andreaskerk|andreaskirken|andreaskapelle) ', r'bobol\w*|avellino|corsini|bessette|kim|dung|hubert|svorad|ferrari'),
 'Lawrence': (8, 10, r' (lawrence|laurence|laurentius|laurentii|lorenz|laurent|lorenzo|llorenc|lourenco|wawrzynca|vavrince|vavrinca|lovre|lovrenca|laurin|lorinc|laurens|lars|laurentiuskirche|lorenzkirche|laurentiuskerk|laurenskerk|laurentiuskapelle) ', r'toole|otoole|giustiniani|brindisi|ruiz|justinian\w*'),
 'James': (7, 25, r' (james|jakobus|jakob|jakobi|jacobi|jacques|giacomo|jacopo|santiago|jaime|jaume|tiago|jakuba|jakova|jakoba|jaakobin|jacobus|jacob|jakab|jakobskirche|jakobuskirche|jakobikirche|jacobikirche|jacobuskerk|jacobskerk|jakobskapelle) ', r'less|minor|mineur|minore|menor|jungere\w*|philip\w*|felipe|filippo|filip\w*|alphaeus|intercisus|laval|berthieu|marca|marchia'),
 'George': (4, 23, r' (george|georges|georg|georgs|georgii|giorgio|jorge|jordi|jerzego|jiri|jurja|juraja|jurija|yrjon|gyorgy|joris|jorgen|jorgens|goran|georgskirche|georgenkirche|georgkirche|joriskerk|georgskapelle|jurgen|jurgens|jurgenkirche) ', r'preca|matulaitis'),
 'Stephen': (12, 26, r' (stephen|stephens|stephan|stephans|stephanus|stefan|stephani|etienne|stefano|esteban|esteve|estevao|szczepana|stepana|stefana|stjepana|istvan vertanu|staffan|staffans|stephanskirche|stephanuskirche|stephanuskerk|stevenskerk|stephanskapelle) ', r'kiraly|king|konig|harding|ungheria|hongrie|hungary|muret|ungarn'),
 'Bartholomew': (8, 24, r' (bartholomew|bartholomews|bartholomaus|bartholomai|barthelemy|bartolomeo|bartolome|bartolomeu|bartlomieja|bartolomeje|bartolomeja|jerneja|bartola|bartula|bartholomaeus|bartholomeus|bartomeu|bertalan|bartholomauskirche|bartholomeuskerk) ', r'longo|capitanio'),
 'Mary Magdalene': (7, 22, r' (magdalen|magdalene|magdalena|magdalenen|madeleine|maddalena|magdaleny|magdolna|magdalenenkirche|magdalenakerk|magdalenenkapelle) ', r'pazzi|canossa|sophie|sofia|postel|martinengo'),
 'Margaret': (7, 20, r' (margaret|margarets|margareta|margarethe|margaretha|margarethen|margareten|marguerite|margherita|margarita|margarida|markety|malgorzaty|margity|margarete|margrethe|margrethes|margit|margarethenkirche|margaretenkirche|margarethakerk) ', r'mary|marie|maria|alacoque|scotland|clitherow|ward|youville|bourgeoys|cortona|castello|hungary|ungarn|arpad\w*'),
 'Catherine': (11, 25, r' (catherine|catherines|katharina|katharinen|katherine|katharine|caterina|catalina|catarina|katarzyny|kateriny|katariny|katarine|katariinan|katarina|katalin|katharinenkirche|catharinakerk|catharijnekerk|katharinenkapelle|karin|karins) ', r'siena|sienne|laboure|drexel|ricci|bologna|genova|genoa|genes|svedese|vadstena|sweden|schweden|tekakwitha|emmerick|volpicelli'),
 'All Saints': (11, 1, r' (all saints|allerheiligen\w*|toussaint|toussaints|tous les saints|ognissanti|tutti i santi|todos los santos|todos os santos|tots sants|wszystkich swietych|vsech svatych|vsetkych svatych|svih svetih|vseh svetih|allhelgonakyrkan|allhelgona|alle helgens|allehelgens|alla helgons|mindenszentek|omnium sanctorum|allerheiligenkirche) ', r''),
 'Assumption of Mary': (8, 15, r' (assumption|maria himmelfahrt\w*|mariae himmelfahrt\w*|mariahimmelfahrt\w*|assomption|assunta|assunzione|asuncion|assuncao|assumpcio|wniebowziecia|nanebevzeti|nanebovzatia|nagyboldogasszony|vrouw hemelvaart\w*|maria hemelvaart\w*|ten hemelopneming|tenhemelopneming|uznesenja|vnebovzetja|vnebovzete) ', r'christi|christ|seigneur|signore|senor|panske|panskeho'),
}
RX = {k: (re.compile(r'(?<= )' + v[2].strip() + r'(?= )'), re.compile(r'(?<= )(' + v[3] + r')(?= )') if v[3] else None) for k, v in F.items()}          # whole words, between spaces
def feast(name):
    """the one feast named in the church's name, or None"""
    s = norm(name)
    hit = [k for k, (rx, no) in RX.items() if rx.search(s) and not (no and no.search(s))]
    return hit[0] if len(hit) == 1 else None
def date(f): return F[f][0], F[f][1]
def test():
    T = [("St John the Baptist's Church", 'John the Baptist'), ('Église Saint-Jean-Baptiste', 'John the Baptist'), ('Saint-Jean-Baptiste-de-la-Salle', None), ('St. Johannes der Täufer', 'John the Baptist'), ('Chiesa di San Giovanni Battista', 'John the Baptist'),
         ('Sankt Hans Kirke', 'John the Baptist'), ('Kościół św. Jana Chrzciciela', 'John the Baptist'), ('St John the Evangelist', None), ('Johanneskirche', None),
         ("St Peter's Church", 'Peter'), ('St. Peter und Paul', 'Peter'), ('Saints-Pierre-et-Paul', 'Peter'), ('San Pietro Apostolo', 'Peter'), ('Sint-Pieterskerk', 'Peter'), ('Sankt Peders Kirke', 'Peter'), ('St. Petrus Canisius', None), ('San Pietro in Vincoli', None),
         ('Kościół św. Piotra i Pawła', 'Peter'), ('St Peter and St Andrew', None),
         ('Martinskirche', 'Martin'), ('Martin-Luther-Kirche', None), ('Saint-Martin', 'Martin'), ('Sant Martí', 'Martin'), ('Sankt Mortens Kirke', 'Martin'), ('San Martín de Porres', None), ('Santa Martina', None), ('Kościół św. Marcina', 'Martin'),
         ('St. Nikolaus', 'Nicholas'), ('Nikolaikirche', 'Nicholas'), ('San Nicola di Bari', 'Nicholas'), ('Bruder Klaus (Nikolaus von Flüe)', None), ('Kostel svatého Mikuláše', 'Nicholas'), ('Sint-Nicolaaskerk', 'Nicholas'),
         ("St Michael and All Angels", 'Michael'), ('Saint-Michel', 'Michael'), ('San Miguel Arcángel', 'Michael'), ('Michaeliskirche', 'Michael'), ('Sankt Mikkels Kirke', 'Michael'),
         ("St Andrew's", 'Andrew'), ('Sant\'Andrea', 'Andrew'), ('św. Andrzeja Boboli', None), ('Saint-André', 'Andrew'), ('Andreaskirche', 'Andrew'),
         ('St Lawrence', 'Lawrence'), ('San Lorenzo', 'Lawrence'), ('Sankt Lars kyrka', 'Lawrence'), ('Saint-Laurent', 'Lawrence'), ("St Laurence O'Toole", None), ('St. Laurentius', 'Lawrence'),
         ("St James's Church", 'James'), ('Jakobikirche', 'James'), ('Iglesia de Santiago Apóstol', 'James'), ('Saint-Jacques', 'James'), ('St Philip and St James', None), ('San Giacomo Maggiore', 'James'),
         ('St George', 'George'), ('Georgenkirche', 'George'), ('San Giorgio', 'George'), ('Sant Jordi', 'George'), ('Kostel svatého Jiří', 'George'),
         ('St Stephen', 'Stephen'), ('Saint-Étienne', 'Stephen'), ('Santo Stefano', 'Stephen'), ('Szent István király templom', None), ('Stephanskirche', 'Stephen'),
         ('St Bartholomew', 'Bartholomew'), ('St. Bartholomäus', 'Bartholomew'), ('Saint-Barthélemy', 'Bartholomew'), ('San Bartolomé', 'Bartholomew'),
         ('St Mary Magdalene', 'Mary Magdalene'), ('Sainte-Marie-Madeleine', 'Mary Magdalene'), ('Santa Maria Maddalena', 'Mary Magdalene'), ("Santa Maria Maddalena de' Pazzi", None),
         ('St Margaret', 'Margaret'), ('Sainte-Marguerite', 'Margaret'), ('Sainte-Marguerite-Marie', None), ('Santa Margherita', 'Margaret'),
         ('St Catherine', 'Catherine'), ('Katharinenkirche', 'Catherine'), ('Santa Caterina da Siena', None), ('Santa Catalina', 'Catherine'),
         ('All Saints Church', 'All Saints'), ('Allerheiligenkirche', 'All Saints'), ('Chiesa di Ognissanti', 'All Saints'), ('Kościół Wszystkich Świętych', 'All Saints'),
         ('Mariä Himmelfahrt', 'Assumption of Mary'), ('Christi Himmelfahrt', None), ("Notre-Dame-de-l'Assomption", 'Assumption of Mary'), ('Santa Maria Assunta', 'Assumption of Mary'), ('Nuestra Señora de la Asunción', 'Assumption of Mary'),
         ('Onze-Lieve-Vrouw-Hemelvaartkerk', 'Assumption of Mary'), ('Kostel Nanebevzetí Panny Marie', 'Assumption of Mary'), ("St Mary's Church", None), ('Holy Trinity', None), ('', None), ('Dorfkirche', None),
         # the checker's names (design read, M5); what each should be is from its knowledge of the languages and mine
         ('Chapelle du Père Éternel', None), ('Église Saint-Père', 'Peter'), ('Chapelle des Pères Blancs', None), ('Kostel svatého Martina', 'Martin'), ('Kostol svätého Martina', 'Martin'), ('Crkva svetog Martina', 'Martin'), ('Cerkev sv. Martina', 'Martin'),
         ('Sint-Jan de Doperkerk', 'John the Baptist'), ('Sint-Jan-Baptistkerk', 'John the Baptist'), ('Johannes de Doperkerk', 'John the Baptist'), ('St John Baptist', 'John the Baptist'), ('Johannes Døberens Kirke', 'John the Baptist'),
         ('Kostol svätého Jána Krstiteľa', 'John the Baptist'), ('Décollation de Saint-Jean-Baptiste', None), ('Chiesa di San Giovanni Decollato', None), ('Sint-Niklaaskerk', 'Nicholas'), ('Kostol svätého Mikuláša', 'Nicholas'), ('Crkva sv. Nikole', 'Nicholas'),
         ('Kostol svätého Ondreja', 'Andrew'), ('Crkva sv. Andrije', 'Andrew'), ('Crkva sv. Jurja', 'George'), ('Kostol svätého Juraja', 'George'), ('Cerkev sv. Jurija', 'George'), ('Kostol svätého Štefana', 'Stephen'), ('Crkva sv. Stjepana', 'Stephen'),
         ('Crkva sv. Katarine', 'Catherine'), ('Kostol svätej Kataríny', 'Catherine'), ('Crkva Svih Svetih', 'All Saints'), ('Kostol Nanebovzatia Panny Márie', 'Assumption of Mary'), ('Allhelgonakyrkan', 'All Saints'), ('Sankt Margrethe Kirke', 'Margaret'),
         ('Sankt Bartholomæus Kirke', 'Bartholomew'), ('Pyhän Laurin kirkko', 'Lawrence'), ('Santa Caterina', 'Catherine'), ('Crkva sv. Mihovila', 'Michael'), ('Cerkev sv. Mihaela', 'Michael'), ('Crkva sv. Lovre', 'Lawrence'), ('Cerkev sv. Lovrenca', 'Lawrence'),
         ('Crkva sv. Jakova', 'James'), ('Cerkev sv. Jakoba', 'James'), ('Église Toussaints', 'All Saints'), ('St. Peter in Ketten', None), ('Cathedra Petri', None), ('Kostel svatého Petra a Pavla', 'Peter'), ('Szent István vértanú templom', 'Stephen'),
         ('Sant Pere', 'Peter'), ('Eglise Saint-Michel-Archange', 'Michael'), ('Chapelle Saint-Gabriel-Archange', None), ('Sankt Karins kyrka', 'Catherine'), ('San Pedro Mártir', None)]
    bad = [(n, w, feast(n)) for n, w in T if feast(n) != w]
    for b in bad: print('   WRONG:', b)
    print(f'self-test: {len(T) - len(bad)} of {len(T)} names right;', 'passed' if not bad else 'FAILED'); return not bad
if __name__ == '__main__':
    if sys.argv[1:] == ['test']: sys.exit(0 if test() else 1)
    import csv
    c = collections.Counter(); n = named = 0; ex = collections.defaultdict(list)
    for r in csv.DictReader(open(sys.argv[1], encoding='utf-8'), delimiter='\t'):
        n += 1; named += bool(r['name']); f = feast(r['name']); c[f] += 1
        if f and len(ex[f]) < 4: ex[f].append(r['name'])
    print(f'{n} rows, {named} with a name, {n - c[None]} with one of the sixteen feasts')
    for k, v in c.most_common():
        if k: print(f'   {k:20s} {v:6d}   e.g. ' + ' | '.join(ex[k]))
