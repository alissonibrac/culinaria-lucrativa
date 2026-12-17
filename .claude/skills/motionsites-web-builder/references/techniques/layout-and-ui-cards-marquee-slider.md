# Layout & UI detail — snap rail, marquee, looping slider (techniques 9–11)

Full parameters and copy-paste implementation for the desktop grid to mobile scroll-snap rail, seamless infinite marquee, and infinite looping card slider. Summary and selection guidance: layout-and-ui.md.

**Conventions.** Single-file, no build step, dark page unless stated. Shared tokens (paste once):
```css
:root{
  --ease-out-expo:cubic-bezier(.16,1,.3,1);
  --ease-out-quint:cubic-bezier(.22,1,.36,1);
  --ease-material:cubic-bezier(.4,0,.2,1);
  --ease-sheet:cubic-bezier(.32,.72,0,1);   /* iOS-like bottom sheets */
}
```
`.liquid-glass` / `.liquid-glass--strong` refer to the material in surfaces-and-buttons.md, technique 1.

---

## 9. Desktop grid that becomes a mobile scroll-snap rail

**What / when:** Three to four large cards (pricing, plans, features) form a grid on desktop and a native, swipeable, snapping rail on tablet and phone. Beats stacking three 580 px-tall cards. Pairs with dark glass cards that lift on hover.

**Premium parameters**
- Desktop: 3 columns, 24 px gap, `max-width 1100px`.
- ≤1024 px: `display:flex; overflow-x:auto; scroll-snap-type:x mandatory`, cards `flex: 0 0 min(320px, 82vw)`, `scroll-snap-align:center`, 16 px gap. The rail bleeds to the screen edges (negative inline margin equal to the gutter, plus `scroll-padding-inline`). Scrollbar hidden.
- Cards: `linear-gradient(135deg, rgba(0,0,0,.7), rgba(0,0,0,.4))` + `blur(14px) brightness(.91)`, `1px solid #fff`, radius 44 px, `padding 50px 24px`, `min-height 580px`, a diagonal sheen `::before` (`rgba(255,255,255,.1)` → 0 at 50 %).
- Hover (desktop only): `translateY(-12px) scale(1.01)`, border switches to the accent, .6 s `cubic-bezier(.22,1,.36,1)`.
- Internals: tier 1.1 rem at 60 % white; price 2.8 rem/500/−.02em; description .88 rem at 45 %; checklist rows with 28 px translucent circle checks; a white pill button pinned with `margin-top:auto`.
- Billing toggle: 52 × 28 track, 20 px knob, `translateX(24px)`, .3 s `cubic-bezier(.4,0,.2,1)`, `role="switch"`.

**Implementation**
```css
.plans{--gutter:20px;display:grid;grid-template-columns:repeat(3,1fr);gap:24px;max-width:1100px;margin:60px auto 0}
.plan{position:relative;overflow:hidden;display:flex;flex-direction:column;min-height:580px;padding:50px 24px;border-radius:44px;color:#fff;
  border:1px solid #fff;background:linear-gradient(135deg,rgb(0 0 0/.7),rgb(0 0 0/.4));
  -webkit-backdrop-filter:blur(14px) brightness(.91);backdrop-filter:blur(14px) brightness(.91);
  transition:transform .6s cubic-bezier(.22,1,.36,1),background .6s cubic-bezier(.22,1,.36,1),border-color .6s cubic-bezier(.22,1,.36,1)}
.plan::before{content:"";position:absolute;inset:0;border-radius:inherit;pointer-events:none;background:linear-gradient(135deg,rgb(255 255 255/.1) 0%,transparent 50%)}
@media (hover:hover){.plan:hover{background:rgb(15 15 15/.6);border-color:rgb(34 211 238/.7);transform:translateY(-12px) scale(1.01)}}
.plan .btn-plan{margin-top:auto;align-self:center;padding:10px 32px;border:0;border-radius:100px;background:#fff;color:#000;font-weight:600}
@media (max-width:1024px){
  .plans{display:flex;gap:16px;max-width:none;overflow-x:auto;scroll-snap-type:x mandatory;overscroll-behavior-x:contain;
    margin-inline:calc(-1 * var(--gutter));padding:0 var(--gutter) 8px;scroll-padding-inline:var(--gutter);scrollbar-width:none}
  .plans::-webkit-scrollbar{display:none}
  .plan{flex:0 0 min(320px,82vw);scroll-snap-align:center;min-height:520px}
}
.toggle{position:relative;width:52px;height:28px;padding:0;border:0;border-radius:999px;background:#fff;cursor:pointer;transition:background .3s cubic-bezier(.4,0,.2,1)}
.toggle::after{content:"";position:absolute;top:4px;left:4px;width:20px;height:20px;border-radius:50%;background:#000;
  transition:transform .3s cubic-bezier(.4,0,.2,1),background .3s cubic-bezier(.4,0,.2,1)}
.toggle[aria-checked=true]{background:rgb(255 255 255/.2)}
.toggle[aria-checked=true]::after{transform:translateX(24px);background:#fff}
```
```html
<button class="toggle" role="switch" aria-checked="false" aria-label="Yearly billing"
        onclick="this.setAttribute('aria-checked', this.getAttribute('aria-checked') !== 'true')"></button>
```

