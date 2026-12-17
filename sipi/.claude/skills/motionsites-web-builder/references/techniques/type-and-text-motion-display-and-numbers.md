# Type & text motion — display-type and number implementations (techniques 11–13)

Full implementation code for techniques 11–13 of `type-and-text-motion.md`, which holds the what/when and premium parameters. Paste the shared easing tokens and `.sr-only` helper from that file first.

## 11. Giant display type as image

**Implementation**
```html
<!-- Ghost word behind a cut-out -->
<section class="ghost-stage">
  <div class="ghost-word" aria-hidden="true">FORM</div>
  <img class="ghost-subject" src="subject.png" alt="Product figure">
  <div class="ghost-ui"><!-- labels, arrows, CTA --></div>
</section>
<!-- Edge-to-edge wordmark -->
<div class="mega-wrap"><h1 class="mega" data-fit>Wordmark<sup class="mega__mark">*</sup></h1></div>
<!-- Ghost gradient watermark (inside a position:relative section) -->
<div class="ghost-mark" aria-hidden="true">Studio</div>
```
```css
.ghost-stage{position:relative;height:100vh;height:100dvh;overflow:hidden;background:var(--stage-bg,#F4845F)}
.ghost-word{position:absolute;left:0;right:0;top:18%;z-index:2;display:flex;justify-content:center;
  font:400 clamp(90px,28vw,380px)/1 Anton,Impact,'Arial Narrow',sans-serif;letter-spacing:-.02em;
  text-transform:uppercase;white-space:nowrap;color:#fff;pointer-events:none;user-select:none}
.ghost-subject{position:absolute;left:50%;bottom:0;height:92%;z-index:3;
  transform:translateX(-50%) scale(1.68);transform-origin:bottom center;object-fit:contain;object-position:bottom center}
.ghost-ui{position:relative;z-index:60}
@media (max-width:639px){.ghost-subject{height:60%;bottom:22%;transform:translateX(-50%) scale(1.25)}}

.mega-wrap{width:100%;overflow:hidden}
.mega{position:relative;display:inline-block;margin:0;white-space:nowrap;font-size:19vw;font-weight:500;line-height:.85;letter-spacing:-.07em;color:#E1E0CC}
.mega__mark{position:absolute;top:.65em;right:-.3em;font-size:.31em;line-height:1}

.ghost-mark{position:absolute;left:50%;top:calc(50% + 50px);translate:-50% -50%;z-index:0;margin:0;pointer-events:none;user-select:none;
  white-space:nowrap;text-transform:uppercase;letter-spacing:-4px;opacity:.1;
  font:400 clamp(120px,30vw,521px)/1 'Anton',Impact,sans-serif;
  background:radial-gradient(circle,rgba(142,127,148,0) 0%,#8E7F94 70%);
  -webkit-background-clip:text;background-clip:text;color:transparent;-webkit-text-fill-color:transparent}
```
```js
// Exact fit-to-width: the element must be display:inline-block; white-space:nowrap
function fitToWidth(el) {
  let lastW = 0;
  const fit = () => {
    const w = el.parentElement.clientWidth;
    if (!w || w === lastW) return;
    lastW = w;
    el.style.fontSize = '100px';
    el.style.fontSize = (100 * w / el.getBoundingClientRect().width).toFixed(2) + 'px';
  };
  new ResizeObserver(fit).observe(el.parentElement);
  if (document.fonts) document.fonts.ready.then(() => { lastW = 0; fit(); });
}
document.querySelectorAll('[data-fit]').forEach(fitToWidth);
```
Scattered words:
```html
<section class="scatter">
  <video class="scatter__bg" src="VIDEO_URL.mp4" autoplay muted loop playsinline aria-hidden="true"></video>
  <h1><span class="scatter__w scatter__w--1">first</span> <span class="scatter__w scatter__w--2">second</span> <span class="scatter__w scatter__w--3">third</span></h1>
  <p class="scatter__note">A two-line supporting sentence tucked into the gap.</p>
  <div class="scatter__stat" style="right:96px;top:14%;text-align:right">
    <div class="scatter__stat-row" style="justify-content:flex-end"><span class="scatter__rule" style="rotate:20deg"></span><span class="scatter__stat-num">+65k</span></div>
    <div class="scatter__label">customers</div>
  </div>
</section>
```
```css
.scatter{position:relative;height:100vh;height:100dvh;overflow:hidden;background:#000;color:#fff}
.scatter__bg{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.scatter h1{margin:0;font:inherit}
.scatter__w{position:absolute;margin:0;font-size:14vw;font-weight:500;line-height:.95;letter-spacing:-.04em}
.scatter__w--1{left:16px;top:18%}.scatter__w--2{right:16px;top:38%}.scatter__w--3{left:18%;top:58%}
.scatter__note{position:absolute;left:24px;top:46%;max-width:240px;font-size:15px;line-height:1.375;color:rgba(255,255,255,.9)}
.scatter__stat{position:absolute}
.scatter__stat-row{display:flex;align-items:center;gap:12px}
.scatter__stat-num{font-size:clamp(36px,4vw,48px);font-weight:500;letter-spacing:-.025em}
.scatter__rule{display:none;width:96px;height:1px;background:rgba(255,255,255,.4)}
.scatter__label{margin-top:4px;font-size:14px;color:rgba(255,255,255,.7)}
@media (min-width:768px){.scatter__w{font-size:13vw}.scatter__w--1{left:40px}.scatter__w--2{right:40px}.scatter__w--3{left:28%}.scatter__rule{display:block}}
```

