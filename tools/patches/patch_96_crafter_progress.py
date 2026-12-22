#!/usr/bin/env python3
"""Patch 96: completion percent and gradual colour reveal on the Crafter table."""
import datetime, os, shutil, sys

OLD = """'<div class="ct-table"><div class="ct-ghost" style="--o:'+(.3+.5*n/r.reqs.length)+'">'+r.icon+'</div>'"""
NEW = """'<p><b>'+r.name+'</b> \\u00b7 <b style="color:'+(n===r.reqs.length?'#48d68c':'#ffe9a8')+'">'+Math.round(100*n/r.reqs.length)+'%</b></p>'
    +'<div class="ct-table"><div class="ct-ghost" style="--o:.28">'+r.icon+'</div>'
    +'<div class="ct-ghost full" style="animation:none;clip-path:inset('+(n?73-46*n/r.reqs.length:100)+'% 0 0 0)">'+r.icon+'</div>'"""

def main():
    path = sys.argv[1] if len(sys.argv) > 1 else 'Project X.html'
    if not os.path.isfile(path):
        print('ERROR: file not found:', path); return 1
    with open(path, 'r', encoding='utf-8', newline='') as f:
        s = f.read()
    nl = '\r\n' if '\r\n' in s else '\n'
    new = NEW.replace('\n', nl)
    if new in s:
        print('Already applied. Nothing changed.'); return 0
    if s.count(OLD) != 1:
        print('ERROR: apply patch 95 first. Nothing changed.'); return 1
    bdir = os.path.join(os.path.dirname(os.path.abspath(path)), '..', 'RPG-GAME-backups')
    os.makedirs(bdir, exist_ok=True)
    bk = os.path.join(bdir, 'Project X.before96.%s.html' % datetime.datetime.now().strftime('%Y%m%d-%H%M%S'))
    shutil.copy2(path, bk)
    with open(path, 'w', encoding='utf-8', newline='') as f:
        f.write(s.replace(OLD, new))
    print('Patch 96 applied. Backup: %s' % os.path.normpath(bk))
    return 0

if __name__ == '__main__':
    sys.exit(main())
