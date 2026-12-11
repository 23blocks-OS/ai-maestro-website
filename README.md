# AI Maestro website

The marketing site of [AI Maestro](https://github.com/23blocks-OS/ai-maestro), served at **https://getaimaestro.com**: the home page, the iPhone app, ecosystem, experiments, the blog, and pages for search (Claude Code, Codex, Grok Build, agent messaging, many machines, self-hosting, orchestration). `/vision.html` redirects to `/`.

The product site is separate. Install and documentation live at **https://aimaestro.sh**, served from `docs/` of the product repo (`curl -fsSL aimaestro.sh/install | bash` installs AI Maestro). Links from here to a docs page are absolute `https://aimaestro.sh/<page>.html` URLs, and "Get started" points there.

Static HTML, built by a small Python script with no dependencies. GitHub Pages serves `main` at `/`, and `CNAME` holds the domain. `.nojekyll` keeps Pages from running Jekyll.

## Editing

Every `.html` page at the root and in `blog/` is built from `src/`. Do not edit a built page: edit its source, then rebuild.

    src/<page>.html        the page body, with placeholders for the shared parts
    src/meta/<page>.html   the page's search metadata: title, description, canonical, Open Graph, JSON-LD
    src/build.py           the header, footer, install section and Google Tag Manager
    src/drawings.py        every vector drawing

From the repository root:

    python3 -I src/build.py                 rebuild the served pages
    python3 -I src/build.py --preview /tmp/p   a preview with relative links and no analytics
    python3 -m http.server -d /tmp/p        then open http://localhost:8000
    python3 -I src/build.py --check         check that the served pages match src/

Run `--check` before you push: it fails when a built page was edited by hand or not rebuilt. Commit the source and the rebuilt pages together, and open a pull request. A merge to `main` goes live in a minute or two. Use the preview, not the served pages, when you test in a browser: the served pages send analytics.

These files are not built. Edit them in place:
- `assets/`: `css/maestro.css` (tokens, type, navigation, footer, the command row, motion), `home.css`, `page.css`, `article.css`, `js/maestro.js` (reveal, menu, Copy, tabs, videos, Copy for AI) and the self-hosted fonts (SIL OFL 1.1).
- `images/`, `videos/`, the icons, `robots.txt`, `sitemap.xml` and `blog/feed.xml`. Add a new page to `sitemap.xml`, and a new post to `src/blog/index.html` and `blog/feed.xml`.
- `business/`: the company preview, with its own check, `business/check.py`. `DESIGN.md` and `PRODUCT.md` at the root record this page only. The build does not touch it.

The same `maestro.css` and `maestro.js` style aimaestro.sh, whose copy is in `docs/assets/` of the product repo. Change both together. The design system is described in [`DESIGN.md` of the product repo](https://github.com/23blocks-OS/ai-maestro/blob/main/DESIGN.md).

`scripts/sync-nav.py` is retired: the build writes the header. `partials/nav.html` stays only because it was a public file.

Website changes do not need an AI Maestro release. A new docs page goes in the product repo, not here.

## History

Until November 2026 the whole site, marketing and docs, lived in `docs/` of the product repo at ai-maestro.23blocks.com. That domain now serves a small redirect site that sends each old page to its new home on getaimaestro.com or aimaestro.sh.