---


## 12. Geometric SVG wordmark assembly

**Implementation**
```html
<h1 class="wm" aria-label="NH"><!-- set aria-label to the real word -->
  <svg viewBox="0 0 494 100" aria-hidden="true" focusable="false">
    <g>                                     <!-- N -->
      <polygon style="--i:0" points="0,0 14,0 14,100 0,100"/>
      <polygon style="--i:1" points="200,0 214,0 214,100 200,100"/>
      <polygon style="--i:2" points="0,0 33,0 214,100 181,100"/>
    </g>
    <g transform="translate(280,0)">        <!-- H -->
      <polygon style="--i:3" points="0,0 14,0 14,100 0,100"/>
      <polygon style="--i:4" points="200,0 214,0 214,100 200,100"/>
      <polygon style="--i:5" points="14,43 200,43 200,57 14,57"/>
    </g>
  </svg>
</h1>
```
```css
.wm{margin:0}
.wm svg{display:block;width:100%;height:auto;fill:#111;overflow:hidden;animation:wm-settle 1.4s var(--ease-out-expo) both}
.wm polygon{animation:wm-block 1.2s var(--ease-out-expo) both;animation-delay:calc(100ms + var(--i) * 60ms)}
@keyframes wm-block{from{transform:translateY(120px);opacity:0}}
@keyframes wm-settle{from{transform:scale(1.03)}to{transform:scale(1)}}
@media (prefers-reduced-motion:reduce){.wm svg,.wm polygon{animation:none}}
```
---


## 13. Count-up statistics & counter preloader

