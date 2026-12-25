const { chromium } = require(process.env.PLAYWRIGHT_MODULE || 'playwright');
const assert = require('node:assert/strict');
const target = process.argv[2];
if (!target) throw new Error('Usage: node tools/web_smoke.cjs URL');
(async () => {
  const browser = await chromium.launch({channel:'chrome', headless:true});
  try {
    for (const viewport of [{width:1920,height:900},{width:390,height:844}]) {
      const context = await browser.newContext({viewport});
      const page = await context.newPage();
      const errors = [];
      page.on('console', msg => {
        if (msg.type() === 'error' && /integrity|stylesheet|mime type|refused to apply/i.test(msg.text())) errors.push(msg.text());
      });
      await page.goto(target, {waitUntil:'domcontentloaded',timeout:30000});
      await page.locator('#title').waitFor({state:'visible'});
      await page.locator('#unduh-utama').waitFor({state:'visible'});
      await page.evaluate(() => document.fonts.ready);
      const result = await page.evaluate(() => ({
        height:innerHeight,
        title:document.querySelector('#title').getBoundingClientRect().toJSON(),
        styles:[...document.querySelectorAll('link[rel=stylesheet]')].map(l=>({url:l.href,loaded:!!l.sheet})),
        star:[...document.querySelectorAll('.aksi-utama a')].find(a=>a.href==='https://github.com/luzwaredigigoods-dot/Bara-Kilat')?.href,
      }));
      assert(result.styles.length >= 2 && result.styles.every(s=>s.loaded), JSON.stringify(result.styles));
      assert(result.title.top >= 0 && result.title.top < result.height * .85, 'Hero layout broken: title is offscreen');
      assert(result.star, 'Star link missing');
      assert.equal(errors.length,0,errors.join('\n'));
      await page.locator('button.data-github').first().click();
      await page.locator('#statistik[open]').waitFor({state:'visible',timeout:10000});
      assert(await page.locator('#statistik [data-total]').isVisible(), 'Download count missing');
      await page.locator('#statistik button[aria-label="Tutup statistik"]').click();
      console.log('Chrome smoke PASS', viewport);
      await context.close();
    }
  } finally { await browser.close(); }
})().catch(err => {console.error(err);process.exitCode=1;});
