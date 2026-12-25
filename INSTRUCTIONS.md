# Working on mazuh.com

The HTML and CSS live in `docs/`.

## Local preview

On macOS, you need Make (included in the Xcode Command Line Tools) and Python 3.7 or newer.

Run `make serve` from the repository root and open <http://127.0.0.1:8000> in a browser on the same computer.

## Preview from another device

1. Connect both devices to the same trusted local network.
2. Run `make lan` from the repository root. On macOS, `caffeinate -i make lan` keeps the computer awake during the preview.
3. Open the printed Network URL in a browser on the other device. You can also use the Bonjour URL if the device supports it.

Use this mode only on trusted networks. It listens on all IPv4 interfaces, so anyone who can reach the server on port 8000 can read the site without a password.

If neither address works, check that the computer running the server is awake, the firewall allows incoming connections to Python, and the network allows devices to communicate. Guest networks often isolate devices.

Both commands use port 8000, so stop one preview before starting the other. For either preview, save your changes and reload the page. Press Ctrl+C in Terminal to stop the server.

## Launch checklist

### On the network preview

- [ ] Open the homepage on a phone or tablet. Follow **All articles** to **Problema da mochila**. Rotate the screen and zoom in. Check that the code and diagrams fit without scrolling the page sideways.
- [ ] Turn on VoiceOver or TalkBack. Navigate by heading and link. Confirm that the archive reads as a list, the article title and linked diagram make sense aloud, and **Todos os artigos** and **Início** take you back.
- [ ] Check that [LinkedIn](https://www.linkedin.com/in/mazuh/) opens the right profile.
- [x] In the 2022 article *Aprenda tudo sobre “reduce” (ou “fold”)*, follow “também chamada fold” in the opening paragraph. It should open [a Quora question about fold and reduce](https://www.quora.com/Is-there-a-difference-between-fold-and-reduce-in-functional-languages).

### Email and live site

- [ ] Once forwarding is set up, send a test from a different account to `info@mazuh.com`. Confirm it reaches the intended inbox.
- [ ] After deployment, open [mazuh.com](https://mazuh.com/) and [the archive](https://mazuh.com/articles/). Confirm the new homepage, favicon and dated article links work.
- [ ] Paste the [homepage](https://mazuh.com/) and [Problema da mochila](https://mazuh.com/2024/06/18/problema-da-mochila-algoritmo-para-empacotar-itens-com-maior-valor-sem-exceder-o-peso/) URLs into separate message drafts. Check that the homepage preview shows Marcell's classroom photo (or the MS logo on platforms using the compact Twitter card) and the article preview shows its cover, with the correct titles and descriptions if displayed.

## Publish a technical article

Use Git and [Pandoc](https://pandoc.org/installing.html) in addition to the preview tools. On a Mac with Homebrew, run `brew install pandoc` once if needed. Check with `pandoc --version` (tested with 3.9). Local image sizing uses macOS’s built-in `sips`.

### Write

From the repository root, create `articles/2026-12-23-checking-a-diff.md` with this example. Replace the sample with your own writing before publishing.

```markdown
---
title: "Checking a diff before committing"
lang: en
description: "Use git diff --cached to review exactly what Git will include in your next commit."
---

What will the next commit contain?

## Review the staged changes

Run `git diff --cached` to see the lines you staged.
```

- Write a plain-text title in double quotes. Escape any double quotes inside it as `\"`. Start sections at `##` because the template supplies the main heading.
- Set `lang` to `en` or `pt-BR`. The archive lists the newest dates first. Every Markdown file in `articles/` is included, even with a future date. Keep drafts elsewhere.
- Write an optional double-quoted `description` in the article’s language for search results and shared links. Without it, the build uses the first nonempty paragraph, shortened to 160 characters. Check the generated description if the article starts with a quotation or an image.
- Name the file `YYYY-MM-DD-article-name.md` so sorting by name puts articles in chronological order. The build reads the publication date from the filename. Use lowercase letters, digits and single hyphens after the date. Keep the filename stable after publishing because it determines the URL. Renaming or deleting a source leaves the old page on disk for you to review.
- For an optional image, put the file beside the generated page after the first build. For example, use `![Staged changes in the terminal](../docs/2026/12/23/checking-a-diff/diff.png)` and rebuild.
- For an optional cover, save a JPEG named `cover.jpg` beside the generated page and make it the first Markdown image in the article. This filename enables the wider cover layout and uses the cover in link previews. Give it descriptive alt text in the article's language. Articles without a cover use the MS logo in previews.

### Build and preview

```sh
make build
make lan
```

Open `/articles/` at the printed address in your browser. Follow the newest link to `/2026/12/23/checking-a-diff/`, check the date and language, then try the archive and home links. The homepage selection stays as written in `docs/index.html`.

Both preview commands serve the existing files in `docs/`. After editing Markdown or a template in `templates/`, run `make build` in another terminal and reload. Stop the preview with Ctrl+C.

### Check the site

Run `make check` from the repository root with the same tools as `make build`. GitHub Actions runs it on macOS with Pandoc 3.9 on every push and pull request. Use that version locally if another release produces different HTML.

The check renders articles and the archive in memory and compares them with the files in `docs/`. If a page is stale, run `make build`, review the diff and run `make check` again. If a source was renamed or removed, review the old published page before deciding what to keep at its URL.

It also checks basic HTML structure, IDs, language, image alternatives, local links and fragments, icons and sharing metadata. It leaves files untouched and skips external requests. Continue to review the layout, keyboard navigation and wording in a browser.

### Publish

Rebuild and review the changes. Commit the source, generated page (including any images) and archive together. Adjust the paths and message to match your article.

```sh
make build
make check
git status --short
git add -- articles/2026-12-23-checking-a-diff.md docs/2026/12/23/checking-a-diff/ docs/articles/index.html
git diff --cached
git commit -m "docs: publish Checking a diff before committing"
git push origin main
```

GitHub Pages serves the committed files from `docs/` once configured. Verify the archive and article on the live site after deployment.
