// shot-thumb.js PAGE OUT.png : the picture of the buoy's record after the button, with a line laid as the first reader laid it
// (the 20-second waves on 16 July 02:00, the 12½-second waves on 18 July 05:00), for the list of my pages.
const { chromium } = require('playwright');
(async () => {
  const [page, out] = [process.argv[2], process.argv[3]];
  const b = await chromium.launch(); const c = await b.newContext({ viewport: { width: 640, height: 900 }, deviceScaleFactor: 2 });
  const p = await c.newPage(); await p.goto('file://' + require('path').resolve(page)); await p.waitForFunction(() => window.__swell);
  const set = (id, v) => p.evaluate(a => { const s = document.getElementById(a[0]); s.value = a[1]; s.dispatchEvent(new Event('input', { bubbles: true })); }, [id, v]);
  await set('sA', 74); await set('sB', 125); await p.click('#show'); await p.waitForTimeout(700);
  await p.locator('#spec').screenshot({ path: out });
  console.log(await p.innerText('#say'));
  await b.close();
})();
