#!/usr/bin/env python3
r"""Step 50: new Slime Cave battlefield background, loaded from an EXTERNAL file (not embedded in the game file).
 - Replaces the embedded picture of 'Slime Cave' in the battlefield scene with the path
   RPG_Pixel_Art_Assets/backgrounds/slime_cave_bg.webp (relative to Project X.html). The game file gets SMALLER (~390 KB).
 - Placement: the monster's feet (and the door base) stand on the middle of the stone floor:
   horizontally at the centre of the picture and of the arena, vertically on the paving (72% of the picture height).
   The old calibration offsets (AIM_DX/AIM_DY), which matched the old painted magic circle, are set to 0.
 - Put slime_cave_bg.webp in RPG-GAME\RPG_Pixel_Art_Assets\backgrounds\ (create the folder). If the file is missing the
   battlefield shows plain dark blue.
Usage (repo root): python tools/patches/slime_bg_external_step50.py "Project X.html"
Then: python tools/sync_src.py "Project X.html"   and   python tools/sync_src.py "Project X.html" --check
Refuses unless each anchor occurs exactly once; makes .bak-slimebg; idempotent. Undo: restore that backup."""
import re, shutil, sys
from pathlib import Path

TAG = "/*rsk-slimebg-v1*/"
PATH = "RPG_Pixel_Art_Assets/backgrounds/slime_cave_bg.webp"
RX = re.compile(r"var BGS=\{'Slime Cave':'data:image/webp;base64,[A-Za-z0-9+/=]+'\};")
NEW_BGS = TAG + "var BGS={'Slime Cave':'" + PATH + "'};"
EDITS = [
    ("anchor", "var AX=.508,AY=.638,IW=1672,IH=941;", "var AX=.5,AY=.72,IW=1672,IH=941;"),
    ("aim-offsets", "var AIM_DX=.0237,AIM_DY=.0146,feet={}", "var AIM_DX=0,AIM_DY=0,feet={}"),
]

def main():
    if len(sys.argv) < 2:
        print('Usage: python tools/patches/slime_bg_external_step50.py "Project X.html"'); sys.exit(1)
    p = Path(sys.argv[1])
    with open(p, encoding="utf-8", newline="") as f:
        s = f.read()
    if TAG in s:
        print("OK: already applied; nothing changed."); return
    if len(RX.findall(s)) != 1:
        print(f"REFUSED: background anchor expected once, found {len(RX.findall(s))}. Nothing changed."); sys.exit(1)
    for name, old, new in EDITS:
        if s.count(old) != 1:
            print(f"REFUSED: {name} anchor expected once, found {s.count(old)}. Nothing changed."); sys.exit(1)
    s = RX.sub(lambda m: NEW_BGS, s, count=1)
    for name, old, new in EDITS:
        s = s.replace(old, new, 1)
    shutil.copy2(p, p.with_name(p.name + ".bak-slimebg"))
    with open(p, "w", encoding="utf-8", newline="") as f:
        f.write(s)
    print("OK: patched. Backup: " + p.name + ".bak-slimebg")
    if not (p.parent / PATH).is_file():
        print("NOTE: put slime_cave_bg.webp in " + str(p.parent / PATH).replace("/", "\\") + " (folder may need to be created).")

if __name__ == "__main__":
    main()
