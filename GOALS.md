# GOALS — development plan for any AI agent

*Created 2026-11-27. This file is the **plan** (what to do next and why). `AGENTS.md` stays authoritative for rules, and `HANDOFF.md` is the status log (what is done, how to test). If this file ever contradicts `AGENTS.md`, `AGENTS.md` wins.*

## How to use this file
1. Read `AGENTS.md`, then `HANDOFF.md`, then this file. Check the current `main` before changing anything.
2. Take the **first goal that is not done** and that the owner has not put on hold. Do one goal per branch and one Pull Request.
3. Keep the evidence labels honest: **MEASURED** means a real recording or test produced the number; **READ** means it was read from the code and never measured. Never present a READ item as a measured fact.
4. When you finish or learn something, update the goal's **Status** line and the *Evidence* section, then say so in your summary.

Status marks: `[ ]` not started, `[~]` in progress, `[x]` done, `[-]` dropped by the owner (do not implement or re-propose it; its evidence is kept).

## Rules that apply to every goal
- The owner is not a programmer and wants Arabic replies, **one clear step at a time**, with the expected output of every command and a place to stop (see `HANDOFF.md` section 1).
- Preserve gameplay, visuals, save compatibility and assets. Ask the owner before any change that touches saves, assets or the project structure.
- After ANY edit to `Project X.html`: `python tools/sync_src.py "Project X.html"`, then `... --check`, then `cd tests ; node run.js` (all cases must pass). Report only tests you actually ran.
- Patch style: a small Python script in `tools/patches/` that replaces one exact string, refuses unless it matches exactly once, makes a `.bak` (never `git add` it) and is idempotent.
- Do not rewrite `render` for speed. The evidence below shows it is not the main cost.


## Owner-directed UI visual identity — active workstream (2026-12-14)

**Owner-approved direction:** establish one coherent fantasy-RPG visual identity across the game's interface. This is a visual-design workstream, not a gameplay or architecture rewrite. Keep this section current as the owner reviews each stage.

### Visual references and how to interpret them

1. **Project X-phase15.html — Adventuring side panels only.** Use the side panels shown in the Adventuring area as the reference for panel craft: refined dark surfaces, layered navy/deep-blue tones, restrained cyan highlights, warm gold accents, crisp borders, readable headings, compact spacing, and clear hierarchy. Do not treat the entire Phase15 screen as the reference and do not copy its unrelated top bar, skill bar, layout, or other global UI wholesale.
   - The owner supplied this HTML reference in the conversation; it was not present in this branch's repository tree when checked. Do not assume it is available in the repo or substitute a different historical HTML build.
2. **Owner's fantasy-cavern UI screenshot (2026-12-14) — decorative language.** Use it for the more integrated, ornate direction: shaped/curved outer edges, layered and interlocking panel silhouettes, subtle organic foliage/crystal motifs at corners and edges, luminous cyan/teal accents, and restrained gold emphasis. The screenshot is a style reference, not a requirement to reproduce its exact dungeon layout or controls.
3. **Existing animated monster art — illustration language.** UI illustrations, small decorative motifs, and newly commissioned visual assets should feel compatible with the game's existing animated monsters: hand-crafted, colorful fantasy-game artwork, soft painterly forms, clean readable silhouettes, and coherent lighting. Do not replace, redraw, or regenerate existing monster sprites/animations merely to style the UI.

### Core visual principles

- **Palette:** deep navy / midnight blue / blue-teal surfaces; cyan or turquoise for active/focused states and magical light; warm gold for important, selected, reward, or premium details; readable cool-white text. Use gradients and glow sparingly and with purpose.
- **Panels:** elegant layered surfaces, fine borders, subtle inner highlights/shadows, shaped or gently curved edges, and consistent header treatment. A panel may use its own motif, but it must still belong to the same visual family.
- **Ornament:** botanical, crystal, stone, metal, or magical details may frame a panel where contextually appropriate. Keep corners and edges decorative rather than cluttering the content area. Avoid large ornamental elements that reduce usable space or readability.
- **Depth and overlap:** make selected surfaces feel integrated with the game world through restrained layering, edge treatments, and overlapping frames. Preserve clear z-order, separation, hit targets, and content boundaries; never let ornament obscure controls or text.
- **Typography and density:** maintain strong heading/body/metadata hierarchy, legible contrast, consistent spacing, and compact but breathable layouts. The interface should look rich, not noisy.
- **Interaction states:** active, hover, focused, disabled, selected, and progress states must be distinct and consistent. Motion and glow should be subtle, purposeful, and performant.
- **Contextual variation:** do not stamp one identical frame on every tab. Adapt motifs to the section while retaining the same palette, border quality, lighting, depth, and overall craft. Examples: leaves/natural textures for Farming; water/ripples for Fishing; ore/stone/crystal for Mining; crafted metal for Blacksmith; leather/wood/textile details for relevant professions; arcane symbols for Arcana/Alchemy; adventure/stone/monster motifs for Adventuring.
- **Monster-art compatibility:** motifs should complement the game's animated-creature art style rather than introduce an unrelated photorealistic, flat corporate, or generic glassmorphism style.

