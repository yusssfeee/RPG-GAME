# UI Skin Roadmap — RPG Visual Identity

> **Purpose:** This is the canonical, AI-readable plan for the visual redesign of the RPG game's interface. It records the owner's approved references, visual goals, implementation stages, constraints, and review process. Update this file as work progresses. Do not treat it as permission to change gameplay or functionality.

## 1. Overall vision

Create a coherent, polished fantasy-RPG visual identity across the whole game UI. The interface should feel like part of the illustrated game world: layered, ornate, atmospheric, and compatible with the visual style of the animated monsters.

The goal is **inspired consistency, not identical panels**. Each game section may have its own contextual details, but all sections should clearly belong to the same game.

## 2. Owner-approved visual references

### Reference A — `Project X-phase15.html`: Adventuring side panels only

Use the side panels shown in the Adventuring area of this HTML build as the reference for panel styling and craft:
- Dark, refined navy and deep-blue surfaces.
- Restrained cyan/blue highlights and warm gold accents.
- Fine, crisp borders and clean panel edges.
- Clear, readable headings and text hierarchy.
- Compact, organized content with balanced spacing.
- Carefully controlled depth, highlights, and shadows.

**Scope clarification:** Phase15 is a reference only for the **Adventuring side panels' visual language**. It is not a reference for copying the entire screen, global navigation, skill bars, layout, or unrelated UI wholesale. The owner supplied this HTML file in the conversation; it was not found in the repository tree during the latest audit. Do not assume it exists in the repository or silently substitute another build.

### Reference B — Owner's fantasy-cavern UI screenshot (2026-12-14): ornamental integration

Use the screenshot as inspiration for:
- Organic, curved, shaped outer edges rather than plain rectangular boxes everywhere.
- Layered and interlocking panel silhouettes that feel integrated with the game frame.
- Decorative corner and edge treatments.
- Subtle foliage, vines, leaves, crystals, and magical environmental motifs.
- Deep blue/cyan/teal atmosphere with selective gold emphasis.
- An immersive, visually rich composition while keeping the central content legible.

The screenshot is a style reference, not a request to reproduce its exact dungeon scene, screen layout, control arrangement, text, or measurements.

### Reference C — Existing animated monster art: illustration compatibility

New UI illustrations, icons, decorative assets, and ornamental motifs should harmonize with the game's animated monster art:
- Hand-crafted fantasy-game illustration.
- Colorful but controlled palette.
- Soft painterly forms and clean readable silhouettes.
- Consistent lighting, material highlights, and visual weight.
- A playful/adventurous game-art sensibility.

Do not redraw, replace, or regenerate existing monster sprites or animations merely to style the interface. Use existing game art as a style guide, not as permission to alter those assets.

## 3. Visual design principles

### Palette and lighting
- Main surfaces: midnight navy, deep blue, blue-teal.
- Magical/active accents: cyan, turquoise, cool blue.
- Important emphasis: warm gold, used selectively.
- Text: readable cool white and softer blue-white secondary text.
- Gradients, glows, bloom, and shadows should be restrained and purposeful, not applied indiscriminately.

### Panels and frames
- Use layered surfaces, fine borders, subtle inner highlights, controlled shadows, and gently shaped or curved edges.
- Use consistent header treatments, title alignment, spacing, and border quality.
- Allow panels to have distinct silhouettes and contextual ornaments while retaining a common design language.
- Avoid generic translucent blue glass cards as the default treatment.

### Ornament and world integration
- Use decorative elements around panel edges and corners: foliage, vines, crystals, stone, metal, runes, or magical motifs where appropriate.
- Keep decoration at the perimeter or in reserved spaces; do not obscure text, controls, item art, or gameplay.
- Make panels feel attached to the surrounding game frame through layering and overlap, but preserve clear content boundaries and predictable z-index behavior.
- Decoration must not reduce usable content space excessively.

### Typography, layout, and readability
- Maintain clear hierarchy between titles, labels, body text, metadata, and values.
- Preserve legibility, contrast, comfortable spacing, and compact information density.
- Avoid clutter, excessive ornament, overly bright outlines, and excessive glow.
- Preserve responsive behavior and usable hit targets.

### Interaction and motion
- Keep active, hover, focus, selected, disabled, and progress states visually distinct.
- Use small, purposeful transitions and restrained glow.
- Avoid animations that distract from gameplay or harm performance.
- Maintain keyboard and pointer usability where already supported.

