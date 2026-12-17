# Type & text motion — headline-effect implementations (techniques 5–10)

Full implementation code for techniques 5–10 of `type-and-text-motion.md`, which holds the what/when and premium parameters. Paste the shared easing tokens and `.sr-only` helper from that file first. Technique 10 also needs `splitText()` from technique 4 in `type-and-text-motion-entrances.md`.

## 5. Serif-italic accent words inside a headline

**Implementation**
```html
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Instrument+Serif:ital@0;1&display=swap" rel="stylesheet">
<h1 class="mixed">Ship <em>calmer software</em><br>in half the time.</h1>
```
```css
.mixed{font:500 clamp(36px,4.4vw,76px)/1.12 Inter,system-ui,sans-serif;letter-spacing:-.045em;color:#fff;text-align:center}
.mixed em{font-family:'Instrument Serif',Georgia,serif;font-style:italic;font-weight:400;font-size:1.08em;
  letter-spacing:-.03em;color:#9a9a9a;animation:em-sharpen 1.2s cubic-bezier(.16,1,.3,1) .72s both}
@keyframes em-sharpen{from{opacity:.35;filter:blur(4px)}}
@media (prefers-reduced-motion:reduce){.mixed em{animation:none}}
```

---


## 6. Gradient-clipped text: static metallic and animated shine sweep

**Implementation**
```css
.text-metal{background:linear-gradient(180deg,#646973 0%,#BBCCD7 100%);
  -webkit-background-clip:text;background-clip:text;-webkit-text-fill-color:transparent;color:transparent}
.text-shine{background-image:linear-gradient(to right,#091020 0%,#0B2551 12.5%,#A4F4FD 32.5%,#00d2ff 50%,#0B2551 67.5%,#091020 87.5%,#091020 100%);
  background-size:200% auto;-webkit-background-clip:text;background-clip:text;-webkit-text-fill-color:transparent;color:transparent;
  animation:shine 6s linear infinite}
@keyframes shine{from{background-position:-200% center}to{background-position:200% center}}
@media (prefers-reduced-motion:reduce){.text-shine{animation:none;background-position:30% center}}
```
```html
<h1 style="font:600 clamp(40px,7vw,72px)/.9 Inter,sans-serif;letter-spacing:-.025em">Your workflow.<br><span class="text-shine">Reimagined</span></h1>
```
---


## 7. Scramble / decode text (entrance + hover)

**Implementation**
```js
const GLYPHS = 'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789!@#$%^&*()_+~|}{[]:;?><';
const randGlyph = () => GLYPHS[(Math.random() * GLYPHS.length) | 0];

function scrambleIn(el, { delay = 0, speed = 0.5, lookahead = 3, tick = 25 } = {}) {
  const text = el.textContent;
  const sr = document.createElement('span'); sr.className = 'sr-only'; sr.textContent = text;
  el.after(sr); el.setAttribute('aria-hidden', 'true');
  if (matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  el.textContent = ' ';
  setTimeout(() => {
    let pos = 0;
    const id = setInterval(() => {
      pos += speed;
      const shown = Math.floor(pos);
      let out = '';
      for (let i = 0; i < text.length; i++) {
        if (i >= shown + lookahead) break;
        out += text[i] === ' ' ? ' ' : i < shown ? text[i] : randGlyph();
      }
      el.textContent = out || ' ';
      if (shown >= text.length) { clearInterval(id); el.textContent = text; }
    }, tick);
  }, delay);
}
function scrambleOnHover(el, { framesPerChar = 4, tick = 25 } = {}) {
  if (matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  const text = el.textContent; let id = 0;
  el.addEventListener('mouseenter', () => {
    let frame = 0; clearInterval(id);
    id = setInterval(() => {
      const revealed = Math.floor(frame / framesPerChar);
      el.textContent = [...text].map((c, i) => (c === ' ' ? ' ' : i < revealed ? c : randGlyph())).join('');
      if (revealed >= text.length) { clearInterval(id); el.textContent = text; }
      frame++;
    }, tick);
  });
  el.addEventListener('mouseleave', () => { clearInterval(id); el.textContent = text; });
}
document.querySelectorAll('[data-scramble]').forEach((el) => scrambleIn(el, { delay: +(el.dataset.delay || 0) }));
document.querySelectorAll('[data-scramble-hover]').forEach((el) => scrambleOnHover(el));
```
```html
<h1 class="mono"><span data-scramble data-delay="200">Line one</span><br><span data-scramble data-delay="500">Line two</span></h1>
<a href="#about"><span data-scramble-hover>About</span></a>
```
---


