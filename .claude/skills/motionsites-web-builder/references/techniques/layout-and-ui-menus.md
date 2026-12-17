# Layout & UI detail — capsule and mobile menus (techniques 4–5)

Full parameters and copy-paste implementation for the expanding glass capsule menu and the mobile burger menu (overlay, drawer, bottom sheet, 2-line burger). Summary and selection guidance: layout-and-ui.md.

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

## 4. Expanding glass capsule menu

**What / when:** The nav is part of the show: a 48 px glass square with a hamburger springs open sideways into a ~290 px capsule revealing 2–4 links, while the logo sits in its own glass pill beside it and a solid CTA pill sits right. For minimal heroes where a full link row would be noise.

**Premium parameters**
- Capsule 48 px tall, radius 14 px, `rgba(255,255,255,.15)` + `blur(12px)`; width `48 → 290px` with a spring (stiffness 350, damping 28 ≈ `cubic-bezier(.34,1.25,.64,1)` over ~0.55 s).
- The toggle shrinks `48 → 36px`, radius `14 → 11px`, and gains `rgba(255,255,255,.1)`; links fade and slide `x 15 → 0` after ~120 ms.
- Compact 3-bar icon: `18×12` box, 1.5 px bars, open offsets `±5.25px` + `±45deg`, slight overshoot.
- Mobile: everything 36 px / radius 10 px; the logo pill is hidden while the capsule takes 100 %, or switch to the bottom sheet in technique 5.

**Implementation**
```html
<nav class="capnav" aria-label="Primary">
  <a class="cap cap--logo" href="#">Brand</a>
  <div class="cap cap--menu" data-open="false">
    <button class="cap__toggle" aria-expanded="false" aria-controls="cap-links" aria-label="Menu">
      <span class="cap__bars" aria-hidden="true"><i></i><i></i><i></i></span>
    </button>
    <div class="cap__links" id="cap-links"><a href="#about">About</a><a href="#work">Work</a><a href="#contact">Contact</a></div>
  </div>
  <a class="cap-cta" href="#">Get started</a>
</nav>
```
```css
.capnav{position:fixed;top:16px;left:16px;right:16px;z-index:50;display:flex;align-items:center;gap:8px}
.cap{height:48px;border-radius:14px;display:flex;align-items:center;color:#fff;
  background:rgba(255,255,255,.15);-webkit-backdrop-filter:blur(12px);backdrop-filter:blur(12px)}
.cap--logo{padding:0 20px;font-size:16px;font-weight:500;letter-spacing:-.02em;text-decoration:none;transition:transform .2s,background .2s}
.cap--logo:hover{transform:scale(1.02);background:rgba(255,255,255,.22)}
.cap--menu{width:48px;overflow:hidden;transition:width .55s cubic-bezier(.34,1.25,.64,1)}
.cap--menu[data-open="true"]{width:290px}
.cap__toggle{flex:none;width:48px;height:48px;border:0;border-radius:14px;background:transparent;color:inherit;display:grid;place-items:center;
  cursor:pointer;transition:width .3s,height .3s,border-radius .3s,background .3s,margin .3s}
.cap--menu[data-open="true"] .cap__toggle{width:36px;height:36px;border-radius:11px;margin-left:6px;background:rgba(255,255,255,.1)}
.cap__links{display:flex;gap:20px;padding:0 20px;white-space:nowrap;opacity:0;transform:translateX(15px);visibility:hidden;
  transition:opacity .3s,transform .3s,visibility 0s .3s}
.cap--menu[data-open="true"] .cap__links{opacity:1;transform:none;visibility:visible;transition-delay:.12s,.12s,0s}
.cap__links a{color:rgba(255,255,255,.85);text-decoration:none;font-size:16px}
.cap__links a:hover{color:#fff}
.cap-cta{margin-left:auto;height:48px;display:inline-flex;align-items:center;padding:0 24px;border-radius:999px;background:#fff;color:#000;
  text-decoration:none;transition:transform .2s,background .2s}
.cap-cta:hover{transform:scale(1.03);background:#e2e2e6}
.cap__bars{position:relative;width:18px;height:12px}
.cap__bars i{position:absolute;left:0;width:100%;height:1.5px;border-radius:2px;background:currentColor;transition:transform .35s cubic-bezier(.34,1.4,.64,1),opacity .2s}
.cap__bars i:nth-child(1){top:0}.cap__bars i:nth-child(2){top:5.25px}.cap__bars i:nth-child(3){bottom:0}
[aria-expanded="true"] .cap__bars i:nth-child(1){transform:translateY(5.25px) rotate(45deg)}
[aria-expanded="true"] .cap__bars i:nth-child(2){opacity:0;transform:scaleX(0)}
[aria-expanded="true"] .cap__bars i:nth-child(3){transform:translateY(-5.25px) rotate(-45deg)}
@media (max-width:640px){.cap,.cap__toggle,.cap-cta{height:36px}.cap,.cap__toggle{border-radius:10px}.cap__toggle{width:36px}
  .cap--menu{width:36px}.capnav:has(.cap--menu[data-open="true"]) .cap--logo{display:none}.cap--menu[data-open="true"]{width:100%}}
@media (prefers-reduced-motion:reduce){.cap--menu,.cap__links,.cap__bars i{transition-duration:.01s}}
```
```js
(() => {
  const menu = document.querySelector('.cap--menu');
  const btn = menu.querySelector('.cap__toggle');
  const links = menu.querySelector('.cap__links');
  const set = (open) => { btn.setAttribute('aria-expanded', String(open)); menu.dataset.open = String(open); links.inert = !open; };
  set(false);
  btn.addEventListener('click', () => set(btn.getAttribute('aria-expanded') !== 'true'));
  addEventListener('keydown', (e) => { if (e.key === 'Escape' && menu.dataset.open === 'true') { set(false); btn.focus(); } });
})();
```

