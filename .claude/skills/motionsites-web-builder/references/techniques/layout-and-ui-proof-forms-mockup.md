# Layout & UI detail — trust cluster, chips, product mockup (techniques 6–8)

Full parameters and copy-paste implementation for the overlapping avatar trust cluster, selectable chip group, and in-page product UI mockup. Summary and selection guidance: layout-and-ui.md.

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

## 6. Overlapping avatar trust cluster with pill

**What / when:** A compact social-proof chip: three small "logo coins" overlap each other and tuck into the start of a pill that carries the claim. It sits above the headline. Use it on SaaS and AI heroes instead of a loose logo row.

**Premium parameters**
- Size token `--s: clamp(36px, 4.5vw, 42px)` (34 px at ≤420 px).
- Coins are **rings, not discs**: an outer dark ring (`#28282a`, `1px solid rgba(255,255,255,.4)`, `padding 5px`) around a white circle holding a black glyph at `0.34 × --s`.
- Overlap `margin-left: −0.42 × --s`; z-order 1 / 2 / 4; the pill sits at z 3 so the last coin overlaps it.
- Pill: same height and border, `margin-left: −0.42 × --s`, `padding-left: 0.58 × --s` so the text clears the coin; Inter 500, `#c4c2c3`, `clamp(12px, 1.4vw, 13.5px)`.
- Hover lift −2 / −4 / −2 px over .35 s. Margin below `clamp(16px, 2.5vh, 26px)`.
- Photo alternative: 3 × 32 px avatars, overlap −8 px, a 2 px ring in the page colour, + "7,000+ people already…" in 14 px muted. Cinematic alternative: a glass chip line ("Collaborating with …") over a row of partner names set in italic serif (24 → 30 px, gaps 48 → 64 px).

**Implementation**
```html
<div class="trust">
  <span class="coin"><span>A</span></span><span class="coin"><span>B</span></span><span class="coin"><span>C</span></span>
  <span class="trust-pill">Trusted by 2,000+ teams</span>
</div>
```
```css
.trust{--s:clamp(36px,4.5vw,42px);display:inline-flex;align-items:center;margin-bottom:clamp(16px,2.5vh,26px)}
.coin{position:relative;width:var(--s);height:var(--s);flex:none;border-radius:50%;padding:5px;
  background:#28282a;border:1px solid rgba(255,255,255,.4);transition:transform .35s cubic-bezier(.22,1,.36,1)}
.coin>span{display:grid;place-items:center;width:100%;height:100%;border-radius:50%;background:#fff;color:#111;font:700 calc(var(--s) * .34)/1 Inter,sans-serif}
.coin+.coin{margin-left:calc(var(--s) * -.42)}
.coin:nth-child(1){z-index:1}.coin:nth-child(2){z-index:2}.coin:nth-child(3){z-index:4}
.trust:hover .coin:nth-child(1),.trust:hover .coin:nth-child(3){transform:translateY(-2px)}
.trust:hover .coin:nth-child(2){transform:translateY(-4px)}
.trust-pill{position:relative;z-index:3;display:inline-flex;align-items:center;height:var(--s);
  margin-left:calc(var(--s) * -.42);padding:0 16px 0 calc(var(--s) * .58);border-radius:999px;
  background:#28282a;border:1px solid rgba(255,255,255,.4);color:#c4c2c3;font:500 clamp(12px,1.4vw,13.5px)/1 Inter,sans-serif;white-space:nowrap}
@media (max-width:420px){.trust{--s:34px}}
```

---

## 7. Selectable chip group with spring check and auto-height summary

**What / when:** A multi-select of service or interest pills in place of checkboxes. A selected chip turns dark and a check mark springs in; below the group a summary panel grows open ("You're asking about: A, B") with a CTA. For contact and enquiry heroes, onboarding and filters: it turns a form into a conversation.

**Premium parameters**
- Inactive: white, dark-green text (`#1C2E1E`), hairline border (`#F1F3F1`), hover tint `rgba(241,243,241,.55)`. Active: dark fill `#1C2E1E`, white text, very soft shadow `0 4px 6px rgba(2,44,34,.05)`.
- Check springs in: `cubic-bezier(.34,1.56,.64,1)` ~0.4 s, scale 0 → 1 with a slight rotate (Framer: `spring, stiffness 300, damping 20`).
- Summary: an empty-state hint (12 px italic, 50 %) swaps for a panel that expands to auto height (`grid-template-rows: 0fr → 1fr`, .4 s). Panel `#FAFBF9`, 1 px border, radius 16 px, uppercase 12 px CTA in a green accent `#4D6D47`.
- Copy: title 24 px medium tight ("What do you need?"), subtitle muted ("Select all that apply").
- `aria-pressed` on buttons, `aria-live="polite"` on the summary.

