# Type & text motion

Entrance choreography, headline effects, display type as image, animated numbers. What/when and premium parameters here; full code in the detail files at the end.

**Conventions.** Single-file, no build step, dark page unless stated. Shared tokens and helpers (paste once):
```css
:root{
  --ease-out-expo:cubic-bezier(.16,1,.3,1);
  --ease-out-quint:cubic-bezier(.22,1,.36,1);
  --ease-out-cubic:cubic-bezier(.215,.61,.355,1);
}
.sr-only{position:absolute;width:1px;height:1px;padding:0;margin:-1px;overflow:hidden;clip:rect(0,0,0,0);white-space:nowrap;border:0}
```
Golden rule: the **rest state is visible** — hide only through `animation-fill-mode: both` or a `.js` class, so a failed script never leaves a blank page (likewise script-created word spans in 3, final count-up value in HTML in 13). Every technique ships a `prefers-reduced-motion` path.

**Choosing:** 1 default hero entrance, 2 its production version; 3–4 assemble headlines, 5 accents one, 6–9 single-effect moves, 10 scroll-tied paragraph, 11–12 type as architecture, 13 animated numbers. Gradient text: one element per page; scroll reveal: one or two.

---

## 1. Staggered blur-rise load choreography (+ settle-zoom media)

**What / when:** The hero's first second: each element rises a few px out of a blur into focus in reading order (nav → eyebrow → headline → body → CTAs → proof) while background media settles from a slight zoom. The blur separates premium from a plain fade-up; the default hero entrance.

**Premium parameters**
- Blur-rise: `opacity 0, translateY(20–28px), blur(6–12px)` (optionally `scale(.98)`) → rest, **0.85–1.1 s**, `--ease-out-expo` or `cubic-bezier(.22,1,.36,1)`. Heavier variant: `blur(20px), y 40px`, 1 s ease-out.
- The nav comes **down** from `-10…-20px` (0.5–0.8 s); content comes **up**; secondary items may slide in sideways.
- Plain rise (no blur) for paragraphs: `y 20–24px`, 0.8–1 s. `filter: blur()` on huge text is costly, so keep blur for headline lines and a few chips.
- Media settle: `scale(1.12 → 1)` 1.8 s expo (images); `scale(1.05 → 1)` + fade 1.8 s (video).
- Proven timelines (start delays): cinematic glass — badge .4 → headline words (stagger .1) → sub .8 → CTAs 1.1 → stat cards 1.3 → partner strip 1.4 · minimal centred — headline 0 → sub .2 → CTA .4 (0.8 s, y 24) · bold left — tagline 0 → heading .2 → sub .4 → CTA row .6 → stats .8 (y 30) · editorial light — nav down 0.8 s, video settle 1.8 s, badge/eyebrow .2–.6 → heading .4–.8 → paragraph .7 → buttons .9–1.0 · tight technical — brand/nav/CTA 0 → headline .06 → sub .14 → CTAs .22 → logo strip .34 (fade only, 1.1 s), y 14 · nav-first — logo 0, links .10/.15/.20/.25/.30, nav actions .35/.40, title .4, description .5, primary .6, secondary .7 · two-line — line 1 .25, line 2 .42, bottom-left copy .70, bottom-right .85 · split hero — header fade-down −20 px, left copy rise 40 px 1 s, right visual `scale(.85 → 1)` 1.2 s at .3, logo strip .6.
- Rules of thumb: 80–200 ms between siblings, everything lands by ~1.5 s, the headline gets the longest duration, logos and fine print only fade.
- Gate on `document.fonts.ready` (1500 ms fallback) against mid-animation re-layout.

Code: detail A.

## 2. Fail-safe entrance system with a motion vocabulary

**What / when:** Production-grade technique 1: each element picks a *verb* (scale, soft-rise, mask, pop, button, side-slide, stat) and a delay; never stuck blank, and the `transform` is released after the animation so hover works. Rich single-file choreography, zero framework.

