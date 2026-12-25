"""Check the published site locally without writing files or fetching URLs."""

from html.parser import HTMLParser
from urllib.parse import unquote, urljoin, urlsplit

from build import DOCS, render_pages

SITE = "https://mazuh.com/"
VOID = set("area base br col embed hr img input link meta param source track wbr".split())


class Page(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.path = path
        self.url = SITE + path.relative_to(DOCS).as_posix()
        self.ids = set()
        self.links = []
        self.meta = {}
        self.tags = []
        self.stack = []
        self.title = ""

    def require(self, condition, message):
        if not condition:
            raise SystemExit(f"{self.path}: {message}")

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        self.tags.append(tag)
        if tag not in VOID:
            self.stack.append(tag)
        if "id" in a:
            key = a["id"]
            self.require(key and key not in self.ids, f"empty or duplicate id: {key}")
            self.ids.add(key)
        if tag == "html":
            self.require(a.get("lang"), "missing page language")
        elif tag == "meta":
            key = a.get("property") or a.get("name")
            self.meta[key] = (a.get("content") or "").strip()
        elif tag == "link":
            self.meta[a.get("rel")] = a.get("href")
        elif tag == "img":
            self.require("alt" in a, f"missing alt for {a.get('src')}")
        if tag in ("a", "link", "img"):
            attr = "src" if tag == "img" else "href"
            self.require(a.get(attr), f"missing {attr} on <{tag}>")
            self.links.append(a[attr])

    handle_startendtag = handle_starttag

    def handle_endtag(self, tag):
        self.require(self.stack and self.stack.pop() == tag, f"unexpected </{tag}>")

    def handle_data(self, data):
        if self.stack and self.stack[-1] == "title":
            self.title += data

    def check(self):
        self.feed(self.path.read_text(encoding="utf-8"))
        self.close()
        self.require(not self.stack, f"unclosed tags: {self.stack}")
        for tag in ("html", "head", "title", "body", "main", "h1"):
            self.require(self.tags.count(tag) == 1, f"expected one <{tag}>")
        self.require(self.title.strip(), "empty title")
        for key in ("description", "icon", "apple-touch-icon", "stylesheet",
                    "og:title", "og:description", "og:image", "og:image:alt"):
            self.require(self.meta.get(key), f"missing {key}")
        canonical = self.url[:-len("index.html")] if self.url.endswith("/index.html") else self.url
        for key in ("canonical", "og:url"):
            self.require(self.meta.get(key) == canonical, f"expected {key} {canonical}")
        self.links.append(self.meta["og:image"])
        if self.meta.get("twitter:image"):
            self.links.append(self.meta["twitter:image"])
            self.require(self.meta.get("twitter:image:alt"), "missing twitter:image:alt")
        article = "article" in self.tags
        self.require(self.meta.get("og:type") == ("article" if article else "website"), "wrong og:type")
        if article:
            day = "-".join(self.path.relative_to(DOCS).parts[:3])
            self.require(self.meta.get("article:published_time") == day, f"expected article date {day}")

    def check_links(self, pages, files):
        for link in self.links:
            url = urlsplit(urljoin(self.url, link))
            if url.hostname != urlsplit(SITE).hostname:
                continue
            target = DOCS / unquote(url.path).lstrip("/")
            self.require(".." not in target.parts, f"path outside docs: {link}")
            if target.is_dir():
                target /= "index.html"
            self.require(target in files, f"broken link: {link}")
            if url.fragment and target in pages:
                self.require(unquote(url.fragment) in pages[target].ids, f"missing fragment: {link}")


def check():
    generated = render_pages()
    for path, html in generated.items():
        if not path.is_file() or path.read_bytes() != html.encode("utf-8"):
            raise SystemExit(f"{path}: missing or stale HTML. Run make build and review the diff.")
    for path in DOCS.glob("????/??/??/*/index.html"):
        if path not in generated:
            raise SystemExit(f"{path}: no matching Markdown source. Review the old page.")

    # Compare exact names even on case-insensitive Mac filesystems.
    files = {path for path in DOCS.rglob("*") if path.is_file()}
    pages = {path: Page(path) for path in sorted(files) if path.suffix == ".html"}
    if DOCS / "index.html" not in pages:
        raise SystemExit("docs/index.html: missing homepage")
    for page in pages.values():
        page.check()
    for page in pages.values():
        page.check_links(pages, files)
    print(f"Checked {len(pages)} pages. Generated HTML is up to date.")


if __name__ == "__main__":
    check()
