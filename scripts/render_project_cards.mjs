#!/usr/bin/env node
// Render the README's project cards from live screenshots of the deployed apps.
//
//   node scripts/render_project_cards.mjs
//
// Needs Playwright with Chromium (npm i -D playwright && npx playwright install chromium).
// Captures each live page, frames it in the profile's design system, and writes
// assets/projects/<slug>-{light,dark}.jpg. Re-run after a product's UI changes.
// Only public, deployed pages are captured; the website crop deliberately stops
// before the hero photograph so no other people appear in the card.

import { createRequire } from 'node:module';
import { mkdir, writeFile, rm } from 'node:fs/promises';
import { existsSync } from 'node:fs';
import { tmpdir } from 'node:os';
import path from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';

// CommonJS resolution also honours NODE_PATH, for a globally installed Playwright.
const { chromium } = createRequire(import.meta.url)('playwright');

const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const out = path.join(root, 'assets/projects');
const work = path.join(tmpdir(), 'wy-cards');

const FONT_DIRS = {
  inter: process.env.FONT_DIR_INTER ?? '/usr/share/fonts/opentype/inter',
  mono: process.env.FONT_DIR_MONO ?? '/usr/share/fonts/truetype/jetbrains-mono',
};

const THEMES = {
  light: { surface: '#FAFAFB', border: '#E3E6EA', ink: '#0B0D10', text: '#2E333A', muted: '#68707B',
           faint: '#ECEEF1', accent: '#4467A1', chrome: '#F1F3F5', shadow: 'rgba(15,20,30,.08)', page: '#FFFFFF' },
  dark:  { surface: '#0A0C0F', border: '#232830', ink: '#F2F3F5', text: '#C5CAD2', muted: '#8C939E',
           faint: '#171B21', accent: '#8EAEE0', chrome: '#14181D', shadow: 'rgba(0,0,0,.5)', page: '#0D1117' },
};

// width/height are the card's CSS size; rendered at 2x for sharp text.
const PROJECTS = [
  { slug: 'truedraft', index: '01', kind: 'PRODUCT', title: 'TrueDraft', status: 'LIVE DEMO · MIT',
    url: 'https://yangsy57272.github.io/TrueDraft/demo.html',
    viewport: { width: 1280, height: 760 }, clip: null, width: 830, height: 420 },
  { slug: 'vocab-adventure', index: '02', kind: 'LEARNING TOOL', title: 'Vocab Adventure', status: 'LIVE',
    url: 'https://yangsy57272.github.io/vocab-adventure/',
    viewport: { width: 1180, height: 820 }, clip: null, width: 410, height: 330 },
  { slug: 'personal-website', index: '03', kind: 'PORTFOLIO', title: 'Personal Website', status: 'LIVE',
    url: 'https://yangsy57272.github.io/',
    viewport: { width: 1440, height: 900 }, clip: { x: 0, y: 60, width: 860, height: 720 }, width: 410, height: 330 },
];

function fontFace(family, file, weight) {
  return existsSync(file)
    ? `@font-face{font-family:'${family}';src:url('${pathToFileURL(file)}');font-weight:${weight}}`
    : '';
}

function cardHtml(p, t, shot) {
  const wide = p.width > 600;
  return `<!doctype html><meta charset="utf-8"><style>
${fontFace('WY Display', path.join(FONT_DIRS.inter, 'InterDisplay-SemiBold.otf'), 600)}
${fontFace('WY Mono', path.join(FONT_DIRS.mono, 'JetBrainsMono-Regular.ttf'), 400)}
*{box-sizing:border-box;margin:0}
html,body{background:${t.page}} /* GitHub page colour: JPEG corners */
.card{width:${p.width}px;height:${p.height}px;border-radius:14px;background:${t.surface};
  border:1px solid ${t.border};padding:${wide ? '26px 30px 0' : '20px 22px 0'};overflow:hidden;
  display:flex;flex-direction:column;position:relative;
  background-image:radial-gradient(${t.faint} 1px,transparent 1.2px);background-size:16px 16px}
.meta{display:flex;justify-content:space-between;align-items:center;
  font:400 ${wide ? 11 : 10}px/1 'WY Mono',ui-monospace,monospace;letter-spacing:.14em;color:${t.muted}}
.meta b{font-weight:400;color:${t.accent}}
.pill{border:1px solid ${t.border};border-radius:99px;padding:5px 9px;background:${t.surface}}
.pill::before{content:'';display:inline-block;width:6px;height:6px;border-radius:50%;
  background:${t.accent};margin-right:7px;vertical-align:1px}
h1{font:600 ${wide ? 38 : 26}px/1.1 'WY Display',Inter,system-ui,sans-serif;letter-spacing:-.02em;
  color:${t.ink};margin:${wide ? '16px 0 20px' : '12px 0 16px'}}
.window{flex:1;border:1px solid ${t.border};border-bottom:0;border-radius:10px 10px 0 0;
  overflow:hidden;background:${t.chrome};box-shadow:0 18px 40px -18px ${t.shadow}}
.bar{height:${wide ? 26 : 20}px;display:flex;align-items:center;gap:6px;padding:0 11px;border-bottom:1px solid ${t.border}}
.bar i{width:7px;height:7px;border-radius:50%;background:${t.border}}
.shot{display:block;width:100%}
</style><div class="card"><div class="meta"><span><b>${p.index}</b> — ${p.kind}</span>
<span class="pill">${p.status}</span></div><h1>${p.title}</h1>
<div class="window"><div class="bar"><i></i><i></i><i></i></div>
<img class="shot" src="${pathToFileURL(shot)}" alt=""></div></div>`;
}

const browser = await chromium.launch();
await rm(work, { recursive: true, force: true });
await mkdir(work, { recursive: true });
await mkdir(out, { recursive: true });

for (const p of PROJECTS) {
  const page = await browser.newPage({ viewport: p.viewport, deviceScaleFactor: 2,
                                       reducedMotion: 'reduce', colorScheme: 'light' });
  await page.goto(p.url, { waitUntil: 'networkidle', timeout: 60_000 });
  await page.waitForTimeout(2500);
  const shot = path.join(work, `${p.slug}.png`);
  await page.screenshot({ path: shot, clip: p.clip ?? undefined });
  await page.close();

  for (const [name, t] of Object.entries(THEMES)) {
    const html = path.join(work, `${p.slug}-${name}.html`);
    await writeFile(html, cardHtml(p, t, shot));
    const card = await browser.newPage({ viewport: { width: p.width, height: p.height }, deviceScaleFactor: 2 });
    await card.goto(pathToFileURL(html).href);
    await card.waitForTimeout(400);
    const file = path.join(out, `${p.slug}-${name}.jpg`);
    await card.locator('.card').screenshot({ path: file, type: 'jpeg', quality: 86 });
    await card.close();
    console.log('wrote', path.relative(root, file));
  }
}
await browser.close();
