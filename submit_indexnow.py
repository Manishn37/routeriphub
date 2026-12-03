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


def submit_to_indexnow(urls):
    if not urls:
        print("No changed URLs to submit to IndexNow. Quota saved!")
        return

    print(f"Submitting {len(urls)} changed URL(s) to IndexNow...")
    # api.indexnow.org automatically shares submissions across Bing, Yandex, Naver, Seznam
    endpoint = "https://api.indexnow.org/indexnow"

    payload = {
        "host": HOST,
        "key": KEY,
        "keyLocation": KEY_LOCATION,
        "urlList": urls[:1000]
    }
    data = json.dumps(payload).encode("utf-8")

    req = urllib.request.Request(
        endpoint,
        data=data,
        headers={
            "Content-Type": "application/json; charset=utf-8",
            "User-Agent": "RouterIPHub-IndexNow/1.0"
        },
        method="POST"
    )
    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            status = resp.getcode()
            print(f"  -> {endpoint}: HTTP {status} (Success / Accepted)")
    except urllib.error.HTTPError as e:
        print(f"  -> HTTP Error {e.code}: {e.read().decode('utf-8', errors='ignore')}")
    except Exception as e:
        print(f"  -> Connection error: {e}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Submit changed or specified URLs to IndexNow.")
    parser.add_argument("--url", action="append", help="Submit specific URL(s) only")
    parser.add_argument("--all", action="store_true", help="Submit all sitemap URLs (use sparingly)")
    args = parser.parse_args()

    if args.url:
        submit_to_indexnow(args.url)
    elif args.all:
        submit_to_indexnow(collect_all_urls())
    else:
        submit_to_indexnow(collect_changed_urls())
