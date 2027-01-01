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
async function dump(label) {
  const info = await page.evaluate(() => {
    const els = [...document.querySelectorAll('button,[role=button],a')];
    return {
      title: document.title,
      text: document.body.innerText.slice(0, 1500),
      buttons: els.slice(0, 80).map(e => (e.innerText || e.getAttribute('aria-label') || e.title || '').trim()).filter(Boolean),
    };
  });
  log('DUMP', label, JSON.stringify(info).slice(0, 2500));
}
async function clickAny(texts, timeout = 6000) {
  for (const t of texts) {
    try {
      const el = page.getByText(t, { exact: false }).first();
      await el.waitFor({ timeout: 2500 });
      await el.click();
      log('klik', t);
      await page.waitForTimeout(1000);
      return true;
    } catch {}
    try {
      const el = page.locator(`[aria-label*="${t}" i], [title*="${t}" i]`).first();
      await el.waitFor({ timeout: 1500 });
      await el.click();
      log('klik aria', t);
      await page.waitForTimeout(1000);
      return true;
    } catch {}
  }
  log('tidak ketemu', texts.join('/'));
  return false;
}
try {
  await page.goto('https://langcore-live2d-studio.togetherconsider.workers.dev', { waitUntil: 'domcontentloaded' });
  await page.waitForTimeout(9000);
  await page.screenshot({ path: 'shot-1-awal.png' });
  await dump('awal');
  await clickAny(['More', '更多', 'Extensions', '扩展', 'Menu', '菜单']);
  await dump('sesudah More');
  await page.screenshot({ path: 'shot-2-panel.png' });
  await clickAny(['Accessories', '配件', '配饰', '饰品']);
  await dump('sesudah Accessories');
  await page.screenshot({ path: 'shot-3-accessories.png' });
  const chooserPromise = page.waitForEvent('filechooser', { timeout: 12000 }).catch(() => null);
  const clicked = await clickAny(['Import Pack', 'Import', '导入']);
  const chooser = await chooserPromise;
  if (chooser) {
    await chooser.setFiles('/tmp/guk-guk-character.zip');
    log('zip dipilih');
  } else {
    log('filechooser tidak muncul, clicked=', clicked);
    const input = page.locator('input[type=file]').first();
    if (await input.count()) { await input.setInputFiles('/tmp/guk-guk-character.zip'); log('zip via input langsung'); }
  }
  await page.waitForTimeout(5000);
  await page.screenshot({ path: 'shot-4-impor.png' });
  await dump('sesudah impor');
  for (const t of ['Close', '×', '关闭']) {
    try { await page.getByText(t, { exact: true }).first().click({ timeout: 1500 }); log('tutup panel', t); break; } catch {}
  }
  await page.waitForTimeout(1200);
  for (const [x, y] of [[120, 500], [600, 500], [360, 200], [360, 700], [360, 500]]) {
    await page.mouse.move(x, y, { steps: 25 });
    await page.waitForTimeout(1400);
  }
  await page.screenshot({ path: 'shot-5-follow.png' });
  if (await clickAny(['Emotes', '表情', '情绪'])) {
    await clickAny(['Wink', '眨眼']);
    await page.waitForTimeout(1800);
    await page.screenshot({ path: 'shot-6-wink.png' });
    for (const v of ['O', 'A']) {
      try { await page.getByText(v, { exact: true }).first().click({ timeout: 2500 }); log('vokal', v); } catch { log('vokal gagal', v); }
      await page.waitForTimeout(1600);
    }
    await page.screenshot({ path: 'shot-7-vokal.png' });
    await clickAny(['Neutral', '中性', '默认']);
  }
  await page.mouse.move(360, 500, { steps: 20 });
  await page.waitForTimeout(2000);
} catch (e) {
  log('ERROR utama', e.message);
  try { await page.screenshot({ path: 'shot-error.png' }); await dump('error'); } catch {}
} finally {
  await ctx.close();
  await browser.close();
}
console.log('rekam selesai');
