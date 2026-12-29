#!/usr/bin/env python3
"""Generates the static pages in site/. Run: python3 tools/build.py
Page copy lives in tools/pages/<name>.html (the inside of <main>). Shared header, footer and
head tags are defined here. Styles: tools/artifact.css is the source for site/assets/styles.css
(copied on build). Option B: tools/elevate/ (option-b.css, sitewide.css, inner-hero.css, elevate.js, what-we-do.js, motifs) is copied to site/assets/. Bump VER on every publish so browsers fetch fresh CSS and JS."""
import pathlib, shutil

ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = ROOT / "site"
SRC = ROOT / "tools" / "pages"
ELEV = ROOT / "tools" / "elevate"
SPRITE = (ELEV / "sprite.svg").read_text().strip() + "\n"
# Inner page hero v2 (Convergence, Home composition compressed; Figma Bro): first child of main.inner. Replaces the old corner (page-net.svg).
PAGE_NET = (ELEV / "inner-converge.svg").read_text().strip()
# Phone mark (Home's .hv-mini), placed straight after the duo rule under the headline on inner pages, as on Home.
RULE_DUO = '<div class="rule duo" aria-hidden="true"></div>'
HV_MINI = (ELEV / "inner-converge-mobile.svg").read_text().strip()
BASE = "https://collabor8.solutions"
VER = "31"
# Google Calendar booking page for the Book glass button (Home hero and Contact). Empty = preview placeholder
# "#booking-link" (the build warns; do not publish until Lee's real link is set).
BOOKING_URL = "https://calendar.app.google/U6bnp1fEdZmBcpwR7"  # Lee's 30 min 'Intro Call Collabor8' appointment schedule
# C8_PREVIEW=1 python3 tools/build.py shows the Book button with the placeholder link, for local review only.
import os
PREVIEW = os.environ.get("C8_PREVIEW") == "1"
NAV = [("Home", "/"), ("What we do", "/what-we-do/"), ("Insights", "/insights/"), ("About", "/about/"), ("Contact", "/contact/")]
LEGAL = ("Collabor8™ is a trading name of Lee Purcell for Project Management Services L.L.C. "
         "Trade Licence No. 1233040.")

# slug, source fragment, <title>, meta description, main class, page script
PAGES = [
    ("", "home", "Collabor8™ | AI agents for multinationals",
     "Collabor8™ designs and deploys AI agents inside complex global multinationals, in any industry, with the rules and controls to run them. Dubai, UAE.", "", None),
    ("what-we-do/", "what-we-do", "What we do | AI agents for multinationals | Collabor8™",
     "Three services for multinationals: deploy AI agents, govern them in regulated settings, and expand into the GCC and the UAE.", "inner", "what-we-do.js"),
    ("insights/", "insights", "Insights | AI agents and multinationals | Collabor8™",
     "Papers from Collabor8™ on putting AI agents to work in multinationals, and on the shifts reshaping markets, partnerships and technology.", "inner", None),
    ("about/", "about", "About | AI agents for multinationals | Collabor8™",
     "Led by Lee Purcell, a consulting leader who has advised Fortune 500 and FTSE 250 multinationals. AI agents designed with you and engineered with a technology partner.", "inner", None),
    ("contact/", "contact", "Contact | AI agents for multinationals | Collabor8™",
     "Book a free 30 minute introductory call with Collabor8™ about AI agents in your multinational, or send a short email.", "inner", None),
]


