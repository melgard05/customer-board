#!/usr/bin/env python3
"""Build index.html from src/board.tpl.html with all images embedded.

  {{img:name}}  -> data URI for src/img/name ('' if the file is missing)
  /*THANKS*/[]  -> every image in src/img/thanks/ (thank-you card photos)
  /*BADGES*/[]  -> every image in src/img/best/   (Best of the Lakes logos)
Run from the repo root:  python3 src/build.py
"""
import base64, json, mimetypes, pathlib, re

SRC = pathlib.Path(__file__).resolve().parent
ROOT = SRC.parent
IMG = SRC / 'img'
EXT = {'.jpg', '.jpeg', '.png', '.webp', '.gif', '.svg'}

def uri(p):
    mime = mimetypes.guess_type(p.name)[0] or 'application/octet-stream'
    if p.suffix.lower() == '.svg':
        mime = 'image/svg+xml'
    return f'data:{mime};base64,' + base64.b64encode(p.read_bytes()).decode()

def folder(name):
    d = IMG / name
    return [uri(p) for p in sorted(d.iterdir()) if p.suffix.lower() in EXT] if d.is_dir() else []

html = (SRC / 'board.tpl.html').read_text(encoding='utf-8')
html = re.sub(r'\{\{img:([^}]+)\}\}',
              lambda m: uri(IMG / m.group(1)) if (IMG / m.group(1)).is_file() else '', html)
thanks, badges = folder('thanks'), folder('best')
html = html.replace('/*THANKS*/[]', json.dumps(thanks)).replace('/*BADGES*/[]', json.dumps(badges))
(ROOT / 'index.html').write_text(html, encoding='utf-8')
print(f'index.html built: {len(thanks)} thank-you card(s), {len(badges)} badge(s), {len(html)//1024} KB')
