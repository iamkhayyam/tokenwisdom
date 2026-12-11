#!/usr/bin/env node
// capture.js — deterministic frame capture. For each frame it seeks every CSS
// animation on the page to time t (window.setT), screenshots, and pipes the PNG
// into ffmpeg. No real-time recording, so output is identical on every run.
// usage: node capture.js spec.json   spec = {html, out, width, height, fps, duration, crf}
const { chromium } = require('playwright');
const { spawn } = require('child_process');
const fs = require('fs');

(async () => {
  const spec = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
  const browser = await chromium.launch(spec.chrome ? { executablePath: spec.chrome } : {});
  const page = await browser.newPage({ viewport: { width: spec.width, height: spec.height }, deviceScaleFactor: 1 });
  await page.goto('file://' + spec.html);
  await page.evaluate(() => document.fonts.ready);
  await page.waitForFunction(() => window.__ready === true, null, { timeout: 15000 });
  if (spec.poster) {                       // still of the final composed frame, for review/thumbnail
    await page.evaluate((t) => window.setT(t), spec.duration - 0.8);
    await page.screenshot({ path: spec.poster });
  }
  const n = Math.round(spec.duration * spec.fps);
  const ff = spawn('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', String(spec.fps), '-c:v', 'png', '-i', '-',
    '-c:v', 'libx264', '-preset', 'slow', '-crf', String(spec.crf || 20), '-pix_fmt', 'yuv420p',
    '-profile:v', 'high', '-movflags', '+faststart', '-an', spec.out], { stdio: ['pipe', 'inherit', 'inherit'] });
  const done = new Promise((res, rej) => { ff.on('close', c => c ? rej(new Error('ffmpeg exit ' + c)) : res()); });
  for (let i = 0; i < n; i++) {
    await page.evaluate((t) => window.setT(t), i / spec.fps);
    const buf = await page.screenshot({ type: 'png' });
    if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r));
  }
  ff.stdin.end();
  await done;
  await browser.close();
})().catch(e => { console.error(e); process.exit(1); });