### Contextual styling — shared identity, different personalities
Do not copy one frame onto every section. Adapt details to the activity:
- Farming: leaves, roots, crops, natural wood, and earthy details.
- Fishing: water, ripples, aquatic details, and cool highlights.
- Husbandry: animals, pasture, natural materials.
- Mining: stone, ore, metal, and crystal facets.
- Woodworking/Carpenter: carved wood, grain, and crafted joinery.
- Cooking: warm culinary details, cookware, herbs, and food motifs.
- Blacksmith: forged metal, anvils, rivets, and controlled ember/gold accents.
- Leather/Tailor: stitched leather, fabric, thread, and textile details.
- Arcana/Alchemy: runes, potions, magical symbols, glass vessels, and luminous reagents.
- Adventuring: stone, dungeon, monster, treasure, and exploration motifs.
- Character/Inventory: equipment/material cues appropriate to the content, framed by the shared visual language.

These are design directions, not a requirement to add literal clip-art or large illustrations to every panel.

## 4. Explicit non-goals and guardrails

- Do not turn the whole UI into generic blue glassmorphism.
- Do not make every panel identical or copy the Phase15 Adventuring layout into every tab.
- Do not redesign unrelated parts of the screen when only a panel's styling is in scope.
- Do not change gameplay logic, progression, XP calculations, inventory data, saves, item IDs, navigation behavior, or panel functionality during visual-only work.
- Do not remove, replace, or regenerate existing art assets or monster animations without explicit owner approval.
- Do not introduce a new framework, dependency, or broad architecture rewrite for styling convenience.
- Do not sacrifice readability, responsive behavior, performance, accessibility, or usable space for decoration.
- Do not infer missing requirements from screenshots; ask the owner when a structural or functional decision is genuinely necessary.

## 5. Staged implementation roadmap

Work in small checkpoints. Build and show the owner each checkpoint. **Stop and wait for the owner's review and approval before moving to the next stage or panel group.**

### Stage 0 — Audit and reference alignment
- [ ] Inspect the current branch, source files, styles, and current rendered UI before changing anything.
- [ ] Identify the exact Adventuring side-panel visual details in the Phase15 reference available to the owner.
- [ ] Compare those details with the owner's cavern UI screenshot and existing animated monster art.
- [ ] Identify existing style tokens, panel components, CSS entry points, and any legacy overrides.
- [ ] Record the current UI baseline and create a recoverable checkpoint before risky edits.
- [ ] Separate shared visual tokens from section-specific decoration.
- **Exit condition:** a clear map of what should be shared, what should vary by section, and which files can be safely changed.

### Stage 1 — Character and Inventory pilot
- [ ] Continue with Character and Inventory as the first pilot panels.
- [ ] Bring their color palette, borders, header styling, precision, depth, and ornamentation into the approved visual family.
- [ ] Add subtle shaped/curved edges or edge details where they fit the panel and do not reduce content space.
- [ ] Keep the two panels visually related but allow their content and motifs to differ.
- [ ] Preserve all existing buttons, tabs, equipment/inventory interactions, and data behavior.
- [ ] Build a dedicated test HTML and inspect both panels at normal and constrained viewport sizes.
- [ ] Verify no unrelated screen or navigation regresses.
- **Exit condition:** owner confirms the pilot looks aligned with the references and all existing behavior still works. Do not proceed without approval.

### Stage 2 — Remaining side panels
- [ ] Apply the approved shared visual language to the remaining side panels in small groups.
- [ ] Adapt edge ornaments and contextual motifs to each panel's purpose.
- [ ] Preserve consistent title hierarchy, borders, spacing, surface depth, and interaction states.
- [ ] Build and test each group separately.
- [ ] Wait for owner approval after every group.
- **Exit condition:** all agreed side panels share a coherent identity without becoming visually identical.

### Stage 3 — Main game tabs and profession screens
- [ ] Apply contextual styling to Farming, Fishing, Husbandry, Mining, Wood, Cooking, Blacksmith, Carpenter, Leather, Tailor, Arcana, Alchemy, Adventuring, Trading, Shop, Skill Tree, Adventurer, Rebirth, Backpack, Chronicle, Progress, and other existing sections as applicable.
- [ ] Give each area a small number of relevant visual motifs, not an overload of decorative assets.
- [ ] Preserve each screen's layout and interactions unless a separate owner-approved task explicitly changes them.
- [ ] Test each section after styling and wait for owner review at checkpoints.
- **Exit condition:** the main game sections feel like parts of one illustrated fantasy world, with recognizable section-specific character.