---

## 5. Mobile menu: burger morph + staggered overlay / drawer / bottom sheet

**What / when:** A mobile menu that feels designed rather than toggled. The burger folds into an X, a blurred overlay (or a side drawer, or a bottom sheet) fades in, and the links cascade in one after another. Use it on every page with navigation below 768–1024 px.

**Premium parameters**
- Burger: three bars 18–24 × 1.5–2 px, gap 5 px; open = top `translateY(bar + gap) rotate(45deg)` (7 px for 2 px bars), middle `opacity 0`, bottom mirrored; 0.25–0.3 s. The button is a 40–48 px circle (dark translucent or glass) above the overlay.
- 2-line asymmetric burger (light pages): `32 × 1.5px`, gap 6 px; hover → 24 px / 40 px; open → `±3.75px` + `±45deg`.
- Icon-crossfade alternative: stack Menu and X icons in one grid cell; the Menu icon goes to `rotate(90deg) scale(.5) opacity 0` while X arrives from `rotate(-90deg) scale(.5)`, 300 ms; press `scale(.9)`.
- Full-screen overlay: `rgba(8,8,8,.42)` + `blur(24px)` (or `rgba(0,0,0,.95)` + 4–8 px), opacity .28–.5 s. Links 28–40 px, 500–600, rising `translateY(20px) → 0`, stagger `100 + i × 80 ms`; a trailing CTA at ~400 ms. On close, delays reset to 0 so the menu leaves at once.
- Drawer: `width 85%; max-width 24rem`, `translateX(100%) → 0` over 500 ms `cubic-bezier(.22,1,.36,1)`, link stagger `150 + i × 70 ms`, a tinted scrim (`rgba(0,0,0,.4)` + `blur(4px)`) that closes on click.
- Bottom sheet: white, `margin 12px`, radius 16 px, `translateY(100%) → 0` **500 ms** `--ease-sheet`, backdrop `rgba(0,0,0,.6)`, links 28–32 px with a 50 ms stagger.
- Behaviour: `aria-expanded`, `aria-controls`, a label toggling "Open menu"/"Close menu"; Escape closes and returns focus to the burger; clicking a link or the backdrop closes; resizing to desktop closes; body scroll locked while open; the closed menu is `inert`; safe-area padding top and bottom.

