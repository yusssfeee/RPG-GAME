import re, sys, json, base64, pathlib, subprocess, itertools
root = pathlib.Path(__file__).resolve().parent.parent; src = root/'src'; emb = src/'assets'/'embedded'; mpath = src/'manifest.json'
if len(sys.argv) < 2: sys.exit('usage: python tools/add_new_blobs.py "Project X.html"')
canon = pathlib.Path(sys.argv[1]).resolve()
orig = mpath.read_bytes(); text = orig.decode('utf-8'); man = json.loads(text); crlf = b'\r\n' in orig
norm = lambda s: s.replace('\r\n', '\n').rstrip()
fmt = None
for ind, ea, sep in itertools.product((None, 1, 2, 4, '\t'), (False, True), (None, (',', ':'))):
    if norm(json.dumps(man, indent=ind, ensure_ascii=ea, separators=sep)) == norm(text): fmt = (ind, ea, sep); break
if not fmt: sys.exit('STOP: cannot reproduce manifest.json formatting. Nothing changed.')
known = {base64.b64encode((emb/b['name']).read_bytes()).decode() for b in man['blobs']}
nxt = max(int(re.search(r'\d+', b['name']).group()) for b in man['blobs']) + 1
EXT = {'image/png': 'png', 'image/webp': 'webp', 'image/jpeg': 'jpg', 'image/gif': 'gif', 'image/svg+xml': 'svg'}
html = canon.read_text(encoding='utf-8'); created = []
for m in re.finditer(r'data:([a-z/+\-0-9.]+);base64,([A-Za-z0-9+/=]{2000,})', html):
    mime, data = m.group(1), m.group(2)
    if data in known: continue
    known.add(data); name = 'b%04d.%s' % (nxt, EXT.get(mime, mime.split('/')[1])); nxt += 1
    (emb/name).write_bytes(base64.b64decode(data)); created.append(name); man['blobs'].append({'name': name, 'mime': mime})
if not created: sys.exit('No new images found.')
print('New images:', created)
ind, ea, sep = fmt; out = json.dumps(man, indent=ind, ensure_ascii=ea, separators=sep) + ('\n' if text.endswith('\n') else '')
mpath.write_bytes((out.replace('\n', '\r\n') if crlf else out).encode('utf-8'))
def rollback():
    mpath.write_bytes(orig)
    for n in created: (emb/n).unlink(missing_ok=True)
    print('ROLLED BACK.')
if subprocess.call([sys.executable, str(root/'tools'/'sync_src.py'), str(canon)]) != 0: rollback(); sys.exit(1)
if subprocess.call([sys.executable, str(root/'tools'/'sync_src.py'), str(canon), '--check']) != 0: rollback(); sys.exit(1)
print('DONE')