## 8. Typewriter (zero-reflow caret, two-tone, depth-of-field lead-in)

**Implementation**
```html
<div class="persona">
  <p class="voice" aria-hidden="true">Hi, I'm the studio's assistant,<br>here to point you the right way</p>
  <p class="tw" data-text="Good to see you. What are we making today?" data-split="17"></p>
  <div class="replies">
    <button class="reply">Start a project</button>
    <button class="reply">See open roles</button>
    <button class="reply reply--outline" data-copy="hello@example.com">Reach us: <u>hello@example.com</u></button>
  </div>
</div>
```
```css
.persona{max-width:36rem;color:#fff}
.voice,.tw{font-size:clamp(18px,4vw,26px);line-height:1.33;font-weight:400;margin:0 0 24px}
.voice{filter:blur(4px);user-select:none;pointer-events:none}
.tw{white-space:pre-wrap}
.tw__a{color:inherit}
.tw__b{color:var(--tw-b,rgb(255 255 255/.55))}     /* second tone */
.tw__rest{color:transparent}
.tw__caret{display:inline-block;width:2px;height:1.1em;margin-right:-2px;vertical-align:-.15em;
  background:var(--accent,currentColor);animation:tw-blink 1s step-end infinite}
.tw.is-done .tw__caret{display:none}
@keyframes tw-blink{0%,100%{opacity:1}50%{opacity:0}}
.replies{display:flex;flex-wrap:wrap;row-gap:4px;opacity:0;transform:translateY(8px);transition:opacity .4s ease,transform .4s ease}
.replies.is-in{opacity:1;transform:none}
.reply{display:inline-flex;align-items:center;gap:10px;white-space:nowrap;border-radius:999px;cursor:pointer;
  background:#fff;color:#000;border:1px solid rgba(0,0,0,.1);font-size:clamp(13px,1.2vw,15px);
  padding:.3em 1.25em;margin:0 .2em .4em;transition:background-color .2s,color .2s}
.reply:hover{background:#000;color:#fff}
.reply--outline{background:transparent;color:#fff;border-color:#fff}
.reply--outline:hover{background:#fff;color:#000}
@media (prefers-reduced-motion:reduce){.tw__caret{animation:none}}
```
```js
function typewriter(el, { speed = 36, startDelay = 500, onDone } = {}) {
  const text = el.dataset.text.replace(/\\n/g, '\n');
  const split = el.dataset.split ? +el.dataset.split : text.length;   // chars before split use tone A
  const sr = document.createElement('span'); sr.className = 'sr-only'; sr.textContent = text;
  const vis = document.createElement('span'); vis.setAttribute('aria-hidden', 'true');
  vis.innerHTML = '<span class="tw__a"></span><span class="tw__b"></span><span class="tw__caret"></span><span class="tw__rest"></span>';
  el.replaceChildren(sr, vis);
  const [a, b, , rest] = vis.children;
  const paint = (n) => {
    const k = Math.min(n, split);
    a.textContent = text.slice(0, k);
    b.textContent = text.slice(k, n);
    rest.textContent = text.slice(n);
  };
  const finish = () => { el.classList.add('is-done'); onDone && onDone(); };
  if (matchMedia('(prefers-reduced-motion: reduce)').matches) { paint(text.length); return finish(); }
  paint(0);
  setTimeout(() => {
    let n = 0;
    const id = setInterval(() => { paint(++n); if (n >= text.length) { clearInterval(id); finish(); } }, speed);
  }, startDelay);
}
typewriter(document.querySelector('.tw'));
setTimeout(() => document.querySelector('.replies').classList.add('is-in'), 400);
// or: typewriter(el, { onDone: () => setTimeout(() => cta.classList.add('is-in'), 200) });
document.querySelectorAll('[data-copy]').forEach((b) => b.addEventListener('click', async () => {
  try { await navigator.clipboard.writeText(b.dataset.copy); b.dataset.state = 'copied'; } catch {}   // https or localhost only
}));
```