**Implementation (overlay)**
```html
<button class="burger" aria-controls="mobile-menu" aria-expanded="false" aria-label="Open menu"><span></span><span></span><span></span></button>
<div class="menu" id="mobile-menu">
  <nav class="menu-links" aria-label="Mobile">
    <a href="#work" style="--i:0">Work</a>
    <a href="#studio" style="--i:1">Studio</a>
    <a href="#journal" style="--i:2">Journal</a>
    <a href="#contact" class="menu-cta" style="--i:4">Get in touch</a>
  </nav>
</div>
```
```css
.burger{display:none;position:relative;z-index:80;width:44px;height:44px;border-radius:999px;place-content:center;gap:5px;cursor:pointer;
  background:rgb(8 8 8/.55);border:1px solid rgb(255 255 255/.16)}
.burger span{display:block;width:18px;height:2px;border-radius:1px;background:#fff;transition:transform .3s cubic-bezier(.22,1,.36,1),opacity .2s ease}
.menu-open .burger span:nth-child(1){transform:translateY(7px) rotate(45deg)}
.menu-open .burger span:nth-child(2){opacity:0}
.menu-open .burger span:nth-child(3){transform:translateY(-7px) rotate(-45deg)}
.menu{position:fixed;inset:0;z-index:70;display:flex;flex-direction:column;justify-content:center;
  padding:max(96px,calc(env(safe-area-inset-top) + 88px)) 24px max(32px,env(safe-area-inset-bottom));
  background:rgb(8 8 8/.42);-webkit-backdrop-filter:blur(24px);backdrop-filter:blur(24px);
  opacity:0;visibility:hidden;transition:opacity .28s ease,visibility 0s linear .28s}
.menu-open .menu{opacity:1;visibility:visible;transition:opacity .28s ease}
.menu-links a{display:block;padding:12px 0;color:#fff;text-decoration:none;font-size:clamp(28px,8vw,40px);font-weight:500;letter-spacing:-.02em;
  opacity:0;transform:translateY(20px);transition:opacity .5s cubic-bezier(.22,1,.36,1),transform .5s cubic-bezier(.22,1,.36,1)}
.menu-open .menu-links a{opacity:1;transform:none;transition-delay:calc(100ms + var(--i) * 80ms)}
body.menu-open{overflow:hidden}
@media (max-width:767px){.burger{display:grid}}
@media (min-width:768px){.menu{display:none}}
@media (prefers-reduced-motion:reduce){.burger span,.menu,.menu-links a{transition-duration:.001s!important;transition-delay:0s!important}}
```
```js
(function mobileMenu(burger) {
  const menu = document.getElementById(burger.getAttribute('aria-controls'));
  const desktop = matchMedia('(min-width: 768px)');
  const isOpen = () => document.body.classList.contains('menu-open');
  const set = (open) => {
    document.body.classList.toggle('menu-open', open);
    burger.setAttribute('aria-expanded', String(open));
    burger.setAttribute('aria-label', open ? 'Close menu' : 'Open menu');
    menu.inert = !open;
    if (open) menu.querySelector('a, button')?.focus({ preventScroll: true });
  };
  menu.inert = true;
  burger.addEventListener('click', () => set(!isOpen()));
  menu.addEventListener('click', (e) => { if (e.target.closest('a') || e.target === menu) set(false); });
  document.addEventListener('click', (e) => { if (e.target.closest('[data-menu-close]')) set(false); });   // scrims / backdrops
  addEventListener('keydown', (e) => { if (e.key === 'Escape' && isOpen()) { set(false); burger.focus(); } });
  desktop.addEventListener('change', (e) => { if (e.matches) set(false); });
})(document.querySelector('.burger'));
```
**Drawer variant** (give the panel `id="mobile-menu"` and class `drawer`; add `<div class="drawer-scrim" data-menu-close></div>`):
```css
.drawer{position:fixed;top:0;right:0;bottom:0;z-index:70;width:85%;max-width:24rem;padding:96px 32px 32px;
  background:rgb(255 255 255/.95);-webkit-backdrop-filter:blur(24px);backdrop-filter:blur(24px);box-shadow:0 25px 50px -12px rgb(0 0 0/.25);
  transform:translateX(100%);transition:transform .5s cubic-bezier(.22,1,.36,1)}
.menu-open .drawer{transform:none}
.drawer a{display:block;padding:16px 0;border-bottom:1px solid rgb(0 0 0/.08);font-size:24px;font-weight:600;
  opacity:0;transform:translateX(32px);transition:opacity .5s,transform .5s}
.menu-open .drawer a{opacity:1;transform:none;transition-delay:calc(150ms + var(--i) * 70ms)}
.drawer-scrim{position:fixed;inset:0;z-index:60;background:rgb(0 0 0/.4);-webkit-backdrop-filter:blur(4px);backdrop-filter:blur(4px);
  opacity:0;pointer-events:none;transition:opacity .3s}
.menu-open .drawer-scrim{opacity:1;pointer-events:auto}
```
**Bottom-sheet variant** (panel `id="mobile-menu"` wraps backdrop + sheet):
```html
<div class="sheet" id="mobile-menu">
  <div class="sheet__backdrop" data-menu-close></div>
  <div class="sheet__panel" role="dialog" aria-modal="true" aria-label="Menu">
    <a href="#" style="--i:0">Projects</a><a href="#" style="--i:1">Studio</a><a href="#" style="--i:2">Journal</a>
  </div>
</div>
```
```css
.sheet{position:fixed;inset:0;z-index:70;visibility:hidden;pointer-events:none;transition:visibility 0s .5s}
.menu-open .sheet{visibility:visible;pointer-events:auto;transition-delay:0s}
.sheet__backdrop{position:absolute;inset:0;background:rgba(0,0,0,.6);opacity:0;transition:opacity .5s ease}
.sheet__panel{position:absolute;left:12px;right:12px;bottom:max(12px,env(safe-area-inset-bottom));padding:24px;border-radius:16px;background:#fff;color:#111;
  transform:translateY(calc(100% + 24px));transition:transform .5s var(--ease-sheet)}
.menu-open .sheet__backdrop{opacity:1}
.menu-open .sheet__panel{transform:none}
.sheet__panel a{display:block;padding:6px 0;color:inherit;text-decoration:none;font-size:clamp(28px,8vw,32px);font-weight:500;letter-spacing:-.02em;
  opacity:0;transform:translateY(16px);transition:opacity .5s var(--ease-material),transform .5s var(--ease-material)}
.menu-open .sheet__panel a{opacity:1;transform:none;transition-delay:calc(100ms + var(--i,0) * 50ms)}
@media (min-width:768px){.sheet{display:none}}
```
**2-line burger** (light pages):
```css
.burger2{display:flex;flex-direction:column;align-items:flex-end;gap:6px;background:none;border:0;padding:8px;cursor:pointer}
.burger2 i{display:block;width:32px;height:1.5px;background:#000;transition:width .3s,transform .3s}
.burger2:hover i:first-child{width:24px}.burger2:hover i:last-child{width:40px}
[aria-expanded="true"].burger2 i{width:32px}
[aria-expanded="true"].burger2 i:first-child{transform:translateY(3.75px) rotate(45deg)}
[aria-expanded="true"].burger2 i:last-child{transform:translateY(-3.75px) rotate(-45deg)}
```
