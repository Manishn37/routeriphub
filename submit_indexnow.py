# -*- coding: utf-8 -*-
"""
RouterIPHub - IndexNow Automated Submitter
Notifies Bing, Yandex, Naver, and Seznam via the shared IndexNow endpoint
ONLY for URLs that actually changed (saving daily IndexNow quota).
Spec: https://www.indexnow.org/documentation
"""

import argparse
import os
import json
import subprocess
import urllib.request
import xml.etree.ElementTree as ET
from html.parser import HTMLParser
from urllib.parse import urlsplit

HOST = "routeriphub.com"
KEY = "8ca24a1b5a684ded9cbeb9910e7bf389"
KEY_LOCATION = f"https://{HOST}/{KEY}.txt"
REPO_ROOT = os.path.dirname(os.path.abspath(__file__))
PUBLIC_DIR = os.path.join(REPO_ROOT, "public")
SITEMAP_INDEX = os.path.join(PUBLIC_DIR, "sitemap.xml")


def _rel_html_to_url(rel_path):
    norm = rel_path.replace("\\", "/").lstrip("./")
    if not norm.startswith("public/") or not norm.endswith("/index.html") and norm != "public/index.html":
        return None
    sub = norm[len("public/"):]
    if sub == "index.html":
        return f"https://{HOST}/"
    slug_path = sub[:-len("index.html")]
    return f"https://{HOST}/{slug_path}"


def collect_changed_urls():
    """Return only URLs whose HTML files are modified or untracked in git working tree."""
    urls = []
    try:
        res = subprocess.run(
            ["git", "status", "--porcelain", "public/"],
            cwd=REPO_ROOT,
            capture_output=True,
            text=True,
            check=True,
        )
        for line in res.stdout.splitlines():
            if not line.strip():
                continue
            path_part = line[3:].strip()
            if " -> " in path_part:
                path_part = path_part.split(" -> ", 1)[1].strip()
            path_part = path_part.strip('"')
            url = _rel_html_to_url(path_part)
            if url and url not in urls:
                urls.append(url)
    except Exception as e:
        print(f"Git status check failed ({e}); skipping automatic IndexNow push.")
    return urls


def collect_all_urls():
    urls = []
    if os.path.exists(SITEMAP_INDEX):
        try:
            tree = ET.parse(SITEMAP_INDEX)
            root = tree.getroot()
            ns = {"ns": "http://www.sitemaps.org/schemas/sitemap/0.9"}
            for sm in root.findall("ns:sitemap", ns):
                loc = sm.find("ns:loc", ns).text
                sub_name = loc.split("/")[-1]
                sub_path = os.path.join(PUBLIC_DIR, "sitemaps", sub_name)
                if os.path.exists(sub_path):
                    sub_tree = ET.parse(sub_path)
                    sub_root = sub_tree.getroot()
                    for u in sub_root.findall("ns:url", ns):
                        u_loc = u.find("ns:loc", ns).text
                        if u_loc and u_loc not in urls:
                            urls.append(u_loc)
        except Exception as e:
            print(f"Error parsing sitemaps: {e}")
    return urls


class IndexabilityParser(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.canonicals = []
        self.noindex = False

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "link" and "canonical" in (attrs.get("rel") or "").lower().split():
            self.canonicals.append(attrs.get("href"))
        if tag == "meta" and (attrs.get("name") or "").lower() in {"robots", "bingbot", "googlebot"}:
            directives = (attrs.get("content") or "").lower().replace(",", " ").split()
            if "noindex" in directives or "none" in directives:
                self.noindex = True


def eligible_urls(urls):
    """Select current, self-canonical, indexable HTML URLs already in the sitemaps."""
    known = set(collect_all_urls())
    eligible, skipped = [], []
    for url in dict.fromkeys(urls):
        parts = urlsplit(url)
        if (url not in known or parts.scheme != "https" or parts.netloc != HOST
                or parts.query or parts.fragment or not parts.path.endswith("/")):
            skipped.append(url)
            continue
        filename = os.path.join(PUBLIC_DIR, parts.path.lstrip("/"), "index.html")
        try:
            parser = IndexabilityParser()
            with open(filename, encoding="utf-8") as source:
                parser.feed(source.read())
            if parser.noindex or parser.canonicals != [url]:
                skipped.append(url)
            else:
                eligible.append(url)
        except (OSError, UnicodeError):
            skipped.append(url)
    return eligible, skipped


def submit_to_indexnow(urls):
    if not urls:
        print("No changed URLs to submit to IndexNow. Quota saved!")
        return True

    print(f"Submitting {len(urls)} changed URL(s) to IndexNow...")
    # api.indexnow.org automatically shares submissions across Bing, Yandex, Naver, Seznam.
    # Submit all requested URLs in bounded batches rather than truncating silently.
    endpoint = "https://api.indexnow.org/indexnow"
    for start in range(0, len(urls), 1000):
        payload = {
            "host": HOST,
            "key": KEY,
            "keyLocation": KEY_LOCATION,
            "urlList": urls[start:start + 1000]
        }
        req = urllib.request.Request(
            endpoint,
            data=json.dumps(payload).encode("utf-8"),
            headers={
                "Content-Type": "application/json; charset=utf-8",
                "User-Agent": "RouterIPHub-IndexNow/1.0"
            },
            method="POST"
        )
        try:
            with urllib.request.urlopen(req, timeout=15) as resp:
                status = resp.getcode()
                if status not in (200, 202):
                    print(f"  -> HTTP {status}: unexpected response; submission not confirmed.")
                    return False
                print(f"  -> {endpoint}: HTTP {status} (Success / Accepted)")
        except urllib.error.HTTPError as e:
            print(f"  -> HTTP Error {e.code}: {e.read().decode('utf-8', errors='ignore')}")
            return False
        except Exception as e:
            print(f"  -> Connection error: {e}")
            return False
    return True


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Submit changed or specified URLs to IndexNow.")
    parser.add_argument("--url", action="append", help="Submit specific URL(s) only")
    parser.add_argument("--all", action="store_true", help="Submit all sitemap URLs (use sparingly)")
    args = parser.parse_args()

    candidates = args.url if args.url else collect_all_urls() if args.all else collect_changed_urls()
    urls, skipped = eligible_urls(candidates)
    if skipped:
        print(f"Skipped {len(skipped)} non-sitemap, non-canonical, or non-indexable URL(s).")
        if args.url:
            for url in skipped:
                print(f"  -> {url}")
            # Fail an explicit request rather than reporting an incomplete submission as accepted.
            raise SystemExit(2)
    raise SystemExit(0 if submit_to_indexnow(urls) else 1)
