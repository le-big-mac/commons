// core.js -- what the page on a ship's bells reckons and says, with no page and no sound in it (so that node can test it).
(function (root) { 'use strict';
  var B = {};
  // The day in half hours: t = 1 is half past midnight, t = 48 is midnight at the day's end.
  B.WATCHES = [['the middle watch', 0, 8], ['the morning watch', 8, 16], ['the forenoon watch', 16, 24], ['the afternoon watch', 24, 32], ['the first dog watch', 32, 36], ['the last dog watch', 36, 40], ['the first watch', 40, 48]];
  B.watch = function (t) { for (var i = 0; i < B.WATCHES.length; i++) if (t > B.WATCHES[i][1] && t <= B.WATCHES[i][2]) return B.WATCHES[i][0]; return null; };
  // How many bells at half hour t.  The count runs 1 to 8 through each four hours.  way 'B' (the British way the story is about): in the
  // last dog watch 1, 2, 3 and then 8.  way 'A' (the American): straight on, 5, 6, 7, 8.
  B.bells = function (t, way) { var n = ((t - 1) % 8) + 1; if (way === 'B' && t > 36 && t < 40) return n - 4; return n; };
  B.clock = function (t) { var h = Math.floor(t / 2) % 24, m = t % 2 ? '30' : '00'; return (h < 10 ? '0' : '') + h + ':' + m; };
  B.spoken = function (t) {            // the time in words, by the twelve-hour clock
    var h = Math.floor(t / 2) % 24, half = t % 2 === 1, NAMES = ['twelve', 'one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight', 'nine', 'ten', 'eleven'], part = h < 12 ? 'in the morning' : h < 18 ? 'in the afternoon' : 'in the evening';
    if (t === 48 || t === 0) return 'midnight'; if (t === 24) return 'noon';
    if (h < 4) part = 'at night';
    return (half ? 'half past ' + NAMES[h % 12] : NAMES[h % 12] + ' o’clock') + ' ' + part;
  };
  B.NUM = ['no', 'one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight'];
  B.count = function (n) { return B.NUM[n] + ' bell' + (n === 1 ? '' : 's'); };
  // The strokes of n bells: in pairs, a short gap inside a pair and a longer one between pairs.  Seconds from the first stroke.
  B.PAIR = 0.45; B.GAP = 1.25;
  B.strokes = function (n) { var out = [], i, t = 0; for (i = 0; i < n; i++) { out.push(Math.round(t * 100) / 100); t += (i % 2 === 0) ? B.PAIR : B.GAP; } return out; };
  B.dots = function (n) { var s = '', i; for (i = 0; i < n; i++) s += (i && i % 2 === 0 ? ' ' : '') + '●'; return s; };          // the strokes as dots, in pairs
  B.pairs = function (n) { var p = Math.floor(n / 2), one = n % 2; return (p ? (p === 1 ? 'one pair' : B.NUM[p] + ' pairs') : '') + (p && one ? ' and ' : '') + (one ? 'one alone' : ''); };
  // The question: five bells in the afternoon.
  B.Q = { t: 29, way: 'B' };            // half past two in the afternoon
  B.ANSWERS = ['Half past two', 'Five o’clock', 'Half past four', 'Twenty-five past twelve'];
  B.RIGHT = 'Half past two';
  B.verdict = function (pick) {
    var n = B.bells(B.Q.t, B.Q.way), tail = 'The bell does not count the hours. A ship’s day is cut into watches, turns of duty of four hours, and the bell counts the half hours since the watch began. The afternoon watch began at noon, and ' + B.NUM[n] + ' half hours on is half past two.';
    if (pick === B.RIGHT) return '✓ Half past two. ' + tail;
    return '✗ You said ' + pick.toLowerCase().replace('o’clock', 'o’clock') + '. It is half past two. ' + tail;
  };
  B.LOCKED = 'When you have guessed, you can go through the ship’s whole day.';
  B.sayTime = function (t, way) {
    var n = B.bells(t, way), w = B.watch(t), plain = ((t - 1) % 8) + 1, s = B.clock(t) + ', ' + B.spoken(t) + ': ' + B.count(n) + ' in ' + w + '.';
    if (n === 8) s += ' The watch is over and the next one begins.';
    if (way === 'B' && n !== plain) s += ' (Counted straight on it would be ' + B.NUM[plain] + '.)';
    return s;
  };
  B.sayWay = function (way) { return way === 'B' ? 'The British way: after four bells at six o\u2019clock the count begins again, one, two, three, and then eight at eight o\u2019clock.' : 'The American way, as a handbook of the United States Navy has it in 1911: the count runs straight on through the evening, five, six, seven, eight.'; };
  B.sayNow = function (h, m, way) {    // by a clock that shows h:m, the last bells struck and when
    var mins = h * 60 + m, t = Math.floor(mins / 30), two = function (x) { return (x < 10 ? '0' : '') + x; }; if (t === 0) t = 48;
    return 'Right now, by this device’s clock (' + two(h) + ':' + two(m) + '), the last bells struck were ' + B.NUM[B.bells(t, way)] + ', at ' + B.clock(t) + '.';
  };
  // ---- the story, and when it is first in print (the second guess and the strip of years)
  B.Q2 = { answers: ['Within ten years', 'About seventy years', 'About a hundred years', 'About a hundred and fifty'], right: 'About a hundred years' };
  B.verdict2 = function (pick) {
    var tail = ' The earliest telling I found is of May 1896, ninety-nine years after the mutinies: an article that American newspapers took from the Chicago Record. The bell itself is in print by 1830, and in 1834 in a yarn of a mutiny set for that very half hour, with no reason given for the bell. British newspapers I could not search.';
    return (pick === B.Q2.right ? '✓ About a hundred years, in what I could search.' : '✗ You said ' + pick.charAt(0).toLowerCase() + pick.slice(1) + '. In what I could search it is about a hundred years.') + tail;
  };
  B.LOCKED2 = 'The pages open when you have guessed.';
  B.KINDS = { R: 'The record', C: 'The bell, and no reason given', A: 'The same bell in an American navy man’s yarn', N: 'The story', D: 'A doubt' };
  // Nine pages in order of their dates (the card of 1830 was of 1835, the same story in its book, until the day's last look): y the year, k the kind, w where, q the page's own words, n a note.
  B.ENTRIES = [
    { y: 1797, k: 'R', w: 'The Trial of Richard Parker, printed at Edinburgh in 1797. Lieutenant Justice of the Sandwich tells the court how the mutiny at the Nore began, on 12 May:',
      q: 'At eight o’clock I piped to breakfast; at half past nine, I gave orders to turn the hands up and clear hawser. The ship’s company all got forward on the booms, and gave three cheers',
      n: 'A morning, and cheers. A search of a machine’s reading of the printed trial finds no ship’s bell in it.' },
    { y: 1830, k: 'A', w: 'The New-York Mirror, 7 August 1830: an American navy man’s yarn, by William Leggett.',
      q: 'as it was only three bells of the second dog-watch, and of course too early to turn in',
      n: 'Half past seven as three bells: the count begun again at six. It is the earliest page I found that counts so, and it is American. The page does not name the ship; the teller’s other ships, later in the story, are American. (The “American way” of the buttons above is the United States Navy’s of 1911.)' },
    { y: 1834, k: 'C', w: 'The Monthly Magazine, London, August 1834: a sailor’s yarn.',
      q: 'waited till nearly one bell in the last dog-watch (’cause we always in that ship piped the hammocks down exactly at one bell)',
      n: 'After four bells at six comes one bell, and nobody remarks on it. (A Dublin magazine of that March has “two bells of the second dog-watch” with the note “Seven o’clock, p. m.”: the earliest British page I found.) In the yarn a mutiny is planned for the piping down of hammocks, which in that ship was at one bell, and the captain is warned in time. Of five bells it says nothing, and I cannot show that such yarns are the seed of the later story.' },
    { y: 1896, k: 'N', w: 'The Times-Democrat, Lima, Ohio, 6 May 1896, from the Chicago Record: the earliest telling I found.',
      q: 'But in one of those mutinies the signal agreed upon by mutineers was the stroke of five bells, 6:30 p. m. When that signal came, the mutineers rose to slay their officers.',
      n: 'Ninety-nine years after, told as fact, with no ship, no place and no source. A boys’ book printed at Boston the same year has much the same sentences with “It is said” before them; which of the two came first I cannot tell.' },
    { y: 1904, k: 'N', w: 'St. Louis Post-Dispatch, 13 March 1904: another shape.',
      q: 'The signal agreed upon was seven bells of the second dog watch. The mutiny actually began at the arranged time, but failed, the ringleaders being executed.',
      n: 'Seven bells now, not five, and “the fleets lying at Spithead and the Nore”: the first telling I found that names a place.' },
    { y: 1911, k: 'N', w: 'Henry Williams, The United States Navy: a handbook, New York, 1911.',
      q: 'The officers learned of the plot, and to avoid giving the signal, struck only one bell at that hour.',
      n: 'The earliest telling I found in which the bell itself forestalls the plot, as later books have it. In every telling I found before this one the mutiny breaks out.' },
    { y: 1913, k: 'R', w: 'Conrad Gill, The Naval Mutinies of 1797, Manchester, 1913, written from the Admiralty’s papers. Of the Nore:',
      q: 'at half-past nine, when all hands were turned on deck to clear hawse, they crowded forward and gave three cheers—a proceeding which was by that time recognized as the regular signal for mutiny',
      n: 'The historian’s signal for mutiny in 1797 is three cheers. A search of a machine’s reading of his book finds no ship’s bell in it.' },
    { y: 1925, k: 'N', w: 'Rex Clements, A Gipsy of the Horn, Boston, 1925: a British seaman’s book in its American edition.',
      q: 'five bells in the second dog-watch was the concerted signal for the Mutiny at the Nore to begin, and since that historic occasion it has never been struck on board a British ship',
      n: 'The Nore alone, as the later tellings quoted in the write-up have it. By the evidence at the trial the Nore began at half past nine in the morning.' },
    { y: 1955, k: 'D', w: 'A Beginner’s Guide to the Sea (1955 by the library’s record). The library lends this book and does not show it whole: these are the words that its search shows.',
      q: 'However, as that famous mutiny took place in the early morning the story is probably without foundation',
      n: 'The earliest doubt I found. The words shown do not name the mutiny; of the Nore, the trial says the same: it began in the morning.' }
  ];
  B.START = 3;                          // the strip opens on the earliest telling
  B.Y0 = 1790; B.Y1 = 1960;             // the strip's span of years
  B.xOf = function (y) { return 8 + 344 * (y - B.Y0) / (B.Y1 - B.Y0); };
  B.NEAR = 9;                           // two marks nearer than this stand one above the line and one below it
  B.yOf = function (i) { var x = B.xOf(B.ENTRIES[i].y), E = B.ENTRIES, low = function (k) { return k > 0 && B.xOf(E[k].y) - B.xOf(E[k - 1].y) < B.NEAR && !low(k - 1); };
    if (low(i)) return 24; if (i + 1 < E.length && B.xOf(E[i + 1].y) - x < B.NEAR) return 14; return 19; };
  B.kindLine = function (i) { var e = B.ENTRIES[i]; return B.KINDS[e.k] + ', ' + e.y; };
  B.quote = function (i) { return '“' + B.ENTRIES[i].q + '”'; };
  B.count2 = function (i) { return (i + 1) + ' of ' + B.ENTRIES.length; };
  if (typeof module !== 'undefined' && module.exports) module.exports = { BELLS: B }; else root.BELLS = B;
})(typeof window !== 'undefined' ? window : this);
