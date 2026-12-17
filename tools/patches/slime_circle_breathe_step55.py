#!/usr/bin/env python3
r"""Step 55 (run after step 54): the circle's glow now BREATHES instead of switching on and vanishing.
 The light fades down slowly to a softer level and then returns gradually (smooth ease in/out, 2.6 s down and 2.6 s back),
 never dropping close to dark. The runes breathe in the opposite phase to the rings, so the circle is always partly lit.
Usage (repo root): python tools/patches/slime_circle_breathe_step55.py "Project X.html"
Then: python tools/sync_src.py "Project X.html"   and   python tools/sync_src.py "Project X.html" --check
Refuses unless step 54 is present and every anchor occurs exactly once; makes .bak-breathe; idempotent."""
import shutil, sys
from pathlib import Path

T54 = "/*rsk-summon-v4*/"
DONE = "rskGlow 2.6s ease-in-out infinite alternate"
EDITS = [
 ("glow-anim", "animation:rskGlow 3.2s ease-in-out infinite}", "animation:rskGlow 2.6s ease-in-out infinite alternate}"),
 ("halo-anim", "animation:rskHalo 3.2s ease-in-out infinite}", "animation:rskHalo 2.6s ease-in-out infinite alternate}"),
 ("rune-anim", ".rsk-s1,.rsk-s2,.rsk-rg{animation:rskRune 3.2s ease-in-out infinite}.rsk-s1{animation-delay:-1.6s}",
  ".rsk-s1,.rsk-s2,.rsk-rg{animation:rskRune 2.6s ease-in-out infinite alternate}.rsk-s1{animation-delay:-2.6s}"),
 ("rune-kf", "@keyframes rskRune{0%,100%{stroke-opacity:.6}50%{stroke-opacity:1}}", "@keyframes rskRune{from{stroke-opacity:.7}to{stroke-opacity:1}}"),
 ("halo-kf", "@keyframes rskHalo{0%,100%{opacity:.1}50%{opacity:.5}}", "@keyframes rskHalo{from{opacity:.25}to{opacity:.6}}"),
 ("glow-kf", "@keyframes rskGlow{0%,100%{opacity:.68;filter:drop-shadow(0 0 2px rgba(60,160,255,.35)) brightness(.92)}50%{opacity:.92;filter:drop-shadow(0 0 6px rgba(110,200,255,.7)) drop-shadow(0 0 14px rgba(50,150,255,.4)) brightness(1.1)}}",
  "@keyframes rskGlow{from{opacity:.78;filter:drop-shadow(0 0 3px rgba(60,160,255,.45)) brightness(.88)}to{opacity:1;filter:drop-shadow(0 0 8px rgba(110,200,255,.85)) drop-shadow(0 0 18px rgba(50,150,255,.5)) brightness(1.15)}}"),
]

def main():
    if len(sys.argv) < 2:
        print('Usage: python tools/patches/slime_circle_breathe_step55.py "Project X.html"'); sys.exit(1)
    p = Path(sys.argv[1])
    with open(p, encoding="utf-8", newline="") as f:
        s = f.read()
    if DONE in s:
        print("OK: already applied; nothing changed."); return
    if T54 not in s:
        print("REFUSED: run step 54 first. Nothing changed."); sys.exit(1)
    for name, a, b in EDITS:
        if s.count(a) != 1:
            print(f"REFUSED: {name} anchor expected once, found {s.count(a)}. Nothing changed."); sys.exit(1)
    for name, a, b in EDITS:
        s = s.replace(a, b, 1)
    shutil.copy2(p, p.with_name(p.name + ".bak-breathe"))
    with open(p, "w", encoding="utf-8", newline="") as f:
        f.write(s)
    print("OK: patched. Backup: " + p.name + ".bak-breathe")

if __name__ == "__main__":
    main()