### Explicit non-goals and guardrails

- Do not apply a blue glassmorphism treatment as the default visual language. The desired look is illustrated, layered, ornate, and game-native, not translucent blue glass cards everywhere.
- Do not make every panel identical or copy the Phase15 Adventuring layout into every tab.
- Do not redesign the whole game screen just because Phase15 is a reference for side-panel styling.
- Do not change gameplay logic, progression, XP, inventory data, saves, item IDs, navigation behavior, or panel functionality as part of a visual-only task.
- Do not remove, replace, or regenerate existing art assets or monster animations without explicit owner approval.
- Do not sacrifice readability, responsive behavior, performance, or usable space for decoration.
- Do not introduce a new design framework, dependency, or broad architectural rewrite for this visual workstream.

### Staged implementation plan

Work incrementally. Each stage is a checkpoint; show the owner a built version and wait for their feedback before moving to the next stage.

1. **Reference audit and visual foundation**
   - Inspect the current branch and current implementation before editing.
   - Identify the exact Adventuring side-panel details from the Phase15 reference and compare them with the supplied cavern screenshot and existing animated monster artwork.
   - Define reusable visual tokens/patterns for surfaces, borders, corner ornaments, highlights, typography, spacing, and interaction states. Keep this foundation lightweight and compatible with the existing code.
   - Record which elements are reference-derived and which are contextual design choices.
2. **Character and Inventory panel pilot**
   - Continue with the current Character and Inventory side-panel work as the first pilot.
   - Bring their colors, precision, borders, headers, depth, and ornamentation into the shared visual family.
   - Adapt the details to each panel's content; do not force a one-to-one copy of Adventuring.
   - Preserve all existing controls and behavior. Build and test this pair, then stop for owner review.
3. **Other side panels and game tabs**
   - Apply the approved visual language to the remaining panels/tabs in small groups, one panel or one coherent group at a time.
   - Give each section contextual motifs while preserving shared visual tokens and predictable interactions.
   - After each group: build, inspect the affected screens, verify controls/navigation, and wait for owner approval before proceeding.
4. **Global navigation and supporting UI**
   - Only after panel styling is approved, harmonize top/bottom/side bars, buttons, tabs, cards, tooltips, notifications, progress displays, and settings with the same visual language.
   - Keep existing ordering, labels, XP/level information, and user-approved layout behavior unchanged unless the owner separately requests a change.
5. **World integration and final polish**
   - Refine outer frames, corner/edge ornamentation, layered transitions, and contextual decorative details so UI feels integrated with the game world.
   - Check desktop and narrow/mobile layouts, contrast, text clipping, click targets, layering, animation smoothness, and performance.
   - Remove visual inconsistencies without flattening the identity of individual sections.

### Required workflow and acceptance criteria

- Work only on the owner-designated UI branch (currently ui-skin-redesign-v3); never commit these changes directly to main.
- Keep a recoverable checkpoint/backup before risky edits. Use small, reviewable commits and never overwrite unrelated owner work.
- Prefer isolated CSS/style changes. Touch JavaScript only when a visual state cannot be achieved otherwise, and then preserve the existing behavior and explain why.
- Do not begin the next panel/group until the owner has tested and approved the current one.
- For every checkpoint, provide the owner with one clear PowerShell step at a time, the expected output, and a clear stopping point. The owner tests the built HTML in Chrome and reports what feels right or wrong.
- Acceptance for each checkpoint: the intended style is visibly closer to the approved references; the panel remains readable and uncluttered; all existing controls and navigation still work; no unrelated screen regresses; the build succeeds; and any tests actually run are reported honestly.
- A screenshot or HTML reference is visual guidance, not permission to change the game's structure or functionality.
- **Current recorded checkpoint (2026-12-14):** Character/Inventory native-panel test was built locally after removing the later blue-glass CSS overrides. The owner clarified that Phase15 refers only to the Adventuring side panels' visual style, not the entire game UI. The owner then approved the broader illustrated, ornate, layered direction described above. The next implementation action is to review the current Character and Inventory test against this clarified direction, then continue one checkpoint at a time.

