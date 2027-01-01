"""Shared static language menu for every RouterIPHub HTML page."""
from functools import lru_cache
from pathlib import Path
from html import escape
from urllib.parse import urlsplit
import re
from hashlib import sha256

PUBLIC = Path(__file__).resolve().parent / "public"
BASE = "https://routeriphub.com"
INDEX = "/es/ip/"

@lru_cache(maxsize=1)
def pairs():
    result = {}
    for file in (PUBLIC / "es").rglob("index.html"):
        source = file.read_text(encoding="utf-8")
        match = re.search(r'<link rel="alternate" hreflang="en" href="https://routeriphub\.com([^"]+)">', source)
        if match:
            target = "/" + file.parent.relative_to(PUBLIC).as_posix() + "/"
            result[match.group(1)] = target
    return result

def english_target(path):
    target = pairs().get(path)
    if target:
        return target, True
    return ("/es/howto/" if path.startswith("/howto/") else INDEX), False

def menu(path, spanish=False, target=None):
    if spanish:
        current, short, language, other, href, other_label, aria = "Espa\u00f1ol", "ES", "es", "en", path, "English", "Cambiar idioma"
        extra = ""
    else:
        current, short, language, other, other_label, aria = "English", "EN", "en", "es", "Spanish", "Change language"
        href, translated = english_target(path) if target is None else (target, True)
        extra = "" if translated or path == "/" else ' title="Browse Spanish guides; this page has no Spanish translation"'
    href = escape(href, quote=True)
    return f"""<details class="rh-lang">
          <summary aria-label="{aria} ({current})" title="{aria}">
            <svg width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" aria-hidden="true"><circle cx="12" cy="12" r="10"/><ellipse cx="12" cy="12" rx="4" ry="10"/><path d="M2 12h20"/></svg>
            <span class="rh-full">{current}</span><span class="rh-short">{short}</span>
          </summary>
          <nav aria-label="{aria}"><span lang="{language}" aria-current="page">{current}</span><a href="{href}" hreflang="{other}" lang="en"{extra}>{other_label}</a></nav>
        </details>"""

def assets():
    def asset(name):
        return "/" + name + "?v=" + sha256((PUBLIC / name).read_bytes().replace(b"\r\n", b"\n")).hexdigest()[:10]
    return '  <link rel="stylesheet" href="' + asset("css/idioma.css") + '">\n  <script defer src="' + asset("js/idioma.js") + '"></script>'

def header_menu(canonical_url):
    return menu(urlsplit(canonical_url).path or "/")
