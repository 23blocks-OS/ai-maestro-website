#!/usr/bin/env python3
"""Build every page of getaimaestro.com from src/.

Each source page uses these placeholders:
  {{HEAD:css}}      charset, viewport, icons, fonts, stylesheets (css: home, page or article)
  {{META}}          the page's search metadata, verbatim, from src/meta/<same path>
  {{NAV:key}}       the top bar; key marks the current section
  {{FOOTER}}        the footer and the script
  {{ARTICLE-END}}   the end of an article: back to the blog, Copy for AI, the feed
  {{BEGIN}}         the closing install section of the product pages
  {{SVG:name}}      a drawing from drawings.py
  {{LINK:/path}}    an internal link (see below)

Run from the repository root:
  python3 -I src/build.py                 the served pages, written to the repository root. Links keep the
                                          live URLs (/, /iphone.html, /blog/) and Google Tag Manager is in.
  python3 -I src/build.py --preview DIR   a preview in DIR: relative links, so the pages open from disk,
                                          and no analytics. Links assets/, images/ and videos/ into DIR.
  python3 -I src/build.py --check         builds into a temporary folder and compares it with the served
                                          pages. Exits 1 if a served page differs from its source.

Only the .html pages are built. assets/, images/, videos/, sitemap.xml, robots.txt, blog/feed.xml,
the icons and business/ are served as they are: edit them in place.
"""
import os, re, shutil, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from drawings import mark, relay, score, hosts, away, anatomy, levels, relations  # noqa: E402

PREVIEW = "--preview" in sys.argv
CHECK = "--check" in sys.argv
SHIP = not PREVIEW
if PREVIEW:
    OUT = os.path.abspath(sys.argv[sys.argv.index("--preview") + 1])
elif CHECK:
    import tempfile
    OUT = tempfile.mkdtemp(prefix="getaimaestro-check-")
else:
    OUT = ROOT

DRAWINGS = {
    "mark": lambda: mark(24),
    "mark-footer": lambda: mark(20),
    "relay": lambda: relay() + relay(phone=True),
    "score": score,
    "hosts": lambda: hosts() + hosts(phone=True),
    "away": lambda: away() + away(phone=True),
    "anatomy": lambda: anatomy() + anatomy(phone=True),
    "levels": lambda: levels() + levels(phone=True),
    "relations": lambda: relations() + relations(phone=True),
}

GTM_HEAD = """<!-- Google Tag Manager -->
<script>(function(w,d,s,l,i){w[l]=w[l]||[];w[l].push({'gtm.start':
new Date().getTime(),event:'gtm.js'});var f=d.getElementsByTagName(s)[0],
j=d.createElement(s),dl=l!='dataLayer'?'&l='+l:'';j.async=true;j.src=
'https://www.googletagmanager.com/gtm.js?id='+i+dl;f.parentNode.insertBefore(j,f);
})(window,document,'script','dataLayer','GTM-W72WHGDW');</script>
<!-- End Google Tag Manager -->
"""
GTM_BODY = """<!-- Google Tag Manager (noscript) -->
<noscript><iframe src="https://www.googletagmanager.com/ns.html?id=GTM-W72WHGDW"
height="0" width="0" style="display:none;visibility:hidden"></iframe></noscript>
<!-- End Google Tag Manager (noscript) -->
"""


def link(path, root):
    """An internal link. Ship: the live URL, unchanged. Preview: relative, with index.html, so it opens from disk."""
    if SHIP:
        return path
    p, _, frag = path.lstrip("/").partition("#")
    if p == "" or p.endswith("/"):
        p += "index.html"
    return root + p + (f"#{frag}" if frag else "")


def head(css, root):
    icon = "/" if SHIP else root
    sheets = "".join(f'<link rel="stylesheet" href="{root}assets/css/{c}.css">\n' for c in ["maestro"] + ([css] if css else []))
    return ((GTM_HEAD if SHIP else "") +
            '<meta charset="utf-8">\n<meta name="viewport" content="width=device-width, initial-scale=1">\n'
            f'<meta name="theme-color" content="#FAFAF8">\n'
            f'<link rel="icon" type="image/svg+xml" href="{icon}favicon.svg">\n'
            f'<link rel="icon" type="image/x-icon" href="{icon}favicon.ico">\n'
            f'<link rel="apple-touch-icon" sizes="180x180" href="{icon}apple-touch-icon-180x180.png">\n'
            f'<link rel="manifest" href="{icon}site.webmanifest">\n'
            f'<link rel="preload" href="{root}assets/fonts/newsreader-latin-opsz-normal.woff2" as="font" type="font/woff2" crossorigin>\n'
            f'<link rel="preload" href="{root}assets/fonts/geist-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>\n'
            + sheets +
            "<script>document.documentElement.classList.add('js')</script>")


