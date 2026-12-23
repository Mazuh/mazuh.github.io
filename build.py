"""Render technical articles and their archive from the repository root."""

import json
import re
import shutil
import subprocess
from datetime import date
from html import escape
from pathlib import Path

DOCS = Path("docs")
MONTHS = "January February March April May June July August September October November December".split()
MESES = "janeiro fevereiro março abril maio junho julho agosto setembro outubro novembro dezembro".split()


def metadata(source):
    match = re.fullmatch(r"([0-9]{4}-[0-9]{2}-[0-9]{2})-([a-z0-9]+(?:-[a-z0-9]+)*)", source.stem)
    if not match:
        raise ValueError("use YYYY-MM-DD-article-name.md for the filename")
    day = date.fromisoformat(match[1])
    slug = match[2]
    header, separator, body = source.read_text(encoding="utf-8").partition("\n---\n")
    lines = header.splitlines()
    if not separator or lines[:1] != ["---"] or len(lines) != 3 or not body.strip():
        raise ValueError("expected a two-line header between --- lines and an article body")
    fields = dict(line.split(": ", 1) for line in lines[1:])
    if fields.keys() != {"title", "lang"} or fields["lang"] not in ("en", "pt-BR"):
        raise ValueError("expected title and lang (en or pt-BR)")
    title = json.loads(fields["title"])
    if not isinstance(title, str) or not title.strip():
        raise ValueError("expected a nonempty double-quoted title")
    return day, slug, fields["lang"], escape(title), body


def render(markdown, folder):
    html = subprocess.check_output(
        ["pandoc", "-f", "markdown-implicit_figures-smart", "-t", "html5",
         "--wrap=none", "--syntax-highlighting=none"],
        input=markdown, encoding="utf-8",
    )

    # Markdown links point from articles/ to the images beside the published page.
    def image(match):
        name, alt = match.groups()
        path = folder / name
        if not path.is_file():
            raise ValueError(f"missing image {path}")
        info = subprocess.check_output(
            ["sips", "-g", "pixelWidth", "-g", "pixelHeight", str(path)], text=True
        )
        width, height = re.findall(r"pixel\w+: (\d+)", info)
        alt = alt or ' alt=""'
        return f'<img src="{name}"{alt} width="{width}" height="{height}" loading="lazy">'

    html = html.replace(f'href="../{folder}/', 'href="')
    prefix = re.escape(f"../{folder}/")
    return re.sub(rf'<img src="{prefix}([^"/]+)"( alt="[^"]*")? />', image, html).rstrip()


def build():
    if not shutil.which("pandoc"):
        raise SystemExit("Install Pandoc first (see README.md).")
    article = Path("templates/article.html").read_text(encoding="utf-8")
    archive = Path("templates/archive.html").read_text(encoding="utf-8")
    pages = {}
    entries = []
    for source in sorted(Path("articles").glob("*.md")):
        try:
            day, slug, lang, title, markdown = metadata(source)
            path = day.isoformat().replace("-", "/") + "/" + slug
            folder = DOCS / path
            body = render(markdown, folder)
        except (ValueError, OSError, subprocess.CalledProcessError) as error:
            raise SystemExit(f"{source}: {error}") from error

        pt = lang == "pt-BR"
        english = f"{day.day} {MONTHS[day.month - 1]} {day.year}"
        portuguese = f"{day.day} de {MESES[day.month - 1]} de {day.year}"
        pages[folder / "index.html"] = article.format(
            lang=lang, title=title, date=day, body=body,
            display_date=portuguese if pt else english,
            language="Português" if pt else "English",
            navigation="Navegação" if pt else "Site",
            home="Início" if pt else "Home",
            archive="Todos os artigos" if pt else "All articles",
        )
        entry = f'''      <li>
        <p class="byline"><time datetime="{day}">{english}</time> · {"Portuguese" if pt else "English"}</p>
        <h2 class="article-title"><a lang="{lang}" hreflang="{lang}" href="../{path}/">{title}</a></h2>
      </li>'''
        entries.append((day, entry))

    if not entries:
        raise SystemExit("No articles found in articles/.")
    entries.sort(key=lambda item: item[0], reverse=True)
    pages[DOCS / "articles/index.html"] = archive.format(entries="\n".join(e for _, e in entries))
    for target, html in pages.items():
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(html, encoding="utf-8")


if __name__ == "__main__":
    build()
