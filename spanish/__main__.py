"""Rebuild the Spanish release in isolation. The full build handles all editions."""
import json
from pathlib import Path
from . import BASE, generate, write
from generate_text_editions import edition, text_path, apply_router_config, sitemap_paths


def build(root):
    public = root/'public'
    generate(public)
    paths = sorted(p for p in sitemap_paths(public) if p.startswith('/es/ip/'))
    index = public/'text/index.md'
    lines = [l for l in index.read_text(encoding='utf-8').splitlines()
             if BASE+'/text/es/ip' not in l]
    for path in paths:
        title,content = edition(public,path)
        target = text_path(path)
        write(public/target.lstrip('/'),content)
        lines.append(f'- [{title}]({BASE+target}) ([HTML]({BASE+path}))')
    write(index,'\n'.join(lines)+'\n')
    # Keep existing routes and their relative order, including unpublished sections.
    rules = apply_router_config({},paths)
    for file in (root/'vercel.json', public/'vercel.json'):
        config = json.loads(file.read_text(encoding='utf-8'))
        for key in ('redirects','headers'):
            entries = [item for item in config[key] if not
                       item['source'].startswith(('/es/ip/','/text/es/ip/','/text/es/ip.md'))]
            config[key] = [item for item in rules[key] if item['source']!='/text/index.md'] + entries
        write(file,json.dumps(config,indent=2))


if __name__=='__main__':
    build(Path(__file__).resolve().parent.parent)