NAV_ITEMS = [("product", "/#product", "Product"), ("ecosystem", "/ecosystem.html", "Ecosystem"),
             ("phone", "/iphone.html", "Phone"), ("blog", "/blog/", "Blog")]


def nav(key, root):
    items = "".join(f'\n      <a href="{link(h, root)}"{" aria-current=\"page\"" if k == key else ""}>{t}</a>' for k, h, t in NAV_ITEMS)
    return ((GTM_BODY if SHIP else "") +
            '<a class="skip" href="#main">Skip to the content</a>\n'
            '<header class="nav" id="nav">\n  <div class="wrap">\n'
            f'    <a class="brand" href="{link("/", root)}" aria-label="AI Maestro, home">{mark(24)}<span>AI Maestro</span></a>\n'
            '    <button class="nav-toggle" type="button" aria-expanded="false" aria-controls="nav-links"><span></span><b class="sr">Menu</b></button>\n'
            f'    <nav class="nav-links" id="nav-links" aria-label="Main">{items}\n'
            '      <a href="https://aimaestro.sh">Docs</a>\n'
            '      <a href="https://github.com/23blocks-OS/ai-maestro">GitHub</a>\n'
            f'      <a class="btn btn-primary btn-sm" href="{link("/#begin", root)}">Install</a>\n'
            '    </nav>\n  </div>\n</header>')


def footer(root):
    L = lambda p: link(p, root)
    return f"""<footer class="footer">
  <div class="wrap">
    <div class="cols">
      <div>
        <a class="brand" href="{L("/")}">{mark(20)}<span>AI Maestro</span></a>
        <p style="margin-top:14px;max-width:28em">Run a company of AI agents and people, from anywhere.</p>
      </div>
      <div><h2>Product</h2><ul><li><a href="{L("/iphone.html")}">Phone app</a></li><li><a href="{L("/ecosystem.html")}">Ecosystem</a></li><li><a href="{L("/experiments.html")}">Experiments</a></li><li><a href="{L("/community.html")}">Giving back</a></li><li><a href="https://crabmail.ai">CrabMail</a></li><li><a href="{L("/blog/")}">Blog</a></li></ul></div>
      <div><h2>Use it</h2><ul><li><a href="{L("/claude-code.html")}">Claude Code</a></li><li><a href="{L("/codex.html")}">Codex CLI</a></li><li><a href="{L("/grok-build.html")}">Grok Build</a></li><li><a href="{L("/agent-messaging.html")}">Agent messaging</a></li><li><a href="{L("/multi-machine.html")}">Many machines</a></li><li><a href="{L("/self-hosted.html")}">Self-hosted</a></li><li><a href="{L("/agent-orchestration.html")}">What is orchestration?</a></li></ul></div>
      <div><h2>Docs</h2><ul><li><a href="https://aimaestro.sh">Install</a></li><li><a href="https://aimaestro.sh">Guides</a></li><li><a href="https://aimaestro.sh">Reference</a></li><li><a href="https://aimaestro.sh">Help</a></li></ul></div>
      <div><h2>Source</h2><ul><li><a href="https://github.com/23blocks-OS/ai-maestro">GitHub</a></li><li><a href="https://github.com/23blocks-OS/ai-maestro/releases">Releases</a></li><li><a href="https://github.com/23blocks-OS/ai-maestro/blob/main/LICENSE">Licence (MIT)</a></li><li><button class="linkish" type="button" data-copy-ai>Copy for AI</button></li></ul></div>
    </div>
    <div class="fine"><span>© 2025–2026 Juan Peláez / 23blocks. MIT licence.</span><span>Made in Boulder, Colorado.</span></div>
  </div>
</footer>
<script src="{root}assets/js/maestro.js" defer></script>"""