---

## Goals, most important first

### G1 — Cheaper Farm screen: CSS animations   `[-]`
**DROPPED by the owner on 2026-11-27.** The patch was never applied to `Project X.html`; do not apply `perf_p1_css.py`, do not change the weather shimmer or the ripe-plot hop, and do not propose this again unless the owner asks. The text below is kept only as a record of what was found.

**Why (MEASURED):** on the idle Farm screen, continuous CSS animations cost about 60% of the busy time (see Evidence). Two animations are responsible and they are independent:
- Weather banner shimmer `.v4wx:before` (`wxSheen`, animates `background-position`, never stops): causes Layerize and Paint (132 ms and 112 ms per 10 s, down to about 7 ms and 2 ms when disabled).
- Ripe plots `.plot.ripe` (`v4ripe`, infinite hop): causes Recalculate style and Pre-paint (about 150 ms and 70 ms per 10 s, down to about 4 ms and 5 ms when limited to 3 hops).

**Change:** `tools/patches/perf_p1_css.py` disables the shimmer (`animation:none`) and makes the ripe hop run 3 times instead of forever. The gold outline and the "Harvest" label stay as the permanent ready signal. `will-change:transform` was tried and did **not** help: do not use it.
**Tasks:**
- [ ] Apply the patch, run `sync_src.py`, `--check` and the test suite.
- [ ] Look at the Farm tab in a browser: ripe plots hop 3 times then stop; the weather banner looks normal.
- [ ] Re-record the same scenario (see "How to measure") and put the new numbers in Evidence.
- [ ] Find out (READ, unverified) whether the hop plays again every time the owner returns to the Farm tab, and tell the owner.
- [ ] Check the other infinite animations on this screen when their state is active (not measured yet): `.farm-wetsoil:after` (`wfSheen`), `.plot.pest` (`v4pst`), weather overlays inside `#grid` (`wxDrizzle`, `wxMist`, `wxWind`). Only change one if a recording shows it matters.

**Done when:** Recalculate style, Layerize and Pre-paint are each under about 10 ms per 10 s idle on the Farm screen, the suite passes, and the owner has seen the result.
**Owner decision:** dropped (2026-11-27). Nothing was changed in the game.

### G2 — Light build for publishing   `[x]`
**Why (READ):** `Project X.html` is about 50 MB; about 48 MB are 530 base64 images (367 WebP, 153 PNG, 10 JPEG) and the code is about 2 MB. Base64 is about a third larger than the real files, and the whole file must download and parse before the game starts. On a phone or a slow connection this is the biggest cost at first load. Not measured yet.
**Change:** add an `--external-assets` mode to `tools/build.py` that writes a **second** output (never `Project X.html`) referencing the files already in `src/assets/embedded/`. The canonical file and the `sync_src.py --check` invariant stay untouched.
**Prerequisite:** the `rpg-icon-autofit` script (search `isData` and `measure(`) only handles hrefs that start with `data:image/` and reads pixels through a canvas (`getImageData`). With external files it would silently stop fitting icons, and on `file://` the canvas is tainted (it works on GitHub Pages). Handle and test this first.
**Tasks:**
- [x] Make `rpg-icon-autofit` work with external images, or prove it is not needed.
- [x] Add the build mode and test the light build over `http` as well as `file://`.
  - **MEASURED (2026-12-02, local `python -m http.server`, headless Chromium, no throttling, same synthetic mage save):** the light build boots from `http://` and behaves like the canonical file: 19/19 tab views render, `data-fit` counts equal tab by tab (331 in both), 0 broken images, 0 page errors, 80 requests all HTTP 200 (canonical: 1 request). Load to the `load` event: 0.51 s light vs 0.93 s canonical on localhost.