**Premium parameters**
- Duration 1.05 s, `cubic-bezier(.16,1,.3,1)`, delay from `--d` (default .08 s). The lede gets 1.25 s.
- Vocabulary: `in-scale` `opacity 0, scale(.84)` (logo, alternating nav items) · `in-soft` `translateY(14px)` · `in-mask` `translateY(40%)` inside an overflow-hidden line · `in-pop` `scale(.9) → 1.03 @70 % → 1` (badges) · `in-btn` `translateY(18px) scale(.94)` · `in-side` `translateX(22px)` (secondary CTAs) · `in-stat` `translateY(20px)` · `in-star` `scale(.2) rotate(-50deg) → scale(1.2) rotate(8deg) @65 % → rest`, 0.9 s (sparkle icon) · `in-em` `opacity .35, blur(4px)` → sharp, 1.2 s @ .72 s (italic accent words, technique 5).
- Example timeline: logo .08; nav items .16/.28/.40/.52 (alternating scale/soft); header CTA .34; badge .22; H1 line 1 .42, line 2 .62; lede .82; primary CTA .96; ghost CTA 1.10; stats 1.12/1.28/1.44.
- On `animationend` add `.is-in` (`animation:none` + final values), else held fill-mode `transform` overrides `:hover`. Ignore bubbled events from children (`<em>`).
- JS fallback: after two rAFs, if no animation is running or finished, force `.is-in` on everything.
- Masked headline lines need breathing room for descenders/italics: pad the clip box `.06em .15em .14em` (technique 4 adds an equal negative margin).

Code: detail A.

## 3. Word-by-word blur-in headline

**What / when:** Words arrive one after another, rising, overshooting slightly and focusing — an exhale. Best with large italic serif over video; on load for heroes, scroll-into-view for section headings.

**Premium parameters**
- Per word: `blur(10px), opacity 0, y 50px` → at 50 %: `blur(5px), opacity .5, y -5px` → `blur(0), opacity 1, y 0`. 0.7 s per word, ease-out, stagger 100 ms.
- Words are `inline-block` with `margin-right: .28em` (non-breaking spaces get eaten by tight negative tracking); real spaces between spans keep copy/paste and screen readers right.
- Container `display:flex; flex-wrap:wrap; justify-content:center; row-gap:.1em`. IntersectionObserver threshold 0.1, once.
- Pairs with italic serif display ~`clamp(56px,7vw,88px)`, `line-height:.8`, `letter-spacing:-.045em`.
- With an `<em>` word, hand-wrap `.bt-word` spans (`--i` inline) and call only the observer.

Code: detail A.

## 4. Split-text headline entrances

**What / when:** Headlines assembling line, word or letter by letter. Masked pull-up (type rising out of a slot) is the editorial move for giant/stacked uppercase; the character cascade feels like a sentence being written. `splitText()` here also serves technique 10.

**Premium parameters**
- Masked lines (hand-written): `translateY(110%) → 0` inside `overflow:hidden`, 0.7 s `cubic-bezier(.22,1,.36,1)`, delays `0.4 + i × 0.14 s`. Stacked display words at line-height .88–.92, e.g. right-aligned uppercase 600 at `clamp(2rem, 9vw, 9rem)`.
- Masked words: inner word `translateY(110%) → 0`, **1.2 s** `--ease-out-expo`, stagger **60 ms** (letter blocks) to **80 ms** (words); optional parent `scale(1.03 → 1)` over the same time.
- Soft rise (no mask): `y 20px + opacity`, stagger 80 ms, ~0.8 s.
- Character cascade: `translateX(-18px) + opacity 0` → rest, 500 ms per char, **30 ms** step, starts at 200 ms; subhead at 800 ms, CTAs 1200 ms.
- The mask needs breathing room: pad the clip box `.06em .15em .14em` with an equal negative margin, or descenders and italic overhangs get cut.
- Words unbreakable (`nowrap` wrapper); splitter recurses, keeping `<em>`/`<strong>`/`<br>` styling.
- `splitText(root, mode)`: `'words'` masked · `'chars'` cascade · `'plain'` bare word spans · `'plain-chars'`; idempotent, returns piece count. Char modes are `aria-hidden` with one clean `.sr-only` copy (letter spans get spelled out); word spans read fine.
- Trigger: hero on load + `.is-in` after first paint (double rAF); below the fold via IntersectionObserver (scroll.md, technique 1).

Code: detail A.

## 5. Serif-italic accent words inside a headline

**What / when:** One to three words switch to an italic display serif, a touch larger, muted — spoken emphasis, editorial voice, a reliable premium signal. Use whenever a headline has a natural key phrase.