**Implementation**
```html
<fieldset class="chips">
  <legend>What do you need?</legend>
  <p class="hint">Select all that apply</p>
  <div class="chip-row">
    <button type="button" class="chip" aria-pressed="false">Branding<svg class="check" viewBox="0 0 24 24" aria-hidden="true"><path d="M20 6 9 17l-5-5"/></svg></button>
    <button type="button" class="chip" aria-pressed="false">Website<svg class="check" viewBox="0 0 24 24" aria-hidden="true"><path d="M20 6 9 17l-5-5"/></svg></button>
    <button type="button" class="chip" aria-pressed="false">Motion<svg class="check" viewBox="0 0 24 24" aria-hidden="true"><path d="M20 6 9 17l-5-5"/></svg></button>
  </div>
  <div class="summary" aria-live="polite">
    <p class="summary-empty">Please select services above.</p>
    <div class="summary-panel"><div><div class="summary-box">
      <span class="summary-text"></span><a class="summary-go" href="#contact">Let's go →</a>
    </div></div></div>
  </div>
</fieldset>
```
```css
.chips{border:0;margin:0;padding:0;color:#1C2E1E}
.chips legend{padding:0;font-size:24px;font-weight:500;letter-spacing:-.02em;margin-bottom:8px}
.hint{margin:0 0 32px;color:#738273}
.chip-row{display:flex;flex-wrap:wrap;gap:10px}
.chip{display:inline-flex;align-items:center;padding:10px 20px;border-radius:999px;cursor:pointer;font:500 15px/1 Inter,sans-serif;
  background:#fff;color:#1C2E1E;border:1px solid #F1F3F1;transition:background-color .2s,color .2s,border-color .2s,box-shadow .2s,transform .15s}
.chip:hover{background:rgb(241 243 241/.55)}
.chip:active{transform:scale(.96)}
.chip[aria-pressed=true]{background:#1C2E1E;color:#fff;border-color:#1C2E1E;box-shadow:0 4px 6px -1px rgb(2 44 34/.05)}
.chip .check{width:0;height:14px;margin-left:0;opacity:0;transform:scale(0) rotate(-45deg);
  fill:none;stroke:currentColor;stroke-width:3;stroke-linecap:round;stroke-linejoin:round;
  transition:width .35s cubic-bezier(.34,1.56,.64,1),margin-left .35s cubic-bezier(.34,1.56,.64,1),opacity .2s ease,transform .45s cubic-bezier(.34,1.56,.64,1)}
.chip[aria-pressed=true] .check{width:14px;margin-left:8px;opacity:1;transform:none}
.summary{margin-top:20px}
.summary-empty{margin:0;font-size:12px;font-style:italic;opacity:.5}
.summary.has .summary-empty{display:none}
.summary-panel{display:grid;grid-template-rows:0fr;transition:grid-template-rows .4s cubic-bezier(.22,1,.36,1)}
.summary-panel>div{overflow:hidden}
.summary.has .summary-panel{grid-template-rows:1fr}
.summary-box{display:flex;align-items:center;justify-content:space-between;gap:16px;padding:16px 20px;background:#FAFBF9;border:1px solid #F1F3F1;border-radius:16px}
.summary-go{color:#4D6D47;font-size:12px;font-weight:600;letter-spacing:.06em;text-transform:uppercase;text-decoration:none;white-space:nowrap}
@media (prefers-reduced-motion:reduce){.chip,.chip .check,.summary-panel{transition:none}}
```
```js
(function chipGroup(root) {
  const chips = [...root.querySelectorAll('.chip')];
  const summary = root.querySelector('.summary');
  const text = root.querySelector('.summary-text');
  const update = () => {
    const picked = chips.filter((c) => c.getAttribute('aria-pressed') === 'true').map((c) => c.textContent.trim());
    summary.classList.toggle('has', picked.length > 0);
    if (picked.length) text.textContent = `You're asking about: ${picked.join(', ')}`;
  };
  chips.forEach((c) => c.addEventListener('click', () => {
    c.setAttribute('aria-pressed', String(c.getAttribute('aria-pressed') !== 'true'));
    update();
  }));
})(document.querySelector('.chips'));
```
**Framer Motion variant:** the check uses `initial={{ scale: 0, opacity: 0 }} animate={{ scale: 1, opacity: 1 }} transition={{ type: 'spring', stiffness: 300, damping: 20 }}`; the summary swaps the hint for a `motion.div` inside `<AnimatePresence mode="wait">` with `initial={{ height: 0, opacity: 0 }} animate={{ height: 'auto', opacity: 1 }} exit={{ height: 0, opacity: 0 }}`.

---

## 8. In-page product UI mockup (app-window chrome)

**What / when:** Instead of a screenshot, the hero continues into a live-coded, realistic product window: traffic lights, a three-pane layout, believable content and an AI summary card. Crisp at any DPI, theme-able and animatable. For SaaS, email, dev tools and dashboards, directly under the hero (optionally after an OS-style menu-bar strip).

**Premium parameters**
- Window: radius 16 px, `1px solid rgba(255,255,255,.1)`, background `rgba(14,16,20,.9)` + `blur(40px)` so the page video glows through faintly.
- Title bar 40 px, traffic lights (12 px dots `#ff5f57`, `#febc2e`, `#28c840`), a centred 12 px title at 50 % white.
- Body: a fixed-height (~520 px) grid split 3 / 4 / 5 (sidebar / list / reader). The sidebar sits on `rgba(0,0,0,.3)` with hairline borders. Active row `rgba(255,255,255,.1)`, hover `.05`.
- Realism cues: believable senders and subjects, timestamps ("9:41 AM", "Yesterday", "Mon"), unread dots, counts, coloured label dots, a gradient avatar bubble, an attachment pill and an "AI summary" card with a sparkle in the accent.
- Optional OS menu-bar strip above it: 40 px, `rgba(0,0,0,.4)` + blur, hairlines top and bottom, 12 px items that progressively hide on small screens, a clock on the right.
- Entrance: `y 40` → 0 at ~1.1 s, after the hero copy.