**React variant:** a `useTypewriter(text, speed = 36, startDelay = 500)` hook returning `{ count, done }` (a `setTimeout` that starts a `setInterval`, both cleared on unmount), rendered with the same three spans: `text.slice(0,count)`, caret, and `text.slice(count)` in transparent.

---


## 9. Rotating word slot (zero-reflow)

**Implementation**
```html
<p class="role-line">A <span class="rotator" data-interval="2000" aria-hidden="true">
  <span class="is-active">designer</span><span>developer</span><span>founder</span><span>writer</span>
</span><span class="sr-only">designer, developer, founder and writer</span> based somewhere nice.</p>
```
```css
.rotator{display:inline-grid;vertical-align:bottom;font-family:'Instrument Serif',serif;font-style:italic}
.rotator>span{grid-area:1/1;justify-self:center;opacity:0;transform:translateY(8px);transition:opacity .4s ease-out,transform .4s ease-out}
.rotator>span.is-active{opacity:1;transform:none}
.rotator>span.is-leaving{opacity:0;transform:translateY(-8px)}
```
```js
document.querySelectorAll('.rotator').forEach((r) => {
  if (matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  const items = [...r.children];
  let i = Math.max(0, items.findIndex((s) => s.classList.contains('is-active')));
  setInterval(() => {
    const prev = items[i];
    prev.classList.replace('is-active', 'is-leaving');
    setTimeout(() => prev.classList.remove('is-leaving'), 400);
    i = (i + 1) % items.length;
    items[i].classList.add('is-active');
  }, +r.dataset.interval || 2000);
});
```
---


## 10. Scroll-linked word/char opacity reveal

**Implementation**
```html
<p class="scroll-reveal">We're building a place where <span class="hl">depth</span> meets
<span class="hl">clarity</span>, and every word arrives as you get to it.</p>
```
```css
.scroll-reveal{font-size:clamp(1.5rem,4vw,3rem);font-weight:500;letter-spacing:-1px;line-height:1.2;color:hsl(210 17% 82%)}
.scroll-reveal .hl{color:#fff}
.scroll-reveal .sp{opacity:.15}
```
```js
function scrollReveal(el, { mode = 'plain', from = 0.15, start = 0.8, end = 0.2, before = 0.1, after = 0.05 } = {}) {
  splitText(el, mode);
  const pieces = [...el.querySelectorAll('.sp')], N = pieces.length;
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  let last = -1, ticking = false;
  const update = () => {
    ticking = false;
    const r = el.getBoundingClientRect(), vh = innerHeight;
    const p = reduce ? 1 : Math.min(1, Math.max(0, (start * vh - r.top) / ((start - end) * vh + r.height)));
    if (Math.abs(p - last) < 0.0005) return;
    last = p;
    pieces.forEach((s, i) => {
      const a = i / N - before, b = i / N + after;
      const t = Math.min(1, Math.max(0, (p - a) / (b - a)));
      s.style.opacity = (from + (1 - from) * t).toFixed(3);
    });
  };
  addEventListener('scroll', () => { if (!ticking) { ticking = true; requestAnimationFrame(update); } }, { passive: true });
  addEventListener('resize', update);
  update();
}
document.querySelectorAll('.scroll-reveal').forEach((el) => scrollReveal(el));
// characters: scrollReveal(el, { mode: 'plain-chars', from: 0.2, before: 0, after: 1 / el.textContent.length })
```

**Framer Motion variant:** `const {scrollYProgress} = useScroll({target: ref, offset: ['start 0.8','end 0.2']})`; per piece `const o = useTransform(scrollYProgress, [i/N - 0.1, i/N + 0.05], [0.15, 1])` on a `motion.span`.