**Premium parameters**
- Sans base: Inter 500, `letter-spacing:-.045em`, `line-height:1.12`. Accent: Instrument Serif italic 400 at `1.08em` (serif x-height is smaller), `letter-spacing:-.03em`.
- Accent colour is **muted, not brighter**: `#9a9a9a` on black, `#6F6F6F` on white, or `rgba(255,255,255,.6–.8)`. A contrasting hue also works (deep green `#336443` with sage `#85AB8B`).
- Inverse version: an all-serif headline (`line-height:.95`, `letter-spacing ≈ -.025em`) with the italic words greyed out.
- Tone-only variant: no italics, just `<em class="not-italic">` in the muted foreground.
- Optional sharpen-in: the accent starts at `opacity .35, blur(4px)` and focuses over 1.2 s after its line lands (.72 s) — the `in-em` verb of technique 2.
- Pairings: Inter + Instrument Serif; Poppins + Source Serif 4 italic; Barlow body with an all-italic Instrument Serif display; Playfair Display italic as the accent.

Code: detail B.

## 6. Gradient-clipped text: static metallic and animated shine sweep

**What / when:** **Metallic:** vertical two-stop gradient clipped to giant type, brushed steel lit from below (name-as-hero, section titles). **Shine sweep:** highlight travelling endlessly through one "magic" SaaS word. One gradient element per page.

**Premium parameters**
- Metallic: `linear-gradient(180deg, #646973 0%, #BBCCD7 100%)` (dark top → cool light bottom) on weight 900, uppercase, `line-height:1`, tight tracking.
- Sweep stops `dark 0 % → brand-dark 12.5 % → highlight 32.5 % → brand 50 % → brand-dark 67.5 % → dark 87.5–100 %`. First and last stops must match so the tile repeats seamlessly. `background-size:200% auto`, position `-200% → 200%`, 6 s linear infinite.
- Choose base stops for contrast with what's behind: on black use mid-greys or blues, not near-black.
- Optional grain inside the glyphs (surfaces-and-buttons.md, technique 8) makes the gradient feel printed; drop it ≤1024 px.
- Keep `color:transparent` with `-webkit-text-fill-color`; theme `::selection` readable; reduced motion parks sweep at 30 %.

Code: detail B.

## 7. Scramble / decode text (entrance + hover)

**What / when:** Characters resolve from random glyphs left to right, terminal-style: entrance for headlines, hover for nav/buttons. AI/tech/sci-fi brands, monospace.

**Premium parameters**
- Glyph set `A–Z a–z 0–9 !@#$%^&*()_+~|}{[]:;?><` (exact string in the code).
- Entrance: tick **25 ms**, reveal cursor advances **0.5 chars/tick**; up to **3** random glyphs run ahead of it and nothing beyond (the text "grows"). Spaces stay spaces. Line delays e.g. 200 / 500 / 700 / 1000 ms for four corner lines.
- Hover: everything scrambles, then resolves at **4 ticks per char**; unhover snaps back instantly.
- Use a **monospace** face: constant glyph widths mean zero jitter. Reserve each line's width (`display:inline-block; min-width: Nch`) so the growing entrance never reflows neighbours.
- Pair with a body paragraph that simply fades up (y 25 → 0, 0.9 s, `--ease-out-cubic`, 0.2 s delay).
- `.sr-only` copy carries the real text, animated element `aria-hidden`; reduced motion leaves text standing, hover does nothing.

Code: detail B.

## 8. Typewriter (zero-reflow caret, two-tone, depth-of-field lead-in)

**What / when:** "Assistant is speaking" hero or typed headline: blurred intro line above a sharp self-typing line with blinking caret, optional mid-sentence colour switch, then pills or a CTA. AI products, persona agencies, contact pages.

