# Layout & UI detail — heroes and pill navigation (techniques 1–3)

Full parameters and copy-paste implementation for hero composition patterns, the viewport-locked single-frame hero, and floating pill navigation. Summary and selection guidance: layout-and-ui.md.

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

## 1. Hero composition patterns

**What / when:** Proven ways to arrange the first viewport over a full-bleed visual. Pick by how much of the visual must stay unobstructed. Centred-and-middle is the least premium default; several strong heroes avoid it on purpose.

**Patterns and their values**
- **A. Bottom-anchored centre stack + stat footer.** Page grid `auto 1fr auto` (header / hero / stats). The hero uses `align-items:flex-end` with a large bottom gap (85 px; 64 px at ≤900 px), so the copy sits low and the top two-thirds of the video stay clean. Stats footer `space-between`, 72 px side padding, 36 px safe-area-aware bottom padding (28 px at ≤900 px), where it becomes a column.
- **B. Bottom-left editorial.** Copy block `absolute; bottom:0; left:0`, `max-width 42rem`, padding 24/48 px, bottom 40 → 64 px. H1 36 → 60 px, medium, tight. Sub at 60 % white, 14 px, `max-width 28rem`. Buttons: white solid + glass ghost.
- **C. Split top/bottom (`justify-between`).** Badge and headline top-left; paragraph and CTA bottom-left; content height `calc(100vh − nav)`. Reads as a magazine cover.
- **D. Swiss corner layout.** All uppercase, weight 600, wide tracking. Stats right-aligned in the vertical middle (`flex:1; align-items:center; justify-content:flex-end`). Bottom row 1: a small three-line tagline left, the accent CTA right. Bottom row 2: a fixed-width description (120 → 280 px, right-aligned on desktop) left, a giant three-word stacked heading right (`clamp(2rem, 9vw, 9rem)`, lh .88). One accent only: the logo dot, the "+" in stats (at .5 em) and the CTA.
- **E. Four-corner HUD.** Nav top, centred headline in the top third, product blurb + CTAs bottom-left, a "▶ Watch the film · 1:35" link bottom-right (24 px glass play disc). Text colour flips per breakpoint to match what the video shows behind it.
- **F. Framed hero card.** On a `#f9fafb` page the hero is a contained card: `max-width 1400px`, `height 600px`, radius 48 px, `1px solid rgb(226 232 240/.5)`, `0 40px 100px -20px rgba(0,0,0,.03)`, video at `scale(1.05)`, copy top-left, and a bottom-centred floating dock nav (technique 3d). A logo marquee (technique 10) follows 40 px below.
- **G. Split glass panel.** Over one video: the left 52 % holds a strong-glass slab inset 16–24 px with radius 24 px (nav, logo, headline, CTA, feature pills, a quote); the right 48 % (desktop only) is a bento of small glass cards.
- **H. Ghost-type stage.** A giant word behind a cut-out subject (type-and-text-motion.md, technique 11): label top-left, copy and round arrows bottom-left, a big condensed CTA word bottom-right.

