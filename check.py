"""Site checks: status notice on every page, no readiness claims, valid JSON-LD, working links."""
import glob, json, os, re, sys, urllib.request

NOTICES = ("Not production-ready", "Nicht produktionsreif")  # English and German pages
# Phrases that would claim readiness. "production-ready" itself is only allowed after "not".
BANNED = [r"(?<!not )production[- ]ready", r"battle[- ]tested", r"enterprise[- ]ready", r"stable for production"]
errors = []
pages = glob.glob("**/*.html", recursive=True)
assert pages, "run from the site folder"

for page in pages:
    html = open(page, encoding="utf-8").read()
    text = re.sub(r"<[^>]+>", " ", html)
    if not any(n in text for n in NOTICES):
        errors.append(f"{page}: status notice missing")
    for pattern in BANNED:
        for m in re.finditer(pattern, text, re.I):
            errors.append(f"{page}: readiness claim: ...{text[max(0, m.start() - 30):m.end()]!r}")
    if len(re.findall(r"<h1\b", html)) != 1:
        errors.append(f"{page}: needs exactly one h1")
    for needed in ('rel="canonical"', 'name="description"'):
        if needed not in html:
            errors.append(f"{page}: {needed} missing")
    for block in re.findall(r'<script type="application/ld\+json">(.*?)</script>', html, re.S):
        try:
            json.loads(block)
        except ValueError as e:
            errors.append(f"{page}: JSON-LD does not parse: {e}")
    for link in sorted(set(re.findall(r'(?:href|src)="([^"#]+)', html))):
        if link.startswith("http"):
            if "--external" in sys.argv and not link.startswith("https://webnoobs.com"):
                try:
                    req = urllib.request.Request(link, headers={"User-Agent": "Mozilla/5.0 (link check)"})
                    urllib.request.urlopen(req, timeout=30)
                except Exception as e:
                    errors.append(f"{page}: {link}: {e}")
        else:
            path = link.lstrip("/") or "index.html"
            if path.endswith("/"):
                path += "index.html"
            if not os.path.exists(path):
                errors.append(f"{page}: {link} does not exist")

sitemap = open("sitemap.xml", encoding="utf-8").read()
for page in pages:
    url = "https://webnoobs.com/" + page.replace("\\", "/").removesuffix("index.html")
    if f"<loc>{url}</loc>" not in sitemap:
        errors.append(f"sitemap.xml: {url} missing")
if NOTICES[0].lower() not in open("llms.txt", encoding="utf-8").read().lower():
    errors.append("llms.txt: status missing")

print("\n".join(errors) or f"ok: {len(pages)} pages")
sys.exit(1 if errors else 0)