- [x] Measure first load (DevTools Network + Performance, with throttling) for both builds.
  - **MEASURED** (Chrome on Windows, `http://localhost` server, Network tab, Fast 4G, cache disabled, 3 runs each): first load of the light build 3.7 MB, 87 requests, DOMContentLoaded 4.27-4.47 s; canonical file 50.1 MB, 406 requests, DOMContentLoaded 53.00-56.67 s.
  - **MEASURED** (stopwatch by hand, accuracy about 1 s, from the first appearance of the Start button to the Farm screen, 3 runs each): light build 2.86 / 3.45 / 3.31 s; canonical file 3.99 / 4.27 / 4.61 s. The canonical file shows the game while still downloading, so the big gap applies to download completion, not to time until the player can play.
  - **NOT MEASURED:** a real internet connection, CPU 4x slowdown, classes other than mage.
- [x] Enable GitHub Pages (owner approved 2026-12-02).
  - Live: **https://yusssfeee.github.io/RPG-GAME/** via `.github/workflows/pages.yml`. First run failed at `deploy-pages` because Pages was not enabled; after the owner set Settings -> Pages -> Source: GitHub Actions, the next run succeeded and serves `index.html` (2,088,226 bytes).
  - **MEASURED (2026-12-02, live site, headless Chromium, same synthetic mage save):** boots, 19/19 tab views render, `data-fit` 331 (identical tab by tab to the canonical file), 0 broken images, 0 page errors, 80 requests all HTTP 200; load event 3.19 s from this machine.

﻿**Status (2026-12-02): DONE and published.** Live at https://yusssfeee.github.io/RPG-GAME/ (workflow `.github/workflows/pages.yml`, merged in PR #27). Verification is behavioural, not pixel screenshots: `data-fit` counts, image loading and page errors are identical to the canonical file across all 19 tabs on `file://`, on a local `http://` server, and on the live site. Merged earlier: PR #16 (`--external-assets` + `src/icon-fit.json`), PR #17 (`--assets-prefix`), PR #18 (whitelist `[A-Za-z0-9_./-]` for the prefix).
**How to use:** `node tools/measure_icons.js` regenerates `src/icon-fit.json` (run it again whenever icons change, otherwise the table goes stale). `python tools/build.py . out.html --external-assets [--assets-prefix=img]` writes the light file; the images folder (a copy of `src/assets/embedded/`) must sit where the prefix points. `Project X.html` and the `sync_src.py --check` invariant are untouched.
**MEASURED** (Chromium via Playwright, mage save, one run unless noted):
- Light HTML 2.00 MB vs 50062526 chars for the canonical file (HTML only; images load separately).
- Canvas read of an external image on `file://` fails with `SecurityError`, so live measuring cannot work there; hence the pre-measured table.
- Icon cache has 224 entries after boot, unchanged across all 19 tabs, identical in 2 runs. 223 map to image files; 1 is a hand-written `data:` image (`00-sprite-pack-part-1.js` line 7) that keeps live measuring.
- `data-fit` counts equal canonical vs light in all 19 tabs (`file://`), and on the start screen with `--assets-prefix=img` built outside the repo (30 fitted / 46 not, 0 broken images, 0 errors).
- Default build byte-identical to canonical; 29/29 tests pass (they run on `Project X.html`, not on the light build).
**NOT MEASURED:** load time on a real internet connection; real phones; desktop Chrome (only Chromium); classes other than mage; icons that appear during fights; why the light build's icon cache holds 28 entries instead of 224 (fit counts are equal, so it may be harmless, unverified); browser load with `--assets-prefix=./assets`; bot 'possible issues' never expanded.
**Corrections:** the `isData` length threshold is 40 (not 400); there are 19 tabs (not 20).

**Done when:** the light build plays the same as the canonical file (screenshots of the tabs match) and first-load size drops from about 50 MB to a few MB for the HTML. **Done 2026-12-02:** equivalence was proven by identical `data-fit` counts, image loading and page errors on all 19 tabs (not by pixel screenshots); HTML drops to 2.0 MB with images loaded separately.

### G3 — Stop needless loops and timers   `[ ]`
**Why (READ for the design, MEASURED for the size):** 15 `setInterval` calls are never cleared (90, 150, 150, 300, 300, 450 ms among them) and 4 `requestAnimationFrame` loops run forever: `loop`, `fishMotion` (even outside the fish tab) and two goblin `tick` functions (even outside fights). Together about 90 to 140 ms per 10 s, roughly 3% of one core on the owner's desktop; the number varies between recordings (the `loop` self time was 36, 87 and 73 ms). The effect should matter more on phones.
**Tasks:**
- [ ] Run `fishMotion` only while a school exists and the goblin ticks only during fights.
- [ ] Pause timers while `document.hidden`; slow down or make event-driven the 90 and 150 ms intervals (gain-feed `check`, farm water `watch`, goblin death `clean`).
- [ ] Measure before and after with `CPU: 4x slowdown` to approximate a phone.

