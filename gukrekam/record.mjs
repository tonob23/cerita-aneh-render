import { chromium } from 'playwright-core';
import fs from 'node:fs';

const zipUrl = fs.readFileSync('gukrekam/zip-url.txt', 'utf8').trim();
const zip = Buffer.from(await (await fetch(zipUrl)).arrayBuffer());
fs.writeFileSync('/tmp/guk-guk-character.zip', zip);
console.log('zip bytes', zip.length);

const browser = await chromium.launch({ args: ['--use-gl=swiftshader'] });
const ctx = await browser.newContext({
  viewport: { width: 720, height: 1280 },
  recordVideo: { dir: 'video', size: { width: 720, height: 1280 } },
});
const page = await ctx.newPage();
const log = (...a) => console.log(...a);
async function clickText(text, timeout = 8000) {
  const el = page.getByText(text, { exact: false }).first();
  await el.waitFor({ timeout });
  await el.click();
  log('klik', text);
  await page.waitForTimeout(900);
}
await page.goto('https://langcore-live2d-studio.togetherconsider.workers.dev', { waitUntil: 'domcontentloaded' });
await page.waitForTimeout(6000);
await page.screenshot({ path: 'shot-1-awal.png' });
try { await clickText('More'); } catch (e) { log('More gagal', e.message); }
try { await clickText('Accessories'); } catch (e) { log('Accessories gagal', e.message); }
await page.screenshot({ path: 'shot-2-panel.png' });
const [chooser] = await Promise.all([
  page.waitForEvent('filechooser', { timeout: 15000 }),
  clickText('Import Pack'),
]);
await chooser.setFiles('/tmp/guk-guk-character.zip');
log('zip dipilih');
await page.waitForTimeout(5000);
await page.screenshot({ path: 'shot-3-impor.png' });
const bodyText = await page.evaluate(() => document.body.innerText.slice(0, 2000));
log('teks halaman:', bodyText.replace(/\n+/g, ' | ').slice(0, 800));
// tutup panel bila ada tombol Close/×
for (const t of ['Close', '×']) {
  try { await page.getByText(t, { exact: true }).first().click({ timeout: 2000 }); log('tutup panel', t); break; } catch {}
}
await page.waitForTimeout(1500);
// Follow: gerak pointer kiri-kanan-atas
for (const [x, y] of [[120, 500], [600, 500], [360, 200], [360, 700], [360, 500]]) {
  await page.mouse.move(x, y, { steps: 25 });
  await page.waitForTimeout(1400);
}
await page.screenshot({ path: 'shot-4-follow.png' });
// Emotes
try {
  await clickText('Emotes');
  await clickText('Wink');
  await page.waitForTimeout(1800);
  await page.screenshot({ path: 'shot-5-wink.png' });
  for (const v of ['O', 'A']) {
    try { await page.getByText(v, { exact: true }).first().click({ timeout: 3000 }); log('vokal', v); } catch (e) { log('vokal gagal', v); }
    await page.waitForTimeout(1600);
  }
  await page.screenshot({ path: 'shot-6-vokal.png' });
  try { await clickText('Neutral'); } catch {}
} catch (e) { log('emotes gagal', e.message); }
await page.mouse.move(360, 500, { steps: 20 });
await page.waitForTimeout(2000);
await ctx.close();
await browser.close();
console.log('rekam selesai');