---

## 10. Seamless infinite marquee (logos, image strip, giant text) with edge-fade mask

**What / when:** Endless horizontal strips: a partner-logo ticker under a hero, a strip of tall rounded previews between sections, or a giant uppercase phrase ("… • … •") above a footer CTA. Edge-fade masks make items materialise rather than get cut; logo cards can bloom a gradient on hover.

**Premium parameters**
- Always linear; keep **pixels per second** constant (~40–60 px/s for logos) by computing the duration from the group width, so mobile and desktop feel the same.
- Logos `137 × 40px` contain, gap **64 px**, at 40–50 % opacity (or white pill cards); image strip height **500 px** desktop / **280 px** mobile, radius 16 px; giant text phrase + ` • ` repeated, ~40 s per loop, `clamp(3rem,10vw,9rem)`, `-.04em`.
- The track holds the group twice and animates `translateX(0 → -50%)`. Each group carries its trailing gap as `padding-right`, so the two halves are identical and the loop has no seam (a plain flex `gap` between groups makes −50 % off by half a gap).
- Edge fade `mask-image: linear-gradient(90deg, transparent, #000 12%, #000 88%, transparent)`. Pause on hover.
- Hover-bloom logo card: 160 × 96 px white pill, `1px solid rgb(226 232 240/.6)`; on hover a gradient layer goes `scale(1.5) opacity 0 → scale(1) opacity 1` (.5 s) and the logo flips to white (`brightness(0) invert(1)`).

