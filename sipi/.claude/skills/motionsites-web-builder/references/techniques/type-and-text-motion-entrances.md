# Type & text motion — entrance implementations (techniques 1–4)

Full implementation code for techniques 1–4 of `type-and-text-motion.md`, which holds the what/when and premium parameters. Paste the shared easing tokens and `.sr-only` helper from that file first.

## 1. Staggered blur-rise load choreography (+ settle-zoom media)

**Implementation**
```css
@keyframes blurRise{from{opacity:0;transform:translateY(var(--rise,28px));filter:blur(var(--blur,12px))}to{opacity:1;transform:none;filter:blur(0)}}
@keyframes fadeRise{from{opacity:0;transform:translateY(var(--rise,20px))}to{opacity:1;transform:none}}
@keyframes fadeDown{from{opacity:0;transform:translateY(-16px)}to{opacity:1;transform:none}}
@keyframes settleZoom{from{transform:scale(var(--zoom-from,1.12))}to{transform:scale(1)}}
.in-blur{animation:blurRise var(--dur,1.1s) var(--ease-out-expo) var(--d,0ms) both}
.in-fade{animation:fadeRise var(--dur,1s) var(--ease-out-expo) var(--d,0ms) both}
.in-down{animation:fadeDown .8s var(--ease-out-expo) var(--d,0ms) both}
.in-zoom{animation:settleZoom 1.8s var(--ease-out-expo) both}
@media (prefers-reduced-motion:reduce){.in-blur,.in-fade,.in-down,.in-zoom{animation:none}}
```
```html
<header class="in-down">…</header>
<div class="hero__bg in-zoom" style="background-image:url(hero.jpg)"></div>
<h1>
  <span class="in-blur" style="display:block;--d:250ms">First line</span>
  <span class="in-blur" style="display:block;--d:420ms">second line</span>
</h1>
<p class="in-fade" style="--d:700ms">Supporting copy…</p>
<a class="btn in-fade" style="--d:850ms" href="#">Primary action</a>
```
Fonts gate:
```css
.in-blur,.in-fade{animation-play-state:paused}
.fonts-ready .in-blur,.fonts-ready .in-fade{animation-play-state:running}
```
```js
document.fonts.ready.then(() => document.documentElement.classList.add('fonts-ready'));
setTimeout(() => document.documentElement.classList.add('fonts-ready'), 1500);   // never wait forever
```

**Framer Motion variant**
```tsx
const rise = (delay = 0) => ({
  initial: { opacity: 0, y: 28, filter: 'blur(12px)' },
  animate: { opacity: 1, y: 0, filter: 'blur(0px)' },
  transition: { duration: 1.1, delay, ease: [0.16, 1, 0.3, 1] },
});
<motion.h1 {...rise(0.25)}>…</motion.h1>
// lists: variants with custom index -> delay: i * 0.12
```
**GSAP variant:** `gsap.timeline({defaults:{ease:'power3.out'}}).from('.name',{opacity:0,y:50,duration:1.2,delay:.1}).from('.blur-in',{opacity:0,y:20,filter:'blur(10px)',duration:1,stagger:.1},.3)`.

---


## 2. Fail-safe entrance system with a motion vocabulary

**Implementation**
```css
.appear{animation-duration:1.05s;animation-fill-mode:both;animation-timing-function:cubic-bezier(.16,1,.3,1);animation-delay:var(--d,.08s)}
.appear--scale{animation-name:in-scale}
.appear--soft {animation-name:in-soft}
.appear--mask {animation-name:in-mask}
.appear--pop  {animation-name:in-pop}
.appear--btn  {animation-name:in-btn}
.appear--side {animation-name:in-side}
.appear--stat {animation-name:in-stat}
.appear.is-in{animation:none;opacity:1;transform:none;clip-path:none;filter:none}
@keyframes in-scale{from{opacity:0;transform:scale(.84)}}
@keyframes in-soft {from{opacity:0;transform:translateY(14px)}}
@keyframes in-mask {from{opacity:0;transform:translateY(40%)}}
@keyframes in-pop  {0%{opacity:0;transform:scale(.9)}70%{opacity:1;transform:scale(1.03)}100%{opacity:1;transform:scale(1)}}
@keyframes in-btn  {from{opacity:0;transform:translateY(18px) scale(.94)}}
@keyframes in-side {from{opacity:0;transform:translateX(22px)}}
@keyframes in-stat {from{opacity:0;transform:translateY(20px)}}
@keyframes in-star {0%{transform:scale(.2) rotate(-50deg)}65%{transform:scale(1.2) rotate(8deg)}100%{transform:none}}
@keyframes in-em   {from{opacity:.35;filter:blur(4px)}}
.headline-line{display:block;overflow:hidden;padding:.06em .15em .14em}  /* room for descenders/italics */
.badge-star{animation:in-star .9s cubic-bezier(.16,1,.3,1) .28s both}
h1 em{animation:in-em 1.2s cubic-bezier(.16,1,.3,1) .72s both}
@media (prefers-reduced-motion:reduce){
  .appear,.badge-star,h1 em{animation:none!important;opacity:1;transform:none;clip-path:none;filter:none}
}
```
```html
<a class="logo appear appear--scale" style="--d:.08s">…</a>
<span class="badge appear appear--pop" style="--d:.22s"><svg class="badge-star">…</svg>Label</span>
<h1>
  <span class="headline-line appear appear--mask" style="--d:.42s">First line with <em>accent</em></span>
  <span class="headline-line appear appear--mask" style="--d:.62s">second line.</span>
</h1>
<p class="lede appear appear--soft" style="--d:.82s;animation-duration:1.25s">…</p>
<a class="btn appear appear--btn" style="--d:.96s">Primary</a>
<a class="btn appear appear--side" style="--d:1.10s">Secondary</a>
```
```js
const appearEls = document.querySelectorAll('.appear');
appearEls.forEach((el) => el.addEventListener('animationend', (e) => {
  if (e.target === el) el.classList.add('is-in');     // ignore bubbling from children (e.g. <em>)
}));
requestAnimationFrame(() => requestAnimationFrame(() => {
  const running = [...appearEls].some((el) =>
    (el.getAnimations ? el.getAnimations() : []).some((a) => a.playState === 'running' || a.playState === 'finished'));
  if (!running) appearEls.forEach((el) => el.classList.add('is-in'));
}));
```

