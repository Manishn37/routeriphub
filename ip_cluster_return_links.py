"""Contextual return links for published IP troubleshooting guides."""
from pathlib import Path

LINKS = []

def apply(public):
    public = Path(public)
    for target, path, old, new in LINKS:
        if not (public / target.strip("/") / "index.html").is_file():
            continue
        page = public / path.strip("/") / "index.html"
        if not page.is_file():
            continue
        s = page.read_text(encoding="utf-8")
        if new not in s and old in s:
            page.write_text(s.replace(old,new,1),encoding="utf-8")

LINKS += [('/howto/open-192-168-1-1-on-phone/',
  '/ip/192-168-1-1/',
  'Make sure the phone is connected to your main Wi-Fi, then check the gateway in the network details.',
  'Make sure the phone is connected to your main Wi-Fi, then check the gateway in the network details. Follow the <a '
  'href="/howto/open-192-168-1-1-on-phone/">iPhone and Android router-login steps</a>.'),
 ('/howto/open-192-168-1-1-on-phone/',
  '/find-router-ip/',
  'The address shown next to <strong>Router</strong> is your gateway IP.',
  'The address shown next to <strong>Router</strong> is your gateway IP. See <a '
  'href="/howto/open-192-168-1-1-on-phone/">how to open the router page on your phone</a>.'),
 ('/howto/open-192-168-1-1-on-phone/',
  '/howto/why-is-192-168-1-1-not-working/',
  'Enter the verified IPv4 address directly.',
  'Enter the verified IPv4 address directly. See the <a href="/howto/open-192-168-1-1-on-phone/">phone-specific '
  'steps</a> if you are using iPhone or Android.')]