**Implementation**
```html
<div class="marquee" data-speed="50"><!-- px per second -->
  <div class="marquee__track">
    <div class="marquee__group">
      <img src="logo-1.svg" alt="Partner one"><img src="logo-2.svg" alt="Partner two"><img src="logo-3.svg" alt="Partner three">
      <!-- or: <span class="logo-card" style="--g:linear-gradient(135deg,#60a5fa,#2563eb)"><img src="logo-4.svg" alt="Partner four"></span> -->
    </div>
  </div>
</div>
```
```css
.marquee{overflow:hidden;
  -webkit-mask-image:linear-gradient(90deg,transparent,#000 12%,#000 88%,transparent);
          mask-image:linear-gradient(90deg,transparent,#000 12%,#000 88%,transparent)}
.marquee__track{display:flex;width:max-content;animation:marquee var(--dur,20s) linear infinite}
.marquee__group{display:flex;align-items:center;flex:none;gap:var(--gap,64px);padding-right:var(--gap,64px)}
.marquee__group>img{width:137px;height:40px;object-fit:contain;opacity:.5}
.marquee:hover .marquee__track{animation-play-state:paused}
@keyframes marquee{to{transform:translateX(-50%)}}
/* image strip */
.marquee--images{--gap:24px}
.marquee--images .marquee__group>img{height:500px;width:auto;border-radius:16px;object-fit:cover;opacity:1;box-shadow:0 10px 15px -3px rgba(0,0,0,.1),0 4px 6px -4px rgba(0,0,0,.1)}
@media (max-width:768px){.marquee--images .marquee__group>img{height:280px}}
/* giant text */
.marquee--text{--gap:0px}
.marquee--text .marquee__group{white-space:nowrap;font:500 clamp(3rem,10vw,9rem)/1 Inter,sans-serif;text-transform:uppercase;letter-spacing:-.04em}
/* hover-bloom logo card */
.logo-card{position:relative;overflow:hidden;flex:none;width:160px;height:96px;border-radius:999px;display:grid;place-items:center;
  background:#fff;border:1px solid rgb(226 232 240/.6);box-shadow:0 1px 2px rgb(0 0 0/.05);transition:border-color .3s}
.logo-card::before{content:"";position:absolute;inset:0;background:var(--g);opacity:0;transform:scale(1.5);transition:opacity .5s ease,transform .5s ease}
.logo-card img{position:relative;height:32px;width:auto;transition:filter .3s}
.logo-card:hover{border-color:rgb(203 213 225)}
.logo-card:hover::before{opacity:1;transform:scale(1)}
.logo-card:hover img{filter:brightness(0) invert(1)}
@media (prefers-reduced-motion:reduce){.marquee{overflow-x:auto}.marquee__track{animation:none}}
```
```js
document.querySelectorAll('.marquee').forEach((m) => {
  const track = m.querySelector('.marquee__track');
  const group = track.querySelector('.marquee__group');
  const originals = [...group.children];
  const build = () => {
    track.querySelectorAll('.marquee__group[aria-hidden]').forEach((g) => g.remove());
    let guard = 0;
    while (group.scrollWidth < m.clientWidth && guard++ < 10) originals.forEach((n) => {   // fill at least one screen
      const c = n.cloneNode(true); c.setAttribute('aria-hidden', 'true'); group.append(c);
    });
    const clone = group.cloneNode(true);
    clone.setAttribute('aria-hidden', 'true');
    track.append(clone);
    track.style.setProperty('--dur', `${(group.scrollWidth / +(m.dataset.speed || 50)).toFixed(2)}s`);
  };
  const imgs = [...group.querySelectorAll('img')];
  Promise.all(imgs.map((i) => (i.complete ? 0 : new Promise((r) => { i.onload = i.onerror = r; })))).then(build);
});
```
**GSAP variant:** `gsap.to(track, { xPercent: -50, duration: 40, ease: 'none', repeat: -1 })`.

---

## 11. Infinite looping card slider (triple clone + instant re-centre)

**What / when:** A card carousel that loops forever in both directions with real CSS transitions: prev/next buttons, click-a-card-to-focus, optional autoplay that pauses on hover and focus. For locations, testimonials and case studies.

**Premium parameters**
- Track transition **640 ms** `--ease-out-quint` (testimonials: 0.8 s `--ease-material`).
- Cards `flex: 0 0 clamp(300px, 19.4vw, 430px)`, height 220 px, padding 24 px, radius **24 px**, soft shadow `0 18px 52px rgba(2,47,64,.12)`; gap `clamp(16px, 1.15vw, 24px)`; mobile `min(82vw, 330px)`.
- Round controls **54 px**, `rgba(253,241,225,.94)` on photos with `0 18px 36px rgba(0,0,0,.2)` (or bordered 48 px circles on white pages).
- Autoplay **3 s**, paused on hover/focus. Cards that have passed can fade and scale out (`opacity 0, scale(.9)`).
- Loop mechanism: render 3 copies, start in the middle copy; after a transition ends outside the middle copy, jump by ±N with transitions disabled. Only the middle copy is focusable.
- `--peek` positions the active card: a positive gutter (`48px`) aligns it with page content; a negative value (`-18vw`) lets it bleed off the left edge for an editorial crop.