---


## 3. Word-by-word blur-in headline

**Implementation**
```html
<h1 class="blur-text">Words that arrive one breath at a time</h1>
```
```css
.blur-text{display:flex;flex-wrap:wrap;justify-content:center;row-gap:.1em;
  font:italic 400 clamp(56px,7vw,88px)/.8 'Instrument Serif',serif;letter-spacing:-.045em;color:#fff}
.bt-word{display:inline-block;margin-right:.28em;opacity:0;filter:blur(10px);transform:translateY(50px);will-change:transform,filter,opacity}
.bt-word:last-child{margin-right:0}
.blur-text.is-in .bt-word{animation:bt-in .7s ease-out both;animation-delay:calc(var(--i) * var(--stagger,100ms) + var(--base,0ms))}
@keyframes bt-in{
  0%  {filter:blur(10px);opacity:0;transform:translateY(50px)}
  50% {filter:blur(5px); opacity:.5;transform:translateY(-5px)}
  100%{filter:blur(0);   opacity:1;transform:translateY(0)}
}
@media (prefers-reduced-motion:reduce){.bt-word{opacity:1;filter:none;transform:none}.blur-text.is-in .bt-word{animation:none}}
```
```js
function blurText(el, { stagger = 100, base = 0, threshold = 0.1 } = {}) {
  const words = el.textContent.trim().split(/\s+/);
  el.textContent = '';
  words.forEach((w, i) => {
    const s = document.createElement('span');
    s.className = 'bt-word'; s.textContent = w; s.style.setProperty('--i', i);
    el.append(s);
    if (i < words.length - 1) el.append(' ');   // real spaces keep copy/paste and screen readers right
  });
  el.style.setProperty('--stagger', `${stagger}ms`);
  el.style.setProperty('--base', `${base}ms`);
  const io = new IntersectionObserver(([entry]) => {
    if (entry.isIntersecting) { el.classList.add('is-in'); io.disconnect(); }
  }, { threshold });
  io.observe(el);
}
document.querySelectorAll('.blur-text').forEach((el) => blurText(el));
```
**Framer Motion variant**
```tsx
{words.map((w, i) => (
  <motion.span key={i} style={{ display: 'inline-block', marginRight: '0.28em' }}
    initial={{ filter: 'blur(10px)', opacity: 0, y: 50 }}
    animate={inView ? { filter: ['blur(10px)', 'blur(5px)', 'blur(0px)'], opacity: [0, 0.5, 1], y: [50, -5, 0] } : undefined}
    transition={{ duration: 0.7, times: [0, 0.5, 1], ease: 'easeOut', delay: i * 0.1 }}>{w}</motion.span>
))}
```

---


## 4. Split-text headline entrances

**Implementation (hand-written masked lines, CSS only)**
```html
<h1 class="mask-lines">
  <span class="ml"><span style="--i:0">Make</span></span>
  <span class="ml"><span style="--i:1">Things</span></span>
  <span class="ml"><span style="--i:2">Last</span></span>
</h1>
```
```css
.mask-lines{margin:0;font:600 clamp(2rem,9vw,9rem)/.88 Inter,sans-serif;text-transform:uppercase;text-align:right;letter-spacing:-.02em}
.ml{display:block;overflow:hidden;padding:.06em .15em .14em;margin:-.06em -.15em -.14em}
.ml>span{display:block;animation:ml-up .7s cubic-bezier(.22,1,.36,1) both;animation-delay:calc(.4s + var(--i) * .14s)}
@keyframes ml-up{from{transform:translateY(110%)}}
@media (prefers-reduced-motion:reduce){.ml>span{animation:none}}
```

