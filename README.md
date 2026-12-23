# mazuh.com

My personal website. The HTML and CSS live in `docs/`.

## Local preview

On macOS, you need Make (included in the Xcode Command Line Tools) and Python 3.7 or newer.

Run `make serve` from the repository root and open <http://127.0.0.1:8000> on your Mac.

## iPad preview

1. Connect the Mac and iPad to the same trusted Wi-Fi network.
2. Run `make ipad` on the Mac. To prevent idle sleep during the preview, run `caffeinate -i make ipad` instead.
3. Open the printed Bonjour URL in Safari on the iPad. If it fails, try the Network URL.

Use this mode only on trusted networks. It listens on all IPv4 interfaces, so anyone who can reach the Mac on port 8000 can read the site without a password.

If neither address works, check that the Mac is awake, the firewall allows incoming connections to Python, and the Wi-Fi network allows devices to communicate. Guest networks often isolate devices.

Both commands use port 8000, so stop one preview before starting the other. For either preview, save your changes and reload the page. Press Ctrl+C in Terminal to stop the server.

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

### Build and preview

```sh
make build
make ipad
```

Open `/articles/` at the printed address in Safari. Follow the newest link to `/2026/12/23/checking-a-diff/`, check the date and language, then try the archive and home links. The homepage selection stays as written in `docs/index.html`.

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