**Implementation (A, D, F, G)**
```css
/* A. Bottom-anchored */
.page{position:relative;z-index:1;display:grid;grid-template-rows:auto 1fr auto;min-height:100vh;min-height:100dvh}
.hero{display:flex;align-items:flex-end;justify-content:center;padding:8px 24px var(--hero-gap,85px);text-align:center}
.hero-copy{display:flex;flex-direction:column;align-items:center;max-width:860px;width:100%}
.stats-foot{display:flex;align-items:center;justify-content:space-between;gap:24px;color:#d8d8d8;font-size:13.5px;letter-spacing:-.015em;
  padding:0 72px max(36px,env(safe-area-inset-bottom))}
@media (max-width:900px){.hero{padding:20px 20px 64px}.stats-foot{flex-direction:column;gap:16px;padding:0 20px max(28px,env(safe-area-inset-bottom))}}

/* D. Swiss corner layout */
.swiss{min-height:100dvh;display:flex;flex-direction:column;font-weight:600;text-transform:uppercase;letter-spacing:.1em;color:#000}
.swiss-stats{flex:1;display:flex;align-items:center;justify-content:flex-end;gap:clamp(20px,4vw,40px);padding:32px clamp(20px,4vw,48px);text-align:right}
.swiss-stats .num{font-size:clamp(1.5rem,5vw,3.5rem);letter-spacing:-.02em;line-height:1}
.swiss-stats .num .plus{font-size:.5em;vertical-align:top;color:var(--accent,#5E0ED7)}
.swiss-stats .lbl{font-size:clamp(10px,1.1vw,14px);line-height:1.2;white-space:pre-line}
.swiss-bottom{display:flex;flex-direction:column;gap:clamp(24px,4vw,48px);padding:0 clamp(20px,4vw,48px) clamp(32px,4vw,48px)}
.swiss-row{display:flex;justify-content:space-between;gap:16px}
.swiss-row--a{align-items:center}.swiss-row--b{align-items:flex-end}
.swiss .tag{max-width:clamp(130px,20vw,320px);font-size:clamp(10px,1.1vw,14px);line-height:1.35;margin:0}
.swiss .desc{flex:none;width:clamp(120px,22vw,280px);font-size:clamp(9px,1.1vw,14px);line-height:1.35;margin:0}
.swiss .cta{color:var(--accent,#5E0ED7);font-size:clamp(16px,2vw,24px);white-space:nowrap;text-decoration:none}
@media (min-width:768px){.swiss .desc{text-align:right}}

/* F. Framed hero card */
.frame{position:relative;display:flex;flex-direction:column;max-width:1400px;height:600px;margin:24px auto;overflow:hidden;
  border-radius:48px;background:#fff;border:1px solid rgb(226 232 240/.5);box-shadow:0 40px 100px -20px rgba(0,0,0,.03)}
.frame>video{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;transform:scale(1.05);pointer-events:none}
.frame-copy{position:relative;z-index:20;max-width:560px;padding:clamp(48px,5vw,64px) clamp(32px,5vw,64px) 0}
.frame-copy h1{margin:0;font:500 clamp(42px,4vw,56px)/1.05 Outfit,Inter,sans-serif;letter-spacing:-.03em;color:#0a1b33}
.frame-copy p{font-size:15px;line-height:1.6;color:#64748b}

/* G. Split glass panel */
.split-glass{position:relative;min-height:100dvh;display:flex}
.split-glass>video{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;z-index:0}
.panel-left{position:relative;z-index:10;flex:0 0 100%;display:flex}
.panel-left>.slab{position:absolute;inset:16px;border-radius:24px}
.panel-content{position:relative;flex:1;display:flex;flex-direction:column;padding:40px}
.panel-right{display:none}
@media (min-width:1024px){
  .panel-left{flex-basis:52%}
  .panel-left>.slab{inset:24px}
  .panel-right{position:relative;z-index:10;display:flex;flex-direction:column;gap:16px;flex:0 0 48%;padding:24px}
}
```
```html
<!-- G markup -->
<section class="split-glass">
  <video muted playsinline autoplay loop src="VIDEO_URL.mp4" aria-hidden="true"></video>
  <div class="panel-left"><div class="slab liquid-glass liquid-glass--strong" aria-hidden="true"></div>
    <div class="panel-content"><!-- nav · centred logo + h1 + CTA + pills · bottom quote --></div></div>
  <aside class="panel-right"><!-- glass social pill · community card · bento cards --></aside>
</section>
```

---

## 2. Viewport-locked single-frame hero (height-based design units)

**What / when:** The first screen is one composed frame that matches the comp at any window size. Every measurement is a "design pixel" tied to the **viewport height**, so the headline, CTA and bottom logo strip always land in the same proportional spots and nothing is cut off on a 13" laptop. For poster-like heroes over a video plate, where the composition is the product.

**Premium parameters**
- `--u = 100dvh / <comp height>` (e.g. 1058), `--uw = 100vw / <comp width>` (e.g. 1487). Type uses `--h = clamp(--u, .65·--u + .35·--uw, 1.16·--u)`: it grows up to 16 % on ultra-wide screens and never drops below the height-locked size.
- Elements placed absolutely in `--u` (e.g. brand at 75u / 27u, headline top 230.5u, logos at ~995u of 1058). Offsets inside the copy block use `--h`, so text and spacing scale together.
- Portrait (`max-aspect-ratio: 11/10`): normal flow with `--u = min(100vw / 430, 1.34px)`; a tablet band (≥600 px portrait) can use `min(100vw/860, 100vh/760, 1.25px)`.
- Token-set alternative: tokens per width (≥1600 / ≥1920 / ≥2560: h1 64 / 76 / 88 px) **plus height queries** (`(min-width:901px) and (max-height:850px)` → h1 40, smaller gaps; `max-height:720px` → h1 34). On desktop `html, body {height:100%; overflow:hidden}`: one frame, no scroll; phones scroll normally. Height queries come **after** width queries so they win on wide-but-short screens.
- Fluid spacing in vh: `padding: clamp(16px, 2.4vh, 28px) clamp(14px, 3vw, 32px)`.