### Stage 4 — Global navigation and supporting UI
- [ ] Harmonize top navigation, bottom bar, side navigation, buttons, tabs, cards, tooltips, notifications, progress indicators, and settings.
- [ ] Retain owner-approved ordering, labels, icon meanings, skill levels, XP displays, and other established behaviors.
- [ ] Use the same border quality, lighting logic, palette, typography hierarchy, and interaction states.
- [ ] Ensure global UI supports the content rather than competing with it.
- **Exit condition:** navigation and supporting components visually belong to the same system as the panels and game tabs.

### Stage 5 — World-frame integration and final polish
- [ ] Refine outer frame edges, corner ornaments, layered transitions, and contextual decorative details.
- [ ] Ensure the UI feels integrated with the game world without hiding or shrinking gameplay.
- [ ] Check desktop and narrower/mobile layouts.
- [ ] Check text clipping, contrast, scrolling, click targets, z-index, overlap, and focus states.
- [ ] Check animation smoothness and performance; remove unnecessary effects.
- [ ] Resolve inconsistencies while preserving the personality of individual sections.
- **Exit condition:** final owner review and approval.

## 6. Required workflow for every AI/developer

1. Read this roadmap and the repository's `AGENTS.md`, `HANDOFF.md`, and relevant project instructions before editing.
2. Work only on the owner-designated UI branch. Current branch: `ui-skin-redesign-v3`. Never commit this work directly to `main`.
3. Inspect the actual current source and rendered UI. Do not guess selectors, component structure, or data sources.
4. Keep a recoverable checkpoint/backup before risky changes. Use small, focused commits.
5. Prefer isolated CSS/style changes. Touch JavaScript only when a visual state cannot be achieved otherwise; explain why and preserve behavior.
6. Do not bundle visual redesign with gameplay changes, refactors, data migrations, or unrelated cleanup.
7. Build a clearly named test HTML for each checkpoint using the project's established build process.
8. Report exactly what changed, which files changed, what was built, and which tests were actually run. Never claim an unrun test passed.
9. Give the owner one clear PowerShell action at a time when local testing is needed.
10. Wait for explicit owner feedback before proceeding to another panel/group or stage.
11. If the owner says a reference applies only to one part of the UI, respect that scope. In particular, Phase15 is the style reference for Adventuring side panels only; the broader game should be inspired by that craft, not copied from its complete screen.
12. If requirements conflict or a change would alter layout/functionality beyond the visual scope, stop and ask the owner.

## 7. Checkpoint acceptance checklist

For every stage or panel group, confirm:

- [ ] The design visibly follows the approved visual identity.
- [ ] Phase15 influence is limited to its Adventuring side-panel styling.
- [ ] The cavern screenshot's ornate edges, layered shapes, and decorative integration are interpreted appropriately, not copied literally.
- [ ] Art direction is compatible with the existing animated monster artwork.
- [ ] The section retains its own contextual identity.
- [ ] Text, values, icons, and controls remain clear and uncluttered.
- [ ] Existing interactions and data behavior remain intact.
- [ ] No unrelated panels or screens regress.
- [ ] Responsive layout, scrolling, overlap, and click targets are acceptable.
- [ ] The build succeeds and tests are reported accurately.
- [ ] The owner has reviewed and approved the checkpoint before the next stage begins.

## 8. Current project status and next action

**Status recorded 2026-12-14:**
- The owner clarified that `Project X-phase15.html` is a reference for the Adventuring side panels only, specifically their UI style, precision, colors, and finish.
- The owner approved extending that visual language across the rest of the game in an inspired, adapted way rather than making every area identical.
- The owner additionally supplied a fantasy-cavern UI screenshot and approved its ornate/curved outer edges, decorative corners, layered/interlocking surfaces, and immersive framing as further visual inspiration.
- The owner wants the UI styling to harmonize with the visual style of the game's animated monsters.
- A previous Character/Inventory test build was generated after removing later blue-glass CSS overrides. That test has not yet been confirmed as approved under this clarified broader direction.

**Next action:** review the current Character and Inventory panels against this roadmap, identify the smallest safe styling adjustment needed, build a new test version, and stop for the owner's review. Do not proceed to other panels until the owner approves this pilot.

---

*This roadmap is the source of truth for the UI visual redesign. When the owner approves a change or a stage is completed, update the status and checklist here so future AI agents can continue without guessing.*