**Premium parameters**
- **35–38 ms/char**, start delay **400–600 ms**. The caret disappears when typing ends.
- Caret: `2px × 1.1em`, `currentColor` or the accent, `blink 1s step-end infinite`; `margin-right:-2px` cancels its own width so it never pushes a word to the next line.
- **Zero reflow:** untyped remainder rendered `color: transparent`, so final size and line breaks hold from frame one (no `min-height` hacks); `pre-wrap` supports `\n`.
- Two-tone: split at a character index (e.g. first ~60 % dark, the rest light), great over a split-tone background.
- **Depth-of-field lead-in:** the line above is the same size (`clamp(18px,4vw,26px)`, lh 1.33) with `filter: blur(4px)`, non-selectable: the eye racks focus onto the sharp line.
- Follow-ups: CTA at typing end + ~200 ms, or quick-reply pills independently at 400 ms (`opacity + translateY(8px)`, 0.4 s; white pills, hover inverts, outline pill copies an email — https/localhost only; exact pill CSS in detail B).
- Large contact-headline variant: 48 → 76 px, `line-height 1.08`, tight tracking.
- `.sr-only` full text + `aria-hidden` visual copy; reduced motion paints full text and still fires the done callback.

Code: detail B.

## 9. Rotating word slot (zero-reflow)

**What / when:** One word in a sentence cycles through alternatives ("A ___ based in …") in italic serif; also the preloader word. Personality without extra copy.

**Premium parameters:** interval **2 s** (sentence) / **900 ms** (preloader); enter `opacity 0, translateY(8px)` → rest in **0.4 s ease-out**, exit upward (preloader travels ±20 px). All words are stacked in one grid cell, so the slot is as wide as the longest word and the sentence never reflows. Rotator `aria-hidden` + `.sr-only` word list; no cycling under reduced motion. Single-element variant: `swapWord()` (WAAPI, code with 13 in detail C).

Code: detail B.

## 10. Scroll-linked word/char opacity reveal

**What / when:** Manifesto/About paragraph in large type starting at 15–20 % opacity, lighting up piece by piece with scroll. Highlight 2–3 key words in full foreground, the rest softer. One or two per page.

**Premium parameters**
- Start opacity **0.15** (words) / **0.2** (chars); end 1.
- Progress window `['start 0.8', 'end 0.2']`: 0 when the block's top hits 80 % of the viewport, 1 when its bottom reaches 20 %.
- Per-piece window `[i/N − 0.1, i/N + 0.05]` (soft overlap), or strict `[i/N, (i+1)/N]` for a crisper sweep (`before:0, after:1/N`).
- Type: words `clamp(1.5rem, 4vw, 3rem)`, 500, `letter-spacing:-1px`, lh 1.2; chars version centred, `max-width:560px`, `clamp(1rem,2vw,1.35rem)`, lh 1.625, a cool light tone (e.g. `#D7E2EA`) on near-black.
- Opacity-only, so no layout shift; pieces are inline spans, so line breaking stays natural.
- Needs `splitText()` (4): `'plain'` words, `'plain-chars'` chars. rAF-throttled passive scroll + resize; reduced motion = progress 1.

Code: detail B.

## 11. Giant display type as image

**What / when:** Type so large it becomes architecture: **ghost word** behind a cut-out subject (word between background and transparent subject — instant depth, poster composition) · **edge-to-edge wordmark** at hero top/bottom, often metallic (6), tiny superscript mark · **echo watermark**, hero line repeated huge and low-opacity behind a later section's cards · **scattered words**, a 3-word headline broken across the viewport with tiny stats in the gaps.

**Premium parameters**
- Ghost word: condensed heavy face (Anton-style), uppercase, `clamp(90px, 28vw, 380px)`, lh 1, `letter-spacing:-.02em`, nowrap, solid white on a saturated background, `top:18%`. Subject PNG anchored at the bottom (`object-fit:contain`, bottom centre), scaled ×1.68 desktop / ×1.25 mobile so it covers the letters' lower half. Z-order: background → word (2) → subject (3) → grain (50) → UI (60). Ghost word `aria-hidden`; subject carries the alt.
- Photographic variant: serif title `clamp(4.5rem,14vw,14rem)` / lh .78, width `min(94vw,1780px)`, `top: clamp(122px,19vh,205px)`, cream `#fdf1e1` over a landscape, with the subject cut-out at `bottom:5vh`.
- Wordmark: `19–26vw` (stepping 26 → 24 → 22 → 20 → 19vw by breakpoint), lh .85, `-.07em`, weight 500, superscript mark at `top:.65em; right:-.3em; .31em`. Name-as-hero: `14vw → 17.5vw`, 900 uppercase, portrait (280 → 520 px) centred at the bottom overlapping the name.
- Ghost watermark: `clamp(120px, 30vw, 521px)` uppercase condensed, `-4px`, `opacity .10`, radial-gradient fill via `background-clip:text`, centred +50 px below middle. Echo alternative: ~9rem/800/`-.05em`/lh .9, dropping to 3.5rem solid ≤1024 px.
- Scattered: words `14vw` mobile / `13vw`, lh .95, `-.04em`, lowercase, placed top-left / mid-right / lower-indented (exact positions, note, stats and rotated hairlines in detail C); bottom gradient to black.
- **Exact** full-width fit: measure and scale after `document.fonts.ready` (vw drifts with font metrics) via `fitToWidth()` (100 px probe, refits on resize/font load; element `inline-block; nowrap`). Pair with a 12-column bottom grid (8 word, 4 paragraph + CTA); animate with masked pull-up (4).
- Mobile: retest overlap at 375 px; root `overflow-x:clip` against vw horizontal scroll.