**Implementation (automatic splitter)**
```js
// modes: 'words' (masked pull-up) | 'chars' (lateral cascade) | 'plain' (bare word spans) | 'plain-chars'
function splitText(root, mode = 'words') {
  if (root.dataset.splitDone) return;
  root.dataset.splitDone = '1';
  // Word spans read fine in screen readers. Letter spans can be spelled out, so in char modes
  // the split copy is aria-hidden and one clean visually-hidden copy is added.
  const charMode = mode === 'chars' || mode === 'plain-chars';
  const plain = (root.innerText || root.textContent).replace(/\s+/g, ' ').trim();
  let i = 0;
  const span = (cls, text) => { const s = document.createElement('span'); s.className = cls; if (text != null) s.textContent = text; return s; };
  const walk = (node) => [...node.childNodes].forEach((n) => {
    if (n.nodeType === Node.ELEMENT_NODE) return walk(n);       // keeps <em>, <strong>, <br>
    if (n.nodeType !== Node.TEXT_NODE) return;
    const frag = document.createDocumentFragment();
    n.textContent.split(/(\s+)/).forEach((part) => {
      if (!part) return;
      if (/^\s+$/.test(part)) { frag.append(' '); return; }
      if (charMode) {
        const w = span(mode === 'chars' ? 'sc-w' : 'sp-w');
        w.setAttribute('aria-hidden', 'true');
        for (const ch of part) { const c = span(mode === 'chars' ? 'sc-c' : 'sp', ch); c.style.setProperty('--i', i++); w.append(c); }
        frag.append(w);
      } else if (mode === 'plain') {
        const w = span('sp', part); w.style.setProperty('--i', i++); frag.append(w);
      } else {
        const o = span('sw-o'), inner = span('sw-i', part);
        inner.style.setProperty('--i', i++); o.append(inner); frag.append(o);
      }
    });
    n.replaceWith(frag);
  });
  walk(root);
  if (charMode) root.prepend(span('sr-only', plain));
  return i;   // number of pieces
}
// Hero (on load): split, then add .is-in after the first paint.
document.querySelectorAll('[data-split-text]').forEach((el) => {
  splitText(el, el.dataset.splitText);
  requestAnimationFrame(() => requestAnimationFrame(() => el.classList.add('is-in')));
});
// Below the fold: add .is-in from an IntersectionObserver instead (scroll.md, technique 1).
```
```css
/* masked word pull-up */
.sw-o{display:inline-block;overflow:hidden;vertical-align:top;padding:0 .06em .14em;margin:0 -.06em -.14em}
.sw-i{display:inline-block;transform:translateY(110%);transition:transform var(--dur,1.2s) var(--ease-out-expo);
  transition-delay:calc(var(--start,0ms) + var(--i) * var(--step,60ms))}
.is-in .sw-i{transform:none}
/* soft word rise (no mask) */
.split-soft .sw-o{overflow:visible}
.split-soft .sw-i{transform:translateY(20px);opacity:0;transition-property:transform,opacity;--dur:.8s;--step:80ms}
.split-soft.is-in .sw-i{transform:none;opacity:1}
/* per-character lateral cascade */
.sc-w{display:inline-block;white-space:nowrap}
.sc-c{display:inline-block;opacity:0;transform:translateX(-18px);transition:opacity .5s ease-out,transform .5s ease-out;
  transition-delay:calc(var(--start,200ms) + var(--i) * 30ms)}
.is-in .sc-c{opacity:1;transform:none}
.sp-w{display:inline-block;white-space:nowrap}
@media (prefers-reduced-motion:reduce){.sw-i,.sc-c{transition:none!important;transform:none!important;opacity:1!important}}
```
```html
<h1 data-split-text="words" style="font-size:clamp(4rem,20vw,18rem);line-height:.85;letter-spacing:-.07em">Wordmark</h1>
<h2 data-split-text="words" class="split-soft">I make <em>quiet, cinematic</em> work.</h2>
<h1 data-split-text="chars">Shaping tomorrow<br>with vision and action.</h1>
```

**Framer Motion variant:** `<span className="block overflow-hidden"><motion.span className="block" initial={{ y: '110%' }} animate={{ y: 0 }} transition={{ delay: 0.4 + i * 0.14, duration: 0.7, ease: [0.22, 1, 0.36, 1] }} /></span>`; for soft words use `initial={{y:20,opacity:0}}` with `useInView(ref,{once:true})` and `delay: i*0.08`.
