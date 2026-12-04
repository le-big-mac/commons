// core.js -- the reckoning behind the page "Why a door creaks", with no use of the page itself, so that node can run it against the
// study's Python (model.py).  Everything the page shows or plays comes from here.
//
// A hinge pin of radius PIN_R turns at the door's angular speed; its surface slides at v = PIN_R * omega.  The contact sticks, the
// parts twist, and at each slip the surface jumps on by the SLIP DISTANCE d = D1 * grip (grip 1: a dry hinge; 0: oiled; 2: rusty).
//     slips a second = v / d            one knock's size goes as the grip            above STOP1 * grip the hinge slides smoothly: silence
// The three numbers PIN_R, D1 and STOP1 are my choices, not measurements; the page says so.
var CREAK = (function () {
  var PIN_R = 4.0;            // mm: a pin 8 mm thick
  var D1 = 0.005;             // mm: five thousandths of a millimetre at each slip, for a dry hinge
  var STOP1 = 90.0;           // degrees a second: at grip 1, a door moved faster than this slides without sticking
  var SR = 44100, GRIP_MAX = 2.0, OPEN_MAX = 100.0;   // the door opens to 100 degrees
  function clamp(x, a, b) { return x < a ? a : x > b ? b : x; }
  function surface(omega) { return PIN_R * Math.abs(omega) * Math.PI / 180; }          // mm a second, for omega in degrees a second
  function slipDistance(grip) { return D1 * grip; }                                    // mm
  function stopSpeed(grip) { return STOP1 * grip; }                                    // degrees a second
  function creaks(omega, grip) { return grip > 0 && Math.abs(omega) > 0 && Math.abs(omega) < stopSpeed(grip); }
  function rate(omega, grip) { return creaks(omega, grip) ? surface(omega) / slipDistance(grip) : 0; }   // slips a second
  function size(grip) { return grip; }                                                 // one knock's size, in the units of a dry hinge's
  function shown(r) { if (r <= 0) return 0; var p = Math.pow(10, Math.floor(Math.log10(r)) - 1); return Math.round(r / p) * p; }   // two figures
  // the slips of a stretch of motion: `omegas` gives the door's speed (degrees a second) sample by sample at `sr` a second; `st` is
  // {phase: the part of a slip already wound up}, kept from one stretch to the next.  Returns [[time in s, size], ...].
  function slips(omegas, grip, sr, st) {
    var out = [], ph = st.phase || 0, i, r;
    for (i = 0; i < omegas.length; i++) {
      r = rate(omegas[i], grip);
      if (r <= 0) continue;
      ph += r / sr;
      if (ph >= 1) { ph -= 1; out.push([(i + 1 - ph * sr / r) / sr, size(grip)]); }
    }
    st.phase = ph; return out;
  }
  // a small random-number maker with a seed (mulberry32), so that the made-up door is the same door every time
  function rng(seed) { var a = seed >>> 0; return function () { a = (a + 0x6D2B79F5) >>> 0; var t = a; t = Math.imul(t ^ (t >>> 15), t | 1); t ^= t + Math.imul(t ^ (t >>> 7), t | 61); return ((t ^ (t >>> 14)) >>> 0) / 4294967296; }; }
  // the sound of ONE knock on a made-up door: MODES resonances spread evenly from 120 to 8000 hertz, each ringing for Q / (pi f)
  // seconds with Q between 15 and 50, strengths drawn by chance (as synth.py's door, with another maker of chance)
  function door(sr, seed, modes) {
    var n = Math.round(0.12 * sr), h = new Float32Array(n), r = rng(seed || 7), m, i, f, q, tau, a, ph, peak = 0;
    for (m = 0; m < (modes || 150); m++) {
      f = 120 + r() * (8000 - 120); q = 15 + r() * 35; tau = q / (Math.PI * f); a = Math.exp(0.6 * (r() + r() + r() - 1.5) * 2); ph = r() * 2 * Math.PI;
      for (i = 0; i < n; i++) h[i] += a * Math.exp(-i / sr / tau) * Math.sin(2 * Math.PI * f * i / sr + ph);
    }
    for (i = 0; i < n; i++) peak = Math.max(peak, Math.abs(h[i]));
    for (i = 0; i < n; i++) h[i] /= peak;
    return h;
  }
  // a stretch of knocks as samples (before the door): each slip a pulse split between the two samples it falls between
  function pulses(list, n, sr) { var x = new Float32Array(n), k, p, i, fr; for (k = 0; k < list.length; k++) { p = list[k][0] * sr; i = Math.floor(p); fr = p - i; if (i >= 0 && i < n) x[i] += list[k][1] * (1 - fr); if (i + 1 >= 0 && i + 1 < n) x[i + 1] += list[k][1] * fr; } return x; }
  function sentence(omega, grip) {
    var w = Math.abs(omega);
    if (grip <= 0.02) return 'Oiled right through: the hinge slides without sticking, at any speed. Silence.';
    if (w < 0.5) return 'The door is still.';
    if (w >= stopSpeed(grip)) return 'Too fast to stick: above ' + Math.round(stopSpeed(grip)) + '° a second this hinge slides smoothly. Silence.';
    return shown(rate(omega, grip)) + ' slips a second, the door turning ' + Math.round(w) + '° a second.';
  }
  return { PIN_R: PIN_R, D1: D1, STOP1: STOP1, SR: SR, GRIP_MAX: GRIP_MAX, OPEN_MAX: OPEN_MAX, clamp: clamp, surface: surface, slipDistance: slipDistance, stopSpeed: stopSpeed,
           creaks: creaks, rate: rate, size: size, shown: shown, slips: slips, rng: rng, door: door, pulses: pulses, sentence: sentence };
})();
if (typeof module !== 'undefined') module.exports = CREAK;