**Implementation**
```html
<div class="app-window" data-reveal style="--y:40px;--d:1.1s">
  <div class="app-titlebar">
    <span class="tl" style="background:#ff5f57"></span><span class="tl" style="background:#febc2e"></span><span class="tl" style="background:#28c840"></span>
    <span class="app-title">Inbox</span>
  </div>
  <div class="app-body">
    <aside class="app-side">
      <button class="app-compose">✦ Compose</button>
      <a class="app-nav is-active">Inbox <b>12</b></a><a class="app-nav">Starred <b>3</b></a><a class="app-nav">Sent</a>
    </aside>
    <section class="app-list">
      <div class="app-row is-active is-unread"><div class="from"><span class="name">Product team</span><time>9:41 AM</time></div><div class="subj">Quarterly update</div><div class="prev">Here is what changed since the last review…</div></div>
      <!-- 5 more rows -->
    </section>
    <article class="app-reader">
      <div class="ai-summary"><b>✦ Summary</b> Three decisions need your input; the rest is informational.</div>
      <p>Hi all, a quick summary of the quarter…</p>
    </article>
  </div>
</div>
```
```css
.app-window{max-width:72rem;margin:0 auto;border-radius:16px;overflow:hidden;color:#fff;font-size:13px;
  border:1px solid rgb(255 255 255/.1);background:rgb(14 16 20/.9);-webkit-backdrop-filter:blur(40px);backdrop-filter:blur(40px)}
.app-titlebar{position:relative;display:flex;align-items:center;gap:8px;height:40px;padding:0 16px;border-bottom:1px solid rgb(255 255 255/.1)}
.tl{width:12px;height:12px;border-radius:50%}
.app-title{position:absolute;left:50%;translate:-50% 0;font-size:12px;color:rgb(255 255 255/.5)}
.app-body{display:grid;grid-template-columns:3fr 4fr 5fr;height:520px}
.app-side{padding:16px;background:rgb(0 0 0/.3);border-right:1px solid rgb(255 255 255/.1);display:flex;flex-direction:column;gap:4px}
.app-compose{margin-bottom:12px;padding:8px 12px;border:0;border-radius:8px;background:#fff;color:#000;font-weight:600;font-size:12px;text-align:left}
.app-nav{display:flex;justify-content:space-between;padding:6px 10px;border-radius:6px;color:rgb(255 255 255/.6)}
.app-nav.is-active{background:rgb(255 255 255/.1);color:#fff}
.app-list{border-right:1px solid rgb(255 255 255/.1);overflow:hidden}
.app-row{padding:12px 16px;border-bottom:1px solid rgb(255 255 255/.05)}
.app-row.is-active{background:rgb(255 255 255/.1)}
.app-row .from{display:flex;justify-content:space-between;font-weight:600}
.app-row time,.app-row .prev{color:rgb(255 255 255/.45);font-weight:400}
.app-row.is-unread .name::before{content:"";display:inline-block;width:6px;height:6px;border-radius:50%;background:#00d2ff;margin-right:6px;vertical-align:middle}
.app-reader{padding:24px;overflow:hidden;line-height:1.6;color:rgb(255 255 255/.8)}
.ai-summary{padding:12px 14px;border-radius:12px;background:rgb(164 244 253/.06);border:1px solid rgb(164 244 253/.15);margin-bottom:16px}
@media (max-width:767px){.app-body{grid-template-columns:1fr;height:auto}.app-side,.app-reader{display:none}}
```
The mockup is decorative: give the window `aria-hidden="true"` (or `role="img"` with a one-line `aria-label`) so screen readers don't wade through fake rows.