**Done when:** the loops are idle when their screen is not shown, the suite passes, and the 4x-slowdown recording shows less busy time.

### G4 — Save hardening, same format   `[~]`
**Why (READ):** `save()` serialises the whole state at about 75 call sites and every 10 s; write errors are swallowed by `catch(e){}`, so a full or blocked storage fails silently and the player thinks progress was saved; slot 1 is written twice (`tinyacre-save-slot-1` and the legacy `tinyacre-save`); `localStorage` is easily cleared by the browser.
**Tasks:**
- [x] Show a visible warning when `localStorage.setItem` fails.
  - 2026-12-02: `save()` now calls `saveWarn()` on failure and `saveWarnClear()` on success. A fixed banner `#save-warn` (role=alert, below the header) says the progress is not being saved and offers Retry/Dismiss; Retry calls `save()` again. Save format, slot keys and the double write of slot 1 are untouched (patch `tools/patches/g4_save_warning.py`; `src/` rebuilt and verified byte-identical). New test `save.failure-warning` blocks `Storage.setItem`, asserts the banner, then asserts Retry clears it and the slot is written. MEASURED: the new case passes in 6.5 s; full suite 31/31.
- [x] Add export and import of a save file.
  - 2026-12-02: `saveFileText(n)` builds a JSON file `{app:'tinyacre-save-file',version:1,slot:n,exportedAt,data}` around the unchanged slot JSON; `exportSaveFile(n)` downloads it as `tinyacre-slot-N-YYYY-MM-DD.json`; `importSaveFile(text,n)` validates (JSON, 12 plots, known class) and writes the slot (and the legacy slot-1 key). The campaign slot screen has **Export** on every saved slot and **Import** on all five slots (Import replaces the slot only after a confirm). Channel: `#rpg-slot-file` (hidden `<input type=file>`). Patch: `tools/patches/g4_save_export_import.py`; `src/` rebuilt and verified byte-identical.
  - New test `save.export-import`: 5 Import buttons + Export on the saved slot, round trip slot 1 → 3 is byte-identical, and non-JSON / too-few-plots / bad-slot files are refused. MEASURED: passes in 6.2 s.
- [ ] Coalesce bursts of `save()` into one write.
- [ ] A `saveVersion` field only together with a migration for old saves, plus a fixture of an old save in `tests/` that must load.
- [ ] The double write of slot 1: **ask the owner first**.

**Done when:** a failed write is visible to the player, an exported save re-imports identically, and old saves still load.