def page(slug, frag, title, desc, main_class, script, noindex=False, image="site.jpg", body=None):
    path = "/" + slug
    nav = "".join(
        f'<li><a href="{h}"{" aria-current=\"page\"" if h == path else ""}>{t}</a></li>' for t, h in NAV
    )
    if body is None:
        body = (SRC / f"{frag}.html").read_text() if frag else ""
    # Book button (Home hero, Contact): runs on every page that carries the placeholder.
    if "{{BOOKING_URL}}" in body:
        if BOOKING_URL:
            body = body.replace("{{BOOKING_URL}}", BOOKING_URL).replace("{{BOOKING_TARGET}}", ' target="_blank" rel="noopener noreferrer"')
        elif PREVIEW:
            print(f"PREVIEW build: /{slug} Book button uses placeholder #booking-link. Do not publish this build.")
            body = body.replace("{{BOOKING_URL}}", "#booking-link").replace("{{BOOKING_TARGET}}", "")
        else:
            # No real link yet: leave every Book button out (Email us stays) so a dead link can never go live,
            # and drop a .book-row left empty by that (Home hero).
            import re as _r
            body = _r.sub(r'\s*<a class="glass-btn" href="\{\{BOOKING_URL\}\}".*?</a>', "", body, flags=_r.S)
            body = _r.sub(r'\s*<div class="book-row">\s*</div>', "", body)
    if main_class == "inner":
        body = PAGE_NET + "\n" + body.replace(RULE_DUO, RULE_DUO + HV_MINI, 1)
    cls = f' class="{main_class}"' if main_class else ""
    inner_css = f'<link rel="stylesheet" href="/assets/inner-hero.css?v={VER}">\n' if main_class == "inner" else ""
    robots = '<meta name="robots" content="noindex, nofollow">\n' if noindex else ""
    extra = f'<script src="/assets/{script}?v={VER}" defer></script>\n' if script else ""
    extra += f'<script src="/assets/elevate.js?v={VER}" defer></script>\n'
    html = f'''<!doctype html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{title}</title>
<meta name="description" content="{desc}">
{robots}<link rel="canonical" href="{BASE}{path}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Collabor8™">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{BASE}{path}">
<meta property="og:locale" content="en_GB">
<meta property="og:image" content="{BASE}/assets/og/{image}?v={VER}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{title}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="{BASE}/assets/og/{image}?v={VER}">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="preload" href="/fonts/files/inter-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/fonts/files/inter-latin-800-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/fonts/inter.css?v={VER}">
<link rel="stylesheet" href="/assets/styles.css?v={VER}">
<link rel="stylesheet" href="/assets/option-b.css?v={VER}">
<link rel="stylesheet" href="/assets/sitewide.css?v={VER}">
{inner_css}</head>
<body>
{SPRITE}<a class="skip" href="#main">Skip to content</a>
<div class="wrap">
  <header class="top">
    <a class="brand" href="/" aria-label="Collabor8 home"><span>Collabor8<sup>™</sup></span></a>
    <nav aria-label="Main">
      <ul>
        {nav}
      </ul>
    </nav>
  </header>

  <main id="main"{cls}>
{body}
  </main>

  <footer>
    <p class="legal">{LEGAL}</p>
  </footer>
</div>
{extra}</body>
</html>
'''
    out = SITE / slug / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(html)


for slug, frag, title, desc, cls, script in PAGES:
    page(slug, frag, title, desc, cls, script)

# One share page per paper (/insights/<file-name>/), so a link shared on LinkedIn or WhatsApp
# shows the paper's cover. Paper details are read from the Insights page itself: each listing item links to
# /insights/<slug>/ and the PDF is /insights/papers/<slug>.pdf. The date line is copied onto the paper page.
import html as _html, re as _re
PAPER_SLUGS = []
for art in _re.findall(r'<article class="paper">(.*?)</article>', (SRC / "insights.html").read_text(), _re.S):
    pdf = _re.search(r'<a class="cover" href="/insights/([^/"]+)/"', art).group(1)
    tag = _re.search(r'<p class="tag">(.*?)</p>', art, _re.S).group(1).strip()
    date = _re.search(r'<p class="date">.*?</p>', art, _re.S).group(0)
    h3 = _re.sub(r"<[^>]+>", "", _re.search(r'<h3>(.*?)</h3>', art, _re.S).group(1)).strip()  # listing h3 wraps a link
    hook = _re.search(r'<p class="hook">(.*?)</p>', art, _re.S).group(1).strip()
    discuss = _re.search(r'<p class="discuss">.*?</p>', art, _re.S).group(0)
    slug = f"insights/{pdf}/"
    PAPER_SLUGS.append(slug)
    body = f'''<p class="eyebrow"><a href="/insights/">Insights</a></p>
    <div class="papers single">
      <article class="paper">
        <a class="cover" href="/insights/papers/{pdf}.pdf" aria-label="Open the paper: {h3}"><img src="/insights/papers/{pdf}-cover.jpg" alt="Cover of {h3}"></a>
        <div class="pbody">
          <p class="tag">{tag}</p>
          <h1 class="ptitle">{h3}</h1>
          {date}
          <p class="hook">{hook}</p>
          <a class="cta" href="/insights/papers/{pdf}.pdf">Read the paper</a>
          {discuss}
        </div>
      </article>
    </div>
    <p class="more"><a href="/insights/">More papers from Collabor8™ →</a></p>'''
    plain = _html.unescape(_re.sub("<[^>]+>", "", h3))
    page(slug, None, f"{plain} | Collabor8™", _html.unescape(_re.sub("<[^>]+>", "", hook)).replace('"', "&quot;"),
         "inner", None, image=f"{pdf}.jpg", body=body)