**Implementation**
```css
:root{--u:calc(100vh / 1058);--uw:calc(100vw / 1487);
  --h:clamp(var(--u), calc(var(--u) * .65 + var(--uw) * .35), calc(var(--u) * 1.16))}
@supports (height:100dvh){:root{--u:calc(100dvh / 1058)}}
html,body{height:100%;margin:0;overflow:hidden;background:#050505;color:#fafafa}
.stage{position:relative;height:100vh;height:100dvh;overflow:hidden}
.brand   {position:absolute;left:calc(75 * var(--u));top:calc(27 * var(--u));width:calc(31.5 * var(--u))}
.nav     {position:absolute;left:50%;top:calc(51 * var(--u));transform:translate(-50%,-50%);
          display:flex;gap:calc(24.5 * var(--u));font-size:calc(19 * var(--u));color:#b6b5b5}
.cta-nav {position:absolute;right:calc(75.4 * var(--u));top:calc(27 * var(--u));height:calc(49 * var(--u));
          padding:0 calc(32 * var(--u));font-size:calc(20.6 * var(--u))}
.headline{position:absolute;left:calc(75.5 * var(--u));top:calc(230.5 * var(--u));margin:0;white-space:nowrap;
          font-size:calc(71.6 * var(--h));line-height:calc(80.5 * var(--h));font-weight:400;letter-spacing:calc(.3 * var(--h))}
.headline span{display:block}
.sub     {position:absolute;left:calc(75.5 * var(--u));top:calc(230.5 * var(--u) + 189 * var(--h));margin:0;
          font-size:calc(20.7 * var(--h));line-height:calc(23.5 * var(--h));color:#a7a6a6}
.actions {position:absolute;left:calc(75 * var(--u));top:calc(230.5 * var(--u) + 264.5 * var(--h));display:flex;align-items:center;gap:calc(45 * var(--h))}
.logos   {position:absolute;left:50%;top:calc(995 * var(--u));transform:translateX(-50%);display:flex;gap:calc(120 * var(--u));color:#8b8a8a}
@media (max-aspect-ratio:11/10){
  :root{--u:min(100vw / 430, 1.34px);--h:var(--u)}
  html,body{height:auto;overflow:auto}
  .stage{height:auto;min-height:100dvh;display:flex;flex-direction:column;gap:calc(24 * var(--u));
         padding:calc(24 * var(--u)) calc(20 * var(--u)) max(calc(24 * var(--u)),env(safe-area-inset-bottom))}
  .brand,.nav,.cta-nav,.headline,.sub,.actions,.logos{position:static;transform:none}
  .headline{white-space:normal}
  .headline span{display:inline}
  .logos{display:grid;grid-template-columns:1fr 1fr}
}
```
Height-query token sets (alternative or complement):
```css
:root{--h1:48px;--lede:15.5px;--hero-gap:85px;--stats-y:36px}
@media (min-width:1600px){:root{--h1:64px;--lede:18px}}
@media (min-width:1920px){:root{--h1:76px;--lede:20px}}
@media (min-width:2560px){:root{--h1:88px;--lede:22px}}
@media (min-width:901px) and (max-height:850px){:root{--h1:40px;--hero-gap:48px;--stats-y:24px}}
@media (min-width:901px) and (max-height:720px){:root{--h1:34px;--lede:14px;--hero-gap:32px;--stats-y:18px}}
@media (min-width:901px){html,body{height:100%;overflow:hidden}}
@media (max-height:560px){html,body{overflow:auto}}   /* safety valve */
```

---

## 3. Floating pill navigation

**What / when:** Navigation as a floating object rather than a bar. Variants: (a) **balanced three-part header**: logo disc left, links in a centred glass pill with the CTA *inside* it, an invisible spacer right so the pill is truly centred; (b) **frosted white pill** whose dark CTA hugs the right edge; (c) **solid white pill** with a three-dot active indicator; (d) **bottom dock** floating near the bottom of a framed hero; (e) **editorial text nav** with comma-separated links.

**Premium parameters**
- Header grid `1fr auto 1fr` keeps the centre column centred whatever the sides hold. Fixed `top:16px`, side padding `clamp(16px,4vw,64px)`.
- Glass pill `padding 6px`; links `8px 12px`, 14 px, 500, `rgba(255,255,255,.9)`; CTA inside the pill is white with black text plus an arrow-up-right.
- Frosted pill: `rgb(255 255 255/.7)`, `blur(12px)`, `1px solid rgb(255 255 255/.6)`, asymmetric padding `4px 4px 4px 24px` so the CTA sits flush. Active link semibold dark, others medium muted.
- White pill: height `clamp(44px, 5.2vw, 48px)`, `max-width 430px`, `0 4px 14px rgba(0,0,0,.16)`. Links at opacity .5, hover .75, active 1; active marker = three 3 px dots 5 px apart, 5 px from the bottom. Companion dark pill (`#28282a`, text `#c8c8c8`) for "Sign in". A circular white logo disc holds the mark at 72 %.
- Bottom dock: `bottom:40px`, centred, `rgb(255 255 255/.9)` + `blur(40px)`, `padding 6px`, `0 12px 40px rgba(0,0,0,.08)`; 36 px logo disc, 12 px semibold slate links, a white bordered CTA with a chevron; it enters after the hero copy.
- Editorial nav: 23 px text links separated by commas at 40 % opacity, hover .6, an underlined "Get in touch" (`text-underline-offset:2px`); logo 21 → 26 px tight-tracked with ® and a decorative ✳︎.
- Centre with the individual `translate` property so entrance keyframes on `transform` don't break it.