Code: detail C.

## 12. Geometric SVG wordmark assembly

**What / when:** Full-width wordmark of flat polygons; each slides up from below the SVG edge in cascade while the mark settles from a 3 % zoom, like type set in metal. Museum/institution/studio headers.

**Premium parameters:** each block `translateY(120 user units) → 0` + fade, **1.2 s** `--ease-out-expo`, stagger **60 ms** after 100 ms; parent `scale(1.03 → 1)` 1.4 s; stroke weight 14 units on a 100-unit cap height; letter gap ~66 units; fill `#111` on `#fcfcfc`. CSS `px` = SVG user units, so blocks start fully below the viewBox and are clipped (`overflow:hidden`). Letter recipes: **M** = two verticals + two diagonals meeting at the bottom centre; **A/V** = two diagonals + optional bar. The `<h1>` carries `aria-label` with the real word; the SVG is `aria-hidden`.

Code: detail C.

## 13. Count-up statistics & counter preloader

**What / when:** Stats roll up from zero when visible, each slightly later and longer (hero footers, proof bars, orbit centres). Plus a full-screen loader: 000 → 100 counter, cycling italic word, hairline progress bar, then the hero entrance.

**Premium parameters**
- easeOutCubic `1 − (1 − t)³`. In a row: duration `1500 + i × 80` ms, delay `480 + i × 90` ms, so counting starts as the row's entrance lands. Single big metric: 2 s.
- IntersectionObserver threshold 0.25, once. `font-variant-numeric: tabular-nums`; fixed decimals (`99.99`); prefix/suffix (`+`, `k+`, `%`, `ms`, `/7`, `M`) outside the animated digits; formatting via `Intl.NumberFormat('en-US')`.
- The **final value is in the HTML**, so no-JS users, crawlers and reduced-motion users see real numbers; JS resets to 0 just before animating.
- Compact proof bar: icon → value `clamp(18px, 2.2vw, 26px)` → muted label; 4 columns (code example shows 3) → 2×2 at ≤720 px. Big metric: `clamp(48px, 10vw, 96px)` weight 300 `-.04em`; label 13–15 px at 40 % white, `margin-top:16px`; columns stagger 0.15 s.
- Loader: **2.7 s** rAF counter, `padStart(3,'0')`; huge display-serif numerals bottom-right; words cycle every **900 ms** (y 20 → 0 → −20, via `swapWord()`); eyebrow top-left; 3 px gradient progress bar with glow; hold **400 ms** at 100, fade 0.6 s, then start the hero. Skip on repeat visits in the same session (`sessionStorage`) and under reduced motion; `role="status"`, `aria-label="Loading"`.
- Gate hero entrances on `.hero-go` so they play after the loader, not behind it.

Code: detail C.

---

## Detail Files

- `references/techniques/type-and-text-motion-entrances.md` (detail A) — implementation code for techniques 1–4, incl. `splitText()` and Framer/GSAP variants. Open with `muse.read` when building those entrances.
- `references/techniques/type-and-text-motion-headline-effects.md` (detail B) — implementation code for techniques 5–10. Open with `muse.read` when building those headline effects; technique 10 also needs `splitText()` from detail A.
- `references/techniques/type-and-text-motion-display-and-numbers.md` (detail C) — implementation code for techniques 11–13, incl. `fitToWidth()`, scattered words and `swapWord()`. Open with `muse.read` for display type, a constructed wordmark, stats, or a loader.