**Implementation**
```html
<div class="slider" data-autoplay="3000">
  <div class="slider__viewport">
    <div class="slider__track">
      <article class="slider__card" tabindex="0" role="button" aria-label="Open card one">…</article>
      <!-- 4–6 cards -->
    </div>
  </div>
  <div class="slider__nav">
    <button class="slider__btn" data-dir="-1" aria-label="Previous">←</button>
    <button class="slider__btn" data-dir="1"  aria-label="Next">→</button>
  </div>
</div>
```
```css
.slider__viewport{overflow:hidden}
.slider__track{--shift:0px;display:flex;gap:clamp(16px,1.15vw,24px);
  transform:translate3d(calc(var(--shift) + var(--peek,48px)),0,0);transition:transform 640ms var(--ease-out-quint);will-change:transform}
.slider__track.is-jumping,.slider__track.is-jumping .slider__card{transition:none}
.slider__card{position:relative;flex:0 0 clamp(300px,19.4vw,430px);height:220px;padding:24px;border-radius:24px;overflow:hidden;
  background:#fdf1e1;color:#000;box-shadow:0 18px 52px rgba(2,47,64,.12);cursor:pointer;user-select:none;transition:opacity .5s ease,transform .5s ease}
.slider__card.is-past{opacity:0;transform:scale(.9)}
.slider__card:focus-visible{outline:2px solid #000;outline-offset:3px}
.slider__nav{display:flex;gap:14px;margin:16px 0 0 48px}
.slider__btn{width:54px;height:54px;border-radius:999px;border:0;background:rgba(253,241,225,.94);color:#111;box-shadow:0 18px 36px rgba(0,0,0,.2);cursor:pointer}
@media (max-width:640px){.slider__card{flex-basis:min(82vw,330px)}}
@media (prefers-reduced-motion:reduce){.slider__track,.slider__card{transition:none}}
```
```js
function initInfiniteSlider(root) {
  const track = root.querySelector('.slider__track');
  const originals = [...track.children];
  const n = originals.length;
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const cards = [];
  track.replaceChildren();
  for (let set = 0; set < 3; set++) originals.forEach((card, i) => {
    const c = card.cloneNode(true);
    c.dataset.index = set * n + i;
    if (set !== 1) { c.setAttribute('aria-hidden', 'true'); c.tabIndex = -1; }   // only the middle copy is focusable
    track.append(c); cards.push(c);
  });
  let active = n;
  const update = () => {
    const step = cards[0].offsetWidth + parseFloat(getComputedStyle(track).columnGap || 0);
    track.style.setProperty('--shift', `${-step * active}px`);
    cards.forEach((c, i) => { c.classList.toggle('is-active', i === active); c.classList.toggle('is-past', i < active); });
  };
  const jump = (i) => {                              // teleport to the equivalent card, no transition
    track.classList.add('is-jumping');
    active = i; update();
    void track.offsetWidth;                          // commit before re-enabling transitions
    track.classList.remove('is-jumping');
  };
  const normalize = () => { if (active >= 2 * n) jump(active - n); else if (active < n) jump(active + n); };
  const go = (i) => { active = i; update(); if (reduce) normalize(); };
  const move = (dir) => { if (active + dir < 0 || active + dir > 3 * n - 1) normalize(); go(active + dir); };
  track.addEventListener('transitionend', (e) => { if (e.target === track && e.propertyName === 'transform') normalize(); });
  cards.forEach((c) => {
    c.addEventListener('click', () => go(+c.dataset.index));
    c.addEventListener('keydown', (e) => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); go(+c.dataset.index); } });
  });
  root.querySelectorAll('[data-dir]').forEach((b) => b.addEventListener('click', () => move(+b.dataset.dir)));
  addEventListener('resize', () => jump(active));
  const ms = +root.dataset.autoplay || 0;
  if (ms && !reduce) {
    let timer = setInterval(() => move(1), ms);
    const stop = () => clearInterval(timer);
    const start = () => { stop(); timer = setInterval(() => move(1), ms); };
    root.addEventListener('mouseenter', stop); root.addEventListener('mouseleave', start);
    root.addEventListener('focusin', stop);    root.addEventListener('focusout', start);
  }
  jump(active);
}
document.querySelectorAll('.slider').forEach(initInfiniteSlider);
```