**Implementation**
```html
<header class="topbar">
  <a class="logo-disc liquid-glass" href="#" aria-label="Home">a</a>
  <nav class="nav-pill liquid-glass" aria-label="Primary">
    <a href="#" aria-current="page">Home</a><a href="#">Work</a><a href="#">Studio</a><a href="#">Journal</a>
    <a class="nav-cta" href="#start">Start a project <span aria-hidden="true">↗</span></a>
  </nav>
  <span class="topbar-spacer" aria-hidden="true"></span>
</header>
```
```css
.topbar{position:fixed;top:16px;left:0;right:0;z-index:50;display:grid;grid-template-columns:1fr auto 1fr;align-items:center;padding:0 clamp(16px,4vw,64px)}
.logo-disc{justify-self:start;width:48px;height:48px;border-radius:50%;display:grid;place-items:center;color:#fff;text-decoration:none;
  font:italic 400 24px/1 'Instrument Serif',serif}
.nav-pill{display:flex;align-items:center;gap:2px;padding:6px;border-radius:999px}
.nav-pill a{padding:8px 12px;border-radius:999px;font:500 14px/1 system-ui,sans-serif;color:rgb(255 255 255/.9);text-decoration:none}
.nav-pill .nav-cta{margin-left:4px;padding:8px 14px;background:#fff;color:#000;white-space:nowrap}
.topbar-spacer{justify-self:end;width:48px;height:48px}
@media (max-width:767px){.nav-pill{display:none}}

/* (c) three-dot active indicator on a white pill */
.nav-white{display:flex;align-items:center;justify-content:space-around;height:clamp(44px,5.2vw,48px);max-width:430px;flex:1;padding:4px 8px;
  border-radius:999px;background:#fff;box-shadow:0 4px 14px rgba(0,0,0,.16)}
.nav-white a{position:relative;padding:10px 12px;color:#2e2e2e;opacity:.5;text-decoration:none;font:500 clamp(13px,1.4vw,15px)/1 Inter,sans-serif;letter-spacing:-.01em;transition:opacity .2s}
.nav-white a:hover{opacity:.75}
.nav-white a[aria-current=page]{opacity:1}
.nav-white a[aria-current=page]::after{content:"";position:absolute;left:50%;bottom:5px;width:3px;height:3px;border-radius:50%;
  background:currentColor;translate:-50% 0;box-shadow:-5px 0 0 currentColor,5px 0 0 currentColor}

/* (d) bottom dock */
.dock{position:absolute;left:50%;bottom:40px;translate:-50% 0;z-index:30;display:flex;align-items:center;gap:4px;padding:6px;border-radius:999px;
  background:rgb(255 255 255/.9);-webkit-backdrop-filter:blur(40px);backdrop-filter:blur(40px);
  border:1px solid rgb(226 232 240/.4);box-shadow:0 12px 40px rgba(0,0,0,.08);animation:dock-in .7s cubic-bezier(.22,1,.36,1) .5s both}
@keyframes dock-in{from{opacity:0;transform:translateY(16px)}}
.dock a{padding:8px 14px;font:600 12px/1 Inter,sans-serif;color:#64748b;text-decoration:none}
.dock a:hover{color:#0a1b33}
.dock .dock-cta{background:#fff;color:#0a1b33;border:1px solid rgb(226 232 240/.6);border-radius:999px;box-shadow:0 1px 2px rgb(0 0 0/.05)}

/* (e) editorial text nav */
.nav-text{display:flex;font-size:23px;color:#000}
.nav-text a{color:inherit;text-decoration:none;transition:opacity .2s}
.nav-text a:hover{opacity:.6}
.nav-text .sep{opacity:.4;white-space:pre}
.cta-underline{font-size:23px;color:inherit;text-decoration:underline;text-underline-offset:2px}
@media (prefers-reduced-motion:reduce){.dock{animation:none}}
```
