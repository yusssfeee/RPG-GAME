#!/usr/bin/env python3
"""Register NEW <script>/<style> blocks that were added to the canonical single file, then sync src/.

sync_src.py refuses when the canonical file has more blocks than src/manifest.json ("blocks added or
removed"). This tool handles exactly that case: it aligns the canonical blocks with the manifest, creates
an empty src file plus a manifest entry for every block that is NEW (pure insertions), and then runs
`sync_src.py` (which fills the files and verifies the rebuild equals the canonical file) and `--check`.

  python tools/add_new_blocks.py "Project X.html"

Refuses (nothing changed) when the difference is not a pure insertion (a block removed / reordered / its
tag or attributes changed). On any failure the manifest and the new files are rolled back.
"""
import re, sys, json, difflib, pathlib, subprocess
root = pathlib.Path(__file__).resolve().parent.parent; src = root/'src'; here = pathlib.Path(__file__).resolve().parent
if len(sys.argv) < 2: sys.exit(__doc__)
canon = pathlib.Path(sys.argv[1]).resolve(); mpath = src/'manifest.json'
orig = mpath.read_bytes(); crlf = b'\r\n' in orig; man = json.loads(orig.decode('utf-8')); blocks = man['blocks']
html = canon.read_text(encoding='utf-8')                      # universal newlines
BLK = re.compile(r'<(script|style)([^>]*)>(.*?)</\1>', re.S); found = list(BLK.finditer(html))
sig = lambda t: re.sub(r'\s+', ' ', t.strip())[:50]
def msig(b): return sig((src/(b['parts'][0] if 'parts' in b else b['file'])).read_text(encoding='utf-8'))
A = [(m.group(1), m.group(2), sig(m.group(3))) for m in found]; B = [(b['tag'], b['attrs'], msig(b)) for b in blocks]
new_blocks, nxt, created, plan = [], max(b['n'] for b in blocks) + 1, [], []
for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, B, A, autojunk=False).get_opcodes():
    if op == 'equal': new_blocks += blocks[i1:i2]
    elif op == 'replace' and i2 - i1 == j2 - j1 == 1 and B[i1][:2] == A[j1][:2]: new_blocks += blocks[i1:i2]   # same block, edited
    elif op == 'insert':
        for j in range(j1, j2):
            t, attrs = A[j][0], A[j][1]; idm = re.search(r'id="([^"]+)"', attrs)
            slug = re.sub(r'[^A-Za-z0-9_-]+', '-', idm.group(1)) if idm else 'anon'
            rel = '%ss/%03d-%s.%s' % (t, nxt, slug, 'js' if t == 'script' else 'css')
            plan.append((rel, {'n': nxt, 'tag': t, 'attrs': attrs, 'file': rel})); new_blocks.append(plan[-1][1]); nxt += 1
    else: sys.exit('REFUSED: not a pure insertion (%s src[%d:%d] canon[%d:%d]). Nothing changed.' % (op, i1, i2, j1, j2))
if not plan: print('No new blocks to register.'); sys.exit(0)
def rollback():
    mpath.write_bytes(orig)
    for rel, _ in plan:
        f = src/rel
        if f.exists(): f.unlink()
try:
    for rel, _ in plan: (src/rel).write_text('', encoding='utf-8')
    man['blocks'] = new_blocks; s = json.dumps(man, ensure_ascii=False, indent=2)
    if orig.endswith(b'\n'): s += '\n'
    mpath.write_bytes((s.replace('\n', '\r\n') if crlf else s).encode('utf-8'))
    py = sys.executable; r = subprocess.run([py, str(here/'sync_src.py'), str(canon)], capture_output=True, text=True)
    print((r.stdout + r.stderr).strip())
    if r.returncode != 0: raise RuntimeError('sync_src.py failed')
    c = subprocess.run([py, str(here/'sync_src.py'), str(canon), '--check'], capture_output=True, text=True); print(c.stdout.strip())
    if c.returncode != 0: raise RuntimeError('--check failed')
except Exception as ex:
    rollback(); sys.exit('ROLLED BACK: %s' % ex)
print('Registered %d new block(s): %s' % (len(plan), ', '.join(r for r, _ in plan)))
