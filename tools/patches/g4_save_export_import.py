#!/usr/bin/env python3
"""G4 (task 2): export / import a single save slot as a JSON file.
Adds saveFileText()/exportSaveFile()/importSaveFile() next to the save code, and Export/Import
buttons on the campaign slot screen (per slot; Import also works on an empty slot).
Save format inside the slot is unchanged: the file wraps the same JSON in
{app:'tinyacre-save-file',version:1,slot:n,exportedAt,data}. Nothing is written until Import runs.
Refuses unless every anchor occurs exactly once; writes one .bak; idempotent (checks the NEW text).
Usage:  python g4_save_export_import.py "Project X.html"
"""
import sys, pathlib

A1_OLD = b"function freshCampaign(){"
A1_NEW = (
    "const SAVE_FILE_APP='tinyacre-save-file',SAVE_FILE_VERSION=1;"
    "function saveFileText(n){const raw=readSlot(n);if(!raw)throw new Error('Save slot '+n+' is empty.');"
    "let data;try{data=JSON.parse(raw)}catch(e){throw new Error('Save slot '+n+' is corrupted.')}"
    "if(!data||!Array.isArray(data.plots)||data.plots.length!==N)throw new Error('Save slot '+n+' is not a valid adventure.');"
    "return JSON.stringify({app:SAVE_FILE_APP,version:SAVE_FILE_VERSION,slot:n,exportedAt:new Date().toISOString(),data})}"
    "function exportSaveFile(n){const text=saveFileText(n),blob=new Blob([text],{type:'application/json'}),"
    "a=document.createElement('a'),url=URL.createObjectURL(blob);"
    "a.href=url;a.download='tinyacre-slot-'+n+'-'+new Date().toISOString().slice(0,10)+'.json';a.style.display='none';"
    "document.body.appendChild(a);a.click();"
    "setTimeout(()=>{try{URL.revokeObjectURL(url);a.remove()}catch(e){}},1500);return text.length}"
    "function importSaveFile(text,n){if(!Number.isInteger(n)||n<1||n>SAVE_SLOT_COUNT)throw new Error('Invalid save slot.');"
    "let obj;try{obj=JSON.parse(text)}catch(e){throw new Error('This file is not valid JSON.')}"
    "const data=obj&&obj.data&&Array.isArray(obj.data.plots)?obj.data:(obj&&Array.isArray(obj.plots)?obj:null);"
    "if(!data||!Array.isArray(data.plots)||data.plots.length!==N)throw new Error('This file is not a Tiny Acre save (no 12 plots).');"
    "if(!data.cls||!CLS[data.cls])throw new Error('This save has an unknown hero class.');"
    "const json=JSON.stringify(data);localStorage.setItem(slotKey(n),json);if(n===1)localStorage.setItem('tinyacre-save',json);"
    "return data}"
).encode() + b"function freshCampaign(){"

A2_OLD = (b'<button type="button" data-action="continue" data-slot="${n}">\xe2\x96\xb6 Continue</button>'
          b'<button type="button" class="secondary" data-action="new" data-slot="${n}">Start New Game</button>')
A2_NEW = A2_OLD + (b'<button type="button" class="secondary" data-action="export" data-slot="${n}" style="min-height:32px;font-size:12px;padding:5px 8px">Export</button>'
                    b'<button type="button" class="secondary" data-action="import" data-slot="${n}" style="min-height:32px;font-size:12px;padding:5px 8px">Import</button>')

A3_OLD = b'<button type="button" data-action="new" data-slot="${n}">\xef\xbc\x8b Create Adventure</button>'
A3_NEW = A3_OLD + b'<button type="button" class="secondary" data-action="import" data-slot="${n}" style="min-height:32px;font-size:12px;padding:5px 8px">Import</button>'

A4_OLD = b'<div class="rpg-slot-grid">${cards}</div>'
A4_NEW = A4_OLD + b'<input type="file" id="rpg-slot-file" accept="application/json,.json" hidden style="display:none">'

A5_OLD = b"const panel=document.createElement('div');panel.id='rpg-slot-panel';"
A5_NEW = A5_OLD + b"\n    let pendingImportSlot=0;"

A6_OLD = b"        if(action==='continue'){"
A6_NEW = (b"          if(action==='export'){exportSaveFile(n);return;}\n"
          b"          if(action==='import'){pendingImportSlot=n;const fi=panel.querySelector('#rpg-slot-file');if(fi)fi.click();return;}\n"
          b"        if(action==='continue'){")

A7_OLD = b"panel.querySelector('#rpg-slot-back')"
A7_NEW = (
    "const slotFile=panel.querySelector('#rpg-slot-file');\n"
    "    if(slotFile)slotFile.addEventListener('change',()=>{"
    "const f=slotFile.files&&slotFile.files[0];if(!f)return;const rd=new FileReader();"
    "rd.onload=()=>{try{const n=pendingImportSlot;"
    "if(!n)throw new Error('Pick a save slot first.');"
    "if(readSlot(n)&&!window.confirm('Replace the saved progress in Slot '+n+' with this file?'))return;"
    "importSaveFile(String(rd.result),n);screen.remove();openSlots();}catch(err){showError(err);}finally{slotFile.value='';}};"
    "rd.onerror=()=>{showError(new Error('Could not read the file.'));slotFile.value='';};"
    "rd.readAsText(f);});\n"
    "    panel.querySelector('#rpg-slot-back')"
).encode()

PATCHES = [(A1_OLD, A1_NEW), (A2_OLD, A2_NEW), (A3_OLD, A3_NEW), (A4_OLD, A4_NEW), (A5_OLD, A5_NEW), (A6_OLD, A6_NEW), (A7_OLD, A7_NEW)]

if len(sys.argv) < 2: sys.exit(__doc__)
for name in sys.argv[1:]:
    p = pathlib.Path(name); data = p.read_bytes()
    counts = [(data.count(o), data.count(n)) for o, n in PATCHES]
    if all(cn == 0 and cn2 == 1 for cn, cn2 in counts):
        print("ALREADY  ", name); continue
    bad = [(i + 1, cn) for i, (cn, cn2) in enumerate(counts) if cn != 1]
    if bad:
        print("SKIPPED  ", name, "- anchors not unique:", bad); continue
    p.with_suffix(p.suffix + ".bak").write_bytes(data)
    new = data
    for o, n in PATCHES: new = new.replace(o, n)
    p.write_bytes(new); print("PATCHED  ", name, "(backup: " + p.name + ".bak)")
