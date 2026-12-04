/* core.js -- the arithmetic and the words of the page "The knob marked Brightness", with no page in it: node runs it for its test, the page
   pastes it in.  The set in the page is the reference display of the television standards (ITU-R BT.1886):
       light = gain * max(signal + lift, 0) ^ 2.4
   where "lift" is what the knob marked Brightness changes and "gain" what the knob marked Contrast changes.  The page shows that light on
   the visitor's own screen, which has much the same curve; so what it draws is  shade = k * max(signal + lift, 0),  cut off at 1 (a screen
   can give no more than its white), with k = gain ^ (1 / 2.4).  The knobs' positions are whole numbers:
       brightness  -20 .. +20   lift = brightness / 100   (0 is where black is black)
       contrast      0 ..  20   k = 0.60 + contrast * 0.035   (so 0.60 .. 1.30; about 11.4 gives 1) */
(function (root) {
  var K = {};
  K.GAMMA = 2.4; K.STRIPE = 0.04;                        // the two test stripes: this far below and above black (a studio's are at 0.02)
  K.B_MIN = -20; K.B_MAX = 20; K.C_MIN = 0; K.C_MAX = 20; K.START = { b: 9, c: 3 };     // as the page opens: black lifted, picture dim
  K.lift = function (b) { return b / 100; };
  K.k = function (c) { return 0.60 + c * 0.035; };
  K.shade = function (v, b, c) { return Math.max(0, Math.min(1, K.k(c) * (v + K.lift(b)))); };          // what is drawn, 0 .. 1
  K.light = function (v, b, c) { return Math.pow(K.shade(v, b, c), K.GAMMA); };                          // the light it gives, 1 = all this screen has
  K.STEPS = (function () { var a = [], i; for (i = 0; i <= 20; i++) a.push(i / 20); return a; })();      // the staircase: black to white in 20 steps
  K.lostDark = function (b, c) { var n = 0; K.STEPS.forEach(function (v) { if (v > 0 && K.shade(v, b, c) === 0) n++; }); return n; };     // steps above black that show as black
  K.lostLight = function (b, c) { var n = 0; K.STEPS.forEach(function (v) { if (v < 1 && K.shade(v, b, c) === 1) n++; }); return n; };    // steps below white that show as white
  K.white = function (b, c) { return Math.round(100 * K.light(1, b, c)); };                              // white's light, in 100 of all the screen has
  K.ratio = function (b, c) { var k = K.light(0, b, c); return k > 0 ? Math.round(K.light(1, b, c) / k) : Infinity; };   // white's light over black's
  K.black = function (b) { return b > 0 ? 'lifted' : b > -100 * K.STRIPE ? 'set' : 'crushed'; };
  K.mean = function (b, c) { var s = 0; K.STEPS.forEach(function (v) { s += K.light(v, b, c); }); return Math.round(100 * s / K.STEPS.length); };   // the staircase's light on average, in 100 of all the screen has
  K.sayBlack = function (b, c) {
    var s = K.black(b), n = K.lostDark(b, c);
    if (s === 'lifted') return 'Black is grey: the left stripe shows, and it should not.';
    if (s === 'set') return 'Black is black: the left stripe has gone; the right one is still there, faintly.';
    return 'Too far: both stripes have gone' + (n ? ', and the ' + (n === 1 ? 'step above black is' : n + ' steps above black are') + ' black too.' : '.');
  };
  K.sayWhite = function (b, c) {
    var w = K.white(b, c), r = K.ratio(b, c), n = K.lostLight(b, c);
    return 'White gives ' + w + ' in 100 of the set’s full light' + (n ? ', and so ' + (n === 1 ? 'does the step' : 'do the ' + n + ' steps') + ' below it' : '') + '. ' +
      (r === Infinity ? 'Black gives none.' : 'That is ' + r + ' times what black gives.');
  };
  K.VERDICT = { brightness: '✗ You said Brightness. The standards say Contrast: Brightness lifts everything, black included. Try both.',
                contrast: '✓ Contrast, say the standards: Brightness lifts everything, black included. Try both.' };
  K.LOCKED = 'Guess first; then the two knobs are yours to turn.';
  K.DONE = '✓ Black is set. Contrast is now to taste: as bright as you like, short of the top steps running together.';
  // what to do next, black first and then white (the order of Poynton's note; the standard gives no order for a set of this kind)
  K.next = function (b, c) {
    var s = K.black(b);
    if (s === 'lifted') return 'Next: turn Brightness down until the left stripe has just gone.';
    if (s === 'crushed') return 'Next: turn Brightness up until the right stripe is back.';
    if (b < 0) return 'Next: Brightness up a little, to the last place where the left stripe is gone.';
    if (K.lostLight(b, c) > 0) return 'Next: turn Contrast down until the top steps of the staircase come apart.';
    return K.DONE;
  };
  K.done = function (b, c) { return K.next(b, c) === K.DONE; };
  root.KNOB = K;
})(typeof module !== 'undefined' ? module.exports : window);