# 404 page (Netlify serves site/404.html for unknown addresses)
(SITE / "404.html").write_text(f'''<!doctype html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Page not found | Collabor8™</title>
<meta name="robots" content="noindex">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="/fonts/inter.css?v={VER}">
<link rel="stylesheet" href="/assets/styles.css?v={VER}">
<link rel="stylesheet" href="/assets/option-b.css?v={VER}">
<link rel="stylesheet" href="/assets/sitewide.css?v={VER}">
<link rel="stylesheet" href="/assets/inner-hero.css?v={VER}">
</head>
<body>
{SPRITE}<div class="wrap">
  <header class="top">
    <a class="brand" href="/" aria-label="Collabor8 home"><span>Collabor8<sup>™</sup></span></a>
    <nav aria-label="Main"><ul>{"".join(f'<li><a href="{h}">{t}</a></li>' for t, h in NAV)}</ul></nav>
  </header>
  <main id="main" class="inner">
    {PAGE_NET}
    <p class="eyebrow">404</p>
    <h1 class="page">That page <span class="g">is not here.</span></h1>
    <div class="rule duo" aria-hidden="true"></div>{HV_MINI}
    <p class="sub tight">It may have moved. Start from the home page.</p>
    <div class="cta-row cta-row--glass"><a class="glass-btn glass-btn--quiet" href="/">Go to the home page<svg class="gb-ic" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M4.5 12h15M13.5 6l6 6-6 6"/></svg></a></div>
  </main>
  <footer><p class="legal">{LEGAL}</p></footer>
</div>
<script src="/assets/elevate.js?v={VER}" defer></script>
</body>
</html>
''')

# styles and Option B assets
shutil.copyfile(ROOT / "tools" / "artifact.css", SITE / "assets" / "styles.css")
shutil.copyfile(ELEV / "option-b.css", SITE / "assets" / "option-b.css")
shutil.copyfile(ELEV / "sitewide.css", SITE / "assets" / "sitewide.css")
shutil.copyfile(ELEV / "inner-hero.css", SITE / "assets" / "inner-hero.css")  # inner page Convergence band, loaded after sitewide.css
shutil.copyfile(ELEV / "elevate.js", SITE / "assets" / "elevate.js")
shutil.copyfile(ELEV / "what-we-do.js", SITE / "assets" / "what-we-do.js")
# Old hero-network SVGs are no longer shipped. Convergence hero is inlined in home.html.
icons = SITE / "assets" / "icons"
if icons.exists():
    shutil.rmtree(icons)
shutil.copytree(ELEV / "icons", icons)

# robots and sitemap
(SITE / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {BASE}/sitemap.xml\n")
(SITE / "sitemap.xml").write_text(
    '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    + "".join(f"  <url><loc>{BASE}/{s}</loc></url>\n" for s in [p[0] for p in PAGES] + PAPER_SLUGS)
    + "</urlset>\n"
)
print("built", len(PAGES), "pages + 404")