def article_end(root):
    return f"""<div class="article-end wrap-text">
    <a class="back" href="{link("/blog/", root)}">All posts</a>
    <button class="btn btn-secondary btn-sm" type="button" data-copy-ai>Copy for AI</button>
    <a class="small" href="https://getaimaestro.com/blog/feed.xml">Atom feed</a>
  </div>"""


def begin(root):
    """The closing section of the product pages: the one command, and where the guides are."""
    return f"""<section class="section rule-top begin" id="begin" aria-labelledby="begin-h">
  <div class="wrap">
    <h2 class="h1 rv" id="begin-h">Install it.</h2>
    <p class="body rv" style="--d:.08s">One command installs the dashboard, messaging and the Claude Code plugin on macOS or Linux. Windows has its own installer, and the guides for every setup are on aimaestro.sh.</p>
    <div class="cmd cmd-lg rv" style="--d:.16s"><code><span class="prompt" aria-hidden="true">$</span>curl -fsSL aimaestro.sh/install <span class="pipe">|</span> bash</code><button class="copy" type="button" data-copy="curl -fsSL aimaestro.sh/install | bash">Copy</button></div>
    <div class="begin-links rv" style="--d:.24s"><a href="https://aimaestro.sh">Install guides</a><a href="{link("/self-hosted.html", root)}">Where it runs</a><a href="https://github.com/23blocks-OS/ai-maestro">Source on GitHub</a></div>
  </div>
</section>"""


def render(rel):
    root = "../" * rel.count("/")
    with open(os.path.join(HERE, rel), encoding="utf-8") as f:
        html = f.read()
    meta = os.path.join(HERE, "meta", rel)
    html = html.replace("{{META}}", open(meta, encoding="utf-8").read().strip() if os.path.exists(meta) else "")
    html = re.sub(r"\{\{HEAD(?::(\w+))?\}\}", lambda m: head(m.group(1), root), html)
    html = re.sub(r"\{\{NAV:([\w-]+)\}\}", lambda m: nav(m.group(1), root), html)
    html = html.replace("{{FOOTER}}", footer(root)).replace("{{ARTICLE-END}}", article_end(root)).replace("{{BEGIN}}", begin(root))
    html = re.sub(r"\{\{SVG:([\w-]+)\}\}", lambda m: DRAWINGS[m.group(1)](), html)
    html = re.sub(r"\{\{LINK:([^}]+)\}\}", lambda m: link(m.group(1), root), html)
    if not SHIP:  # links imported from the old pages are root-absolute; make them open from disk
        html = re.sub(r'href="(/(?!/)[^"]*)"', lambda m: f'href="{link(m.group(1), root)}"', html)
    if not SHIP and rel == "index.html":  # on the home page itself, its sections are plain anchors
        html = html.replace('href="index.html#', 'href="#')
    assert "{{" not in html, f"unreplaced placeholder in {rel}"
    out = os.path.join(OUT, rel)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(html)
    return len(html)


pages = sorted(os.path.relpath(os.path.join(dp, f), HERE) for dp, dn, fn in os.walk(HERE)
               if not os.path.relpath(dp, HERE).startswith("meta") for f in fn if f.endswith(".html"))
for rel in pages:
    size = render(rel)
    if not CHECK:
        print(f"wrote {rel} ({size//1024} KB)")

if PREVIEW:
    for name in ("assets", "images", "videos", "favicon.svg", "favicon.ico", "apple-touch-icon-180x180.png", "site.webmanifest",
                 "icon-192x192.png", "icon-512x512.png"):
        target = os.path.join(OUT, name)
        if not os.path.lexists(target):
            os.symlink(os.path.join(ROOT, name), target)
    print(f"preview in {OUT}: python3 -m http.server -d {OUT}")

if CHECK:
    stale = [rel for rel in pages if not os.path.exists(os.path.join(ROOT, rel))
             or open(os.path.join(ROOT, rel), "rb").read() != open(os.path.join(OUT, rel), "rb").read()]
    shutil.rmtree(OUT)
    if stale:
        sys.exit("These served pages differ from src/. Edit src/, then run python3 -I src/build.py:\n  " + "\n  ".join(stale))
    print(f"ok: all {len(pages)} pages match src/")