### G5 — Performance regression test   `[x]`
Add a Playwright case in `tests/` that loads a synthetic save, stays on the Farm tab for 10 s and records numbers (number of `render` calls, long tasks, style recalculations). Store the baseline in `tests/README.md`. This also covers part of the "differential trace" prerequisite of step 3.3. **Done when:** a future change that brings back an infinite animation or a hot loop makes the case fail or print a clearly worse number.
**Status (2026-12-02):** `tests/cases/perf.js` (case `perf.farm-idle`) is merged on `main` and now checks the **running CSS animations** instead of a timer. The idle Farm tab must run exactly `wxSheen x1` + `v4ripe x12` (13 running, `document.getAnimations()`), checked by polling up to 15 s. MEASURED (headless Chromium, `file://`, one machine): the old `RecalcStyleDuration` check could NOT see a genuinely added infinite animation, because a real second animation on the same 12 plots cost under 0.02 s of recalc (healthy 0.146 s; +transform 0.157 s; +background-position 0.143 s per 10 s; old limit 0.30 s). Earlier 0.323-0.328 s readings were not reproduced and their injection is unknown; an `!important` injection on `.plot` *replaces* `v4ripe` (the game's own rule has no `!important`), which is why such "broken" builds passed. The new check: PASS on the healthy file (6 s), FAIL on builds that add `zzspin`/`zzbg` on 12 plots and on a build that replaces `v4ripe` (21 s each). Full suite 30/30 passed under `--jobs 3`. **Closed as done for the part that can work:** "a returning infinite animation makes the case fail" holds for CSS animations. Deliberately NOT covered, because measuring them proved useless or impossible: `render`-call counts and long tasks (earlier evidence: no discrimination), and JS `requestAnimationFrame` loops (invisible to `getAnimations()`), other tabs, other machines, CI. If a hot-loop guard is wanted later, it needs a different mechanism and a new goal.

### G6 — Step 3.3: nested wrappers into ordered hook lists   `[ ]`
`render` is wrapped 14 times and `foeDown` 11 times by stacked patches. This helps maintenance, not speed, and it is the riskiest goal because it touches combat, so it comes **last** and only after G5. Follow `HANDOFF.md` for the exact plan. Farming and barn logic is untested (`HANDOFF.md` section 6): add tests before changing it.

### G7 — Housekeeping   `[ ]`
Small, independent, low risk. Ask the owner before editing `AGENTS.md` (it is authoritative).
- [x] Confirm `.gitignore` contains `.env` (there is no `.env` today; this is a cheap precaution).
- [ ] Add a GitHub Actions workflow that runs `sync_src.py --check` and the test suite on every Pull Request (free for public repositories). Feasibility with Playwright in CI is not verified: design it and test it on a branch.
- [x] In `AGENTS.md` replace the fixed "29 cases" by "all cases must pass" and fix the title "RGP-GAME" to "RPG-GAME".
- [ ] Add a repository description and topics, and review or close the open Pull Requests.
- [ ] Test the game on a real phone (touch, button size, performance).

## Evidence (all MEASURED unless marked)
Method: owner's Chrome on Windows, DevTools > Performance, Farm tab idle for 10 s, 12 ripe corn plots, file opened from disk. Values are self time in ms per recording; "busy" excludes the profiler's own overhead. "n/v" means the row was not among the visible top rows. Recordings vary by tens of ms, so treat differences under about 20% as noise. One recording per condition.

| Condition | Recalc style | Layerize | Pre-paint | Paint | Commit | Busy |
|---|---|---|---|---|---|---|
| Baseline | 171 | 132 | 71 | 112 | 66 | ~816 |
| All animations and transitions off | 3.6 | 5.8 | 4.6 | n/v | 18 | ~235 |
| `#grid` animations off | 32 | 122 | 18 | 98 | 25 | ~498 |
| `#grid` + `#v4wx` + `#wf-layer` off | 3.1 | 5.9 | 4.3 | n/v | 17.6 | ~228 |
| `#v4wx` only off | 150 | 7.9 | 73 | n/v | 29 | ~614 |
| `.plot.ripe` only off | 33 | 123 | 16.8 | 98.5 | 28.5 | ~511 |
| `#v4wx` off + `will-change` on ripe | 134 | 7.0 | 67 | 2.4 | 32 | ~495 |
| `#v4wx` off + ripe hop limited to 3 (the G1 change) | 3.6 | 5.0 | 4.5 | n/v | 20 | ~290 |

What this shows:
- The 250 ms `render()` is not the main cost: `render` itself was about 10 ms per 10 s, and with all animations off Layerize stayed at about 6 ms while `render()` kept running.
- Layerize and Paint come from the weather shimmer; Recalculate style and Pre-paint come from the ripe hop.
- The last row was recorded after the hop had finished, so it measures the steady idle state. The first seconds after a plot ripens cost what the baseline did.
- The animations in `#wf-layer` (water effects) are one-shot (`forwards`) and were not a measured cause.

READ only (code reading, line numbers of 2026-11-27 will drift, search by name): 15 never-cleared `setInterval`, 4 permanent `requestAnimationFrame` loops (`loop` about line 1675, `fishMotion` 2260, goblin `tick` 7027 and 7527), 15 `MutationObserver`s, 133 `@keyframes` and 59 `infinite` animations in total, the icon-autofit script limited to `data:image/` (about line 6878), and the save behaviour described in G4.

## How to measure (same method every time)
1. Open `Project X.html` in Chrome from disk, press Start, then Continue, and open the **Farm** tab with the same save. Do not touch the page.
2. F12 > **Performance**: press Record, wait 10 s, press Stop.
3. Open **Bottom-up**, sort by **Self time** (descending) and read the top rows. Subtract "Profiling overhead" to get busy time.
4. To test an idea without editing the game, paste a style rule in the **Console** (reload with F5 to undo), for example:
   `document.head.appendChild(Object.assign(document.createElement('style'),{textContent:'#v4wx::before{animation:none!important}'}))`
5. For a phone-like run set **CPU: 4x slowdown** in the Performance settings.
6. Compare only recordings made the same way, on the same screen and save. Say how many recordings you made.
