#!/usr/bin/env python3
"""G4 (task 1): make a failed save visible to the player.
Before: save() swallowed every error (catch(e){}), so a full or blocked localStorage failed silently.
After: save() shows a fixed banner (#save-warn) with Retry/Dismiss, and removes it again on the next
successful save. Save format, slot keys and the double write of slot 1 are unchanged.
Replaces ONE line; refuses to touch a file unless the exact old line occurs exactly once.
Usage:  python g4_save_warning.py "Project X.html"
"""
import sys, pathlib

OLD = b"function save(){try{mineSync()}catch(e){}try{const data=JSON.stringify(S);localStorage.setItem(slotKey(activeSaveSlot),data);if(activeSaveSlot===1)localStorage.setItem('tinyacre-save',data)}catch(e){}}"

HELPER = (
    "const SAVE_WARN_ID='save-warn';"
    "function saveWarnClear(){try{const b=document.getElementById(SAVE_WARN_ID);if(b)b.remove()}catch(e){}}"
    "function saveWarn(){try{if(document.getElementById(SAVE_WARN_ID)||!document.body)return;"
    "const b=document.createElement('div');b.id=SAVE_WARN_ID;b.setAttribute('role','alert');"
    "b.innerHTML='<span><b>\\u26a0 Saving failed.</b> Your progress is not being saved (storage may be full, blocked, or the data too large).</span>"
    "<button type=\"button\" data-save-retry style=\"margin-left:8px;padding:3px 10px;border-radius:6px;border:1px solid #d4404a;background:#5a1d21;color:#ffd9d9;font:inherit;cursor:pointer\">Retry</button>"
    "<button type=\"button\" data-save-dismiss style=\"padding:3px 8px;border-radius:6px;border:1px solid #7a3a3f;background:transparent;color:#e8b4b7;font:inherit;cursor:pointer\">Dismiss</button>';"
    "b.style.cssText='position:fixed;left:50%;top:calc(env(safe-area-inset-top,0px) + 62px);transform:translateX(-50%);z-index:99999;max-width:min(680px,92vw);display:flex;gap:6px;align-items:center;flex-wrap:wrap;font:13px/1.45 system-ui,sans-serif;color:#ffd9d9;background:#3a1416;border:1px solid #d4404a;border-radius:10px;padding:9px 12px;box-shadow:0 6px 24px rgba(0,0,0,.45)';"
    "b.querySelector('[data-save-retry]').onclick=()=>{b.remove();save()};"
    "b.querySelector('[data-save-dismiss]').onclick=()=>b.remove();"
    "document.body.appendChild(b)}catch(e){}}"
)
SAVE = (
    "function save(){try{mineSync()}catch(e){}try{const data=JSON.stringify(S);"
    "localStorage.setItem(slotKey(activeSaveSlot),data);"
    "if(activeSaveSlot===1)localStorage.setItem('tinyacre-save',data);"
    "saveWarnClear()}catch(e){saveWarn()}}"
)
NEW = (HELPER + SAVE).encode()

if len(sys.argv) < 2: sys.exit(__doc__)
for name in sys.argv[1:]:
    p = pathlib.Path(name); data = p.read_bytes(); n = data.count(OLD)
    if n == 1:
        p.with_suffix(p.suffix + ".bak").write_bytes(data)
        p.write_bytes(data.replace(OLD, NEW)); print("PATCHED  ", name, "(backup: " + p.name + ".bak)")
    elif data.count(NEW) == 1: print("ALREADY  ", name)
    else: print("SKIPPED  ", name, "- expected exactly 1 match, found", n)
