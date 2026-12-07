// Ambil screenshot halaman dashboard Streamlit lewat Chrome headless (CDP).
// Pakai: node tools/shot.mjs <spec.json> [port]
// spec: [{ "path": "riemann-simulator", "out": "gambar/09_riemann.png",
//          "actions": [ {"fill": "f(x) =", "value": "sin(x)"},
//                       {"click": "teks tombol"}, {"scroll": "chart"|"bottom"|"top"|400},
//                       {"wait": 1500} ] }]
import { spawn } from 'node:child_process';
import { readFileSync, writeFileSync, mkdtempSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';

const BASE = process.env.SHOT_BASE || 'https://pemkom-rahayuravita-202024001.risenx.my.id/';
const CHROME = 'C:/Program Files/Google/Chrome/Application/chrome.exe';
const W = 1536, H = 864;
const spec = JSON.parse(readFileSync(process.argv[2], 'utf8'));
const port = Number(process.argv[3] || 9300 + Math.floor(Math.random() * 500));
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));

const chrome = spawn(CHROME, [
  '--headless=new', `--remote-debugging-port=${port}`, `--window-size=${W},${H}`,
  `--user-data-dir=${mkdtempSync(join(tmpdir(), 'shot-'))}`, '--hide-scrollbars', 'about:blank',
], { stdio: 'ignore' });

let target;
for (let i = 0; i < 50 && !target; i++) {
  await sleep(200);
  try { target = (await (await fetch(`http://127.0.0.1:${port}/json`)).json()).find((t) => t.type === 'page'); } catch {}
}
const ws = new WebSocket(target.webSocketDebuggerUrl);
await new Promise((r) => ws.addEventListener('open', r));
let id = 0; const pending = new Map();
ws.addEventListener('message', (e) => {
  const m = JSON.parse(e.data);
  if (m.id && pending.has(m.id)) { pending.get(m.id)(m); pending.delete(m.id); }
});
const send = (method, params = {}) => new Promise((r) => { const i = ++id; pending.set(i, r); ws.send(JSON.stringify({ id: i, method, params })); });
const evaluate = async (expr) => (await send('Runtime.evaluate', { expression: expr, awaitPromise: true, returnByValue: true })).result?.result?.value;

async function settle() {
  // tunggu sampai Streamlit selesai menjalankan skrip dan tidak ada spinner
  for (let i = 0; i < 120; i++) {
    await sleep(500);
    const busy = await evaluate(`!!document.querySelector('[data-testid="stStatusWidget"] [data-testid="stStatusWidgetRunningIcon"], [data-testid="stSpinner"], [data-testid="stSkeleton"]') || !document.querySelector('[data-testid="stMainBlockContainer"]')`);
    if (!busy && i > 3) break;
  }
  await sleep(1200);
}

await send('Page.enable');
await send('Emulation.setDeviceMetricsOverride', { width: W, height: H, deviceScaleFactor: 1, mobile: false });
const results = [];
for (const s of spec) {
  try {
    await send('Page.navigate', { url: BASE + (s.path || '') });
    await sleep(1500); await settle();
    for (const a of s.actions || []) {
      if (a.fill) {
        const ok = await evaluate(`(() => {
          const lab = [...document.querySelectorAll('label')].find(l => l.innerText.trim() === ${JSON.stringify(a.fill)});
          const box = lab && (lab.closest('[data-testid="stTextInput"],[data-testid="stNumberInput"],[data-testid="stTextArea"]') || lab.parentElement);
          const el = box && box.querySelector('input,textarea');
          if (!el) return false;
          const proto = el.tagName === 'TEXTAREA' ? HTMLTextAreaElement.prototype : HTMLInputElement.prototype;
          Object.getOwnPropertyDescriptor(proto, 'value').set.call(el, ${JSON.stringify(String(a.value))});
          el.dispatchEvent(new Event('input', { bubbles: true }));
          el.focus(); el.dispatchEvent(new KeyboardEvent('keydown', { key: 'Enter', bubbles: true })); el.blur();
          return true; })()`);
        if (!ok) throw new Error('kotak tidak ditemukan: ' + a.fill);
        await settle();
      } else if (a.click) {
        const ok = await evaluate(`(() => { const b = [...document.querySelectorAll('button,label,[role="option"],a')].find(x => x.innerText.trim() === ${JSON.stringify(a.click)}); if (!b) return false; b.click(); return true; })()`);
        if (!ok) throw new Error('elemen tidak ditemukan: ' + a.click);
        await settle();
      } else if (a.scroll !== undefined) {
        await evaluate(`(() => {
          const m = document.querySelector('[data-testid="stMain"]') || document.scrollingElement;
          const v = ${JSON.stringify(a.scroll)};
          if (v === 'top') m.scrollTo(0, 0);
          else if (v === 'bottom') m.scrollTo(0, m.scrollHeight);
          else if (v === 'chart') { const c = document.querySelector('[data-testid="stImage"], [data-testid="stPlotlyChart"], [data-testid="stPyplot"], .stPlotlyChart'); if (c) c.scrollIntoView({ block: 'start' }); m.scrollBy(0, -80); }
          else m.scrollBy(0, Number(v));
        })()`);
        await sleep(1500);
      } else if (a.wait) await sleep(a.wait);
    }
    const shot = await send('Page.captureScreenshot', { format: 'png' });
    writeFileSync(s.out, Buffer.from(shot.result.data, 'base64'));
    results.push(`OK   ${s.out}`);
  } catch (e) { results.push(`FAIL ${s.out}: ${e.message}`); }
}
console.log(results.join('\n'));
ws.close(); chrome.kill();
process.exit(0);