**Implementation**
```html
<div class="stats-grid" data-count-group>
  <div class="stat"><span class="stat-val" data-count="120" data-suffix="ms">120ms</span><span class="stat-label">Response time</span></div>
  <div class="stat"><span class="stat-val" data-count="99.99" data-decimals="2" data-suffix="%">99.99%</span><span class="stat-label">Uptime</span></div>
  <div class="stat"><span class="stat-val" data-count="2.4" data-decimals="1" data-suffix="M">2.4M</span><span class="stat-label">Active users</span></div>
</div>
```
```css
.stats-grid{display:grid;grid-template-columns:repeat(3,1fr);gap:24px;max-width:920px;margin:0 auto;text-align:center}
.stat{display:flex;flex-direction:column;align-items:center;gap:6px}
.stat-val{font-size:clamp(18px,2.2vw,26px);letter-spacing:-.025em;color:#fff;font-variant-numeric:tabular-nums}
.stat-label{font-size:clamp(11px,1.2vw,12.5px);color:#8e8e8e}
.stat-big{font-size:clamp(48px,10vw,96px);font-weight:300;letter-spacing:-.04em;line-height:1;font-variant-numeric:tabular-nums}
@media (max-width:720px){.stats-grid{grid-template-columns:repeat(2,1fr)}}
```
```js
function countUp(el, { duration = 2000, delay = 0 } = {}) {
  const to = parseFloat(el.dataset.count), dec = +(el.dataset.decimals || 0);
  const nf = new Intl.NumberFormat('en-US', { minimumFractionDigits: dec, maximumFractionDigits: dec });
  const fmt = (v) => (el.dataset.prefix || '') + nf.format(v) + (el.dataset.suffix || '');
  if (matchMedia('(prefers-reduced-motion: reduce)').matches) { el.textContent = fmt(to); return; }
  el.textContent = fmt(0);
  setTimeout(() => {
    const t0 = performance.now();
    requestAnimationFrame(function f(now) {
      const t = Math.min(1, (now - t0) / duration);
      el.textContent = fmt(to * (1 - Math.pow(1 - t, 3)));
      if (t < 1) requestAnimationFrame(f);
    });
  }, delay);
}
const countIO = new IntersectionObserver((entries) => entries.forEach((e) => {
  if (!e.isIntersecting) return;
  countIO.unobserve(e.target);
  if (e.target.hasAttribute('data-count-group')) {
    e.target.querySelectorAll('[data-count]').forEach((el, i) => countUp(el, { duration: 1500 + i * 80, delay: 480 + i * 90 }));
  } else countUp(e.target);
}), { threshold: 0.25 });
document.querySelectorAll('[data-count-group], [data-count]:not([data-count-group] [data-count])').forEach((el) => countIO.observe(el));
```
Counter preloader:
```html
<div class="loader" role="status" aria-label="Loading">
  <span class="loader__eyebrow">Portfolio</span>
  <span class="loader__word">Design</span>
  <span class="loader__count">000</span>
  <div class="loader__bar"><i></i></div>
</div>
```
```css
.loader{position:fixed;inset:0;z-index:9999;background:#0a0a0a;color:#f5f5f5;transition:opacity .6s ease,visibility .6s}
.loader.is-done{opacity:0;visibility:hidden}
.loader__eyebrow{position:absolute;top:32px;left:32px;font-size:12px;letter-spacing:.3em;text-transform:uppercase;color:#888}
.loader__word{position:absolute;inset:0;display:grid;place-items:center;opacity:.8;font:italic 400 clamp(2.25rem,6vw,4.5rem)/1 'Instrument Serif',serif}
.loader__count{position:absolute;right:32px;bottom:40px;font:400 clamp(3.75rem,10vw,8rem)/1 'Instrument Serif',serif;font-variant-numeric:tabular-nums}
.loader__bar{position:absolute;left:0;right:0;bottom:0;height:3px;background:rgba(31,31,31,.5)}
.loader__bar i{display:block;height:100%;transform-origin:left;transform:scaleX(0);
  background:linear-gradient(90deg,#89AACC,#4E85BF);box-shadow:0 0 8px rgba(137,170,204,.35)}
```
```js
function swapWord(el, text) {                         // exit up, enter from below
  const out = el.animate([{ opacity: 1, transform: 'translateY(0)' }, { opacity: 0, transform: 'translateY(-20px)' }],
    { duration: 250, easing: 'ease-in', fill: 'forwards' });
  out.onfinish = () => {
    el.textContent = text; out.cancel();
    el.animate([{ opacity: 0, transform: 'translateY(20px)' }, { opacity: 1, transform: 'translateY(0)' }],
      { duration: 350, easing: 'cubic-bezier(.16,1,.3,1)' });
  };
}
function runLoader(onDone, { duration = 2700, words = ['Design', 'Create', 'Inspire'], every = 900 } = {}) {
  const el = document.querySelector('.loader');
  const count = el.querySelector('.loader__count'), bar = el.querySelector('.loader__bar i'), word = el.querySelector('.loader__word');
  const finish = () => { el.classList.add('is-done'); onDone && onDone(); setTimeout(() => el.remove(), 700); };
  let seen = false;
  try { seen = sessionStorage.getItem('intro-seen') === '1'; sessionStorage.setItem('intro-seen', '1'); } catch {}
  if (seen || matchMedia('(prefers-reduced-motion: reduce)').matches) return finish();
  let w = 0;
  const wid = setInterval(() => { w = (w + 1) % words.length; swapWord(word, words[w]); }, every);
  const t0 = performance.now();
  requestAnimationFrame(function f(now) {
    const p = Math.min(1, (now - t0) / duration);
    count.textContent = String(Math.round(p * 100)).padStart(3, '0');
    bar.style.transform = `scaleX(${p})`;
    if (p < 1) requestAnimationFrame(f);
    else { clearInterval(wid); setTimeout(finish, 400); }
  });
}
runLoader(() => document.documentElement.classList.add('hero-go'));   // start the hero entrance from here
```
