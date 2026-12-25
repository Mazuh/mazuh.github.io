"""Render technical articles and their archive from the repository root."""

import json
import re
import shutil
import subprocess
from datetime import date
from html import escape, unescape
from pathlib import Path
from textwrap import shorten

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
    if not separator or lines[:1] != ["---"] or not body.strip():
        raise ValueError("expected a header between --- lines and an article body")
    fields = dict(line.split(": ", 1) for line in lines[1:])
    if len(fields) != len(lines) - 1:
        raise ValueError("duplicate header field")
    description = fields.pop("description", None)
    if fields.keys() != {"title", "lang"} or fields["lang"] not in ("en", "pt-BR"):
        raise ValueError("expected title and lang (en or pt-BR)")
    title = json.loads(fields["title"])
    if not isinstance(title, str) or not title.strip():
        raise ValueError("expected a nonempty double-quoted title")
    if description is not None:
        description = json.loads(description)
        if not isinstance(description, str) or not description.strip():
            raise ValueError("expected a nonempty double-quoted description")
    return day, slug, fields["lang"], escape(title), description, body


def excerpt(body):
    for paragraph in re.findall(r"<p>(.*?)</p>", body, re.DOTALL):
        text = unescape(re.sub(r"<[^>]+>", "", paragraph)).strip()
        if text:
            return shorten(text, width=160, placeholder="…")
    raise ValueError("provide a description for an article without prose")


def render(markdown, folder):
    html = subprocess.check_output(
        ["pandoc", "-f", "markdown-implicit_figures-smart", "-t", "html5",
         "--wrap=none", "--syntax-highlighting=none"],
        input=markdown, encoding="utf-8",
    )

    cover = None

    # Markdown links point from articles/ to the images beside the published page.
    def image(match):
        nonlocal cover
        name, alt = match.groups()
        path = folder / name
        if not path.is_file():
            raise ValueError(f"missing image {path}")
        info = subprocess.check_output(
            ["sips", "-g", "pixelWidth", "-g", "pixelHeight", str(path)], text=True
        )
        width, height = re.findall(r"pixel\w+: (\d+)", info)
        alt = alt or ""
        attributes = 'loading="lazy"'
        if name == "cover.jpg":
            cover = (width, height, alt)
            attributes = 'loading="eager" draggable="false"'
        return f'<img src="{name}" alt="{alt}" width="{width}" height="{height}" {attributes}>'

    html = html.replace(f'href="../{folder}/', 'href="')
    prefix = re.escape(f"../{folder}/")
    body = re.sub(rf'<img src="{prefix}([^"/]+)"(?: alt="([^"]*)")? />', image, html).rstrip()
    return body, cover


def render_pages():
    if not shutil.which("pandoc"):
        raise SystemExit("Install Pandoc first (see INSTRUCTIONS.md).")
    article = Path("templates/article.html").read_text(encoding="utf-8")
    archive = Path("templates/archive.html").read_text(encoding="utf-8")
    pages = {}
    entries = []
    for source in sorted(Path("articles").glob("*.md")):
        try:
            day, slug, lang, title, description, markdown = metadata(source)
            path = day.isoformat().replace("-", "/") + "/" + slug
            folder = DOCS / path
            body, cover = render(markdown, folder)
            description = description or excerpt(body)
        except (ValueError, OSError, subprocess.CalledProcessError) as error:
            raise SystemExit(f"{source}: {error}") from error

        pt = lang == "pt-BR"
        image_path = "mazuh.jpg"
        image_alt = "Letras M e S sobrepostas dentro de um círculo segmentado" if pt else "Overlapping M and S inside a segmented circle"
        image_width = image_height = "512"
        twitter_card = "summary"
        if cover:
            image_path = f"{path}/cover.jpg"
            image_width, image_height, image_alt = cover
            image_alt = image_alt or title
            twitter_card = "summary_large_image"
        english = f"{day.day} {MONTHS[day.month - 1]} {day.year}"
        portuguese = f"{day.day} de {MESES[day.month - 1]} de {day.year}"
        pages[folder / "index.html"] = article.format(
            lang=lang, title=title, date=day, body=body,
            path=path, description=escape(description),
            locale="pt_BR" if pt else "en_US",
            image_path=image_path, image_width=image_width, image_height=image_height,
            image_alt=image_alt, twitter_card=twitter_card,
            author_prefix="Por" if pt else "By",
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
    return pages


if __name__ == "__main__":
    for target, html in render_pages().items():
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(html, encoding="utf-8")
