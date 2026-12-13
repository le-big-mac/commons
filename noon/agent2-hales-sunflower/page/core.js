// core.js : Hales's chain of sums as a reckoner.  Pure functions: no page, no clock.  The same sums are done by ../reckon.py with
// whole numbers and fractions; test-core.js holds the two together.
(function (root) {
  const GR_OZ = 437.5;              // grains in an ounce avoirdupois (the book, page 10)
  const GR_CU = 254;                // grains in a cubic inch of water (the book, page 7)
  const G_OZ = 28.349523125, M2_IN2 = 0.00064516, MM_IN = 25.4;
  // The figures as the book prints them (first edition, 1727, pages 5 to 12).
  const HALES = { plantOz: 20, plantHours: 12, nightOz: 2, plantIn2: 5616, plantLb: 3,
                  manOz: 31, lungsOz: 6, manFt2: 15, manLb: 160, foodOz: 74, stoolOz: 5 };
  // Today's round figures for a resting adult (a textbook's: K. Brandis, Fluid Physiology, section 3.2): grams of water a day
  // through the skin without sweat, and by the lungs.  And the rule of Du Bois and Du Bois (1916) for a body's surface.
  const TODAY_SKIN_G = 400, TODAY_LUNGS_G = 400;
  function duBois(lb, inches) { return 0.007184 * Math.pow(lb * 0.45359237, 0.425) * Math.pow(inches * 2.54, 0.725); }      // square metres
  function r1(x) { return Math.round(x * 10) / 10; }
  // The presets of the page: each changes what its name says and nothing else.  (The last one also sets the same hours for both.)
  const PRESETS = {
    hales: { label: 'Hales’s figures', set: {} },
    hours: { label: 'the same hours for both', set: { plantOz: 22, plantHours: 24 } },
    greatest: { label: 'the plant’s greatest twelve hours', set: { plantOz: 30, plantHours: 12 } },
    today: { label: 'the same hours, and a man of today', set: { plantOz: 22, plantHours: 24, manOz: r1((TODAY_SKIN_G + TODAY_LUNGS_G) / G_OZ), lungsOz: r1(TODAY_LUNGS_G / G_OZ), manFt2: r1(duBois(160, 67) / M2_IN2 / 144) } }
  };
  function preset(name) { return Object.assign({}, HALES, PRESETS[name].set); }
  function cubic(oz) { return oz * GR_OZ / GR_CU; }                    // ounces of water as cubic inches, the book's way
  function chain(v) {
    const plantCu = cubic(v.plantOz), plantUnder = v.plantIn2 / plantCu;            // the plant loses 1/plantUnder of an inch in depth
    const skinOz = v.manOz - v.lungsOz, manIn2 = v.manFt2 * 144, manCu = cubic(skinOz), manUnder = manIn2 / manCu;
    const ratio = plantUnder / manUnder;                                           // the man to the plant, for equal surfaces
    const plantDay = v.plantHours === 24 ? v.plantOz : v.plantOz + v.nightOz;       // ounces in a day and a night
    const bulk = (plantDay / (v.plantLb * 16)) / ((v.foodOz - v.stoolOz) / (v.manLb * 16));
    return { plantCu, plantUnder, skinOz, manIn2, manCu, manUnder, ratio, plantDay, bulk,
             plantMm: MM_IN / plantUnder, manMm: MM_IN / manUnder,
             plantGm2: v.plantOz * G_OZ / (v.plantIn2 * M2_IN2), manGm2: skinOz * G_OZ / (manIn2 * M2_IN2),
             sameHours: v.plantHours === 24 };
  }
  // a number to a short form: whole if it is, else one decimal; n under 1 as a whole number
  function f1(x) { const r = Math.round(x * 10) / 10; return (r === Math.round(r) ? String(Math.round(r)) : r.toFixed(1)); }
  function whole(x) { return String(Math.round(x)); }
  function ratioWords(r) { return (Math.round(r * 100) / 100).toFixed(2).replace(/0$/, '').replace(/\.$/, '') + ' : 1'; }
  function sentence(v) {
    const c = chain(v);
    const hours = v.plantHours === 24 ? 'a day and a night' : 'the twelve hours of day';
    let s = 'The plant: ' + f1(v.plantOz) + ' ounces in ' + hours + ' are ' + f1(c.plantCu) + ' cubic inches of water, spread over ' + whole(v.plantIn2) + ' square inches: a film 1/' + whole(c.plantUnder) + ' of an inch deep. ';
    s += 'The man: ' + f1(c.skinOz) + ' ounces by the skin in a day and a night are ' + f1(c.manCu) + ' cubic inches over ' + whole(c.manIn2) + ' square inches: 1/' + whole(c.manUnder) + '. ';
    s += 'Surface for surface, the man to the plant as ' + ratioWords(c.ratio) + (c.sameHours ? '.' : (v.plantOz === HALES.plantOz ? ' (his day and night against its twelve hours of day; its night adds a little: the second button).' : ' (his day and night against its twelve hours of day).'));
    if (v.plantOz === HALES.plantOz && v.plantHours === 12 && v.plantIn2 === HALES.plantIn2 && v.manOz === HALES.manOz && v.lungsOz === HALES.lungsOz && v.manFt2 === HALES.manFt2)
      s += ' The book rounds as it goes: it takes 34 cubic inches, prints 1/165, and calls 165 to 50 “3⅓ : 1”.';
    return s;
  }
  // the bars' scale is fixed at the depth of Hales's man, so that a bar that shrinks is seen to shrink; a deeper film stretches it
  function barTop(c) { return Math.max(1 / chain(HALES).manUnder, 1 / c.manUnder, 1 / c.plantUnder); }
  // the hours' switch: Hales's twenty ounces of the day become his twenty-two of the day and night, and back; other figures stay
  function withHours(v, h) { const w = Object.assign({}, v, { plantHours: h }); if (h === 24 && v.plantHours === 12 && v.plantOz === HALES.plantOz) w.plantOz = HALES.plantOz + HALES.nightOz; if (h === 12 && v.plantHours === 24 && v.plantOz === HALES.plantOz + HALES.nightOz) w.plantOz = HALES.plantOz; return w; }
  const api = { barTop, withHours, GR_OZ, GR_CU, HALES, PRESETS, TODAY_SKIN_G, TODAY_LUNGS_G, duBois, preset, cubic, chain, sentence, f1, whole, ratioWords };
  if (typeof module !== 'undefined' && module.exports) module.exports = api; else root.HalesCore = api;
})(typeof window !== 'undefined' ? window : globalThis);
