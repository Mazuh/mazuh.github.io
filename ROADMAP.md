# mazuh.com roadmap

Build a personal home for Marcell (Mazuh) where visitors can discover his independent software, technical articles and interests beyond engineering.

**Current position** — Marcell approved the implementation of step 10. Verify the first GitHub Actions run after pushing. Marcell will test on a mobile browser with a screen reader for step 09 later. Marcell will configure email forwarding for `info@mazuh.com`.

Deliverable checkboxes track finished work. Milestone checkboxes also require acceptance and Marcell's approval. Follow [AGENTS.md](AGENTS.md) for each iteration.

- [x] 01. Hello World
- [x] 02. About me
- [x] 03. My projects
- [x] 04. Beyond software
- [x] 05. Technical writing
- [x] 06. Writing and publishing
- [x] 07. Visual identity and refinement
- [x] 08. Sharing and discoverability
- [ ] 09. Accessibility and final polish
- [ ] 10. Automated checks

## 01. Hello World

Establish a working static site and a reliable preview loop.

- [x] Serve the Hello World page from `docs/index.html`.
- [x] Apply a responsive Dracula-inspired dark theme in `docs/style.css`.
- [x] Declare the dark color scheme in HTML before loading the stylesheet.
- [x] Provide a local server with `make serve`.
- [x] Support preview from another device with `make lan` and a network or Bonjour address.
- [x] Document prerequisites, preview commands and troubleshooting in [INSTRUCTIONS.md](INSTRUCTIONS.md).

**Acceptance** — Marcell can follow [INSTRUCTIONS.md](INSTRUCTIONS.md), see the dark Hello World page locally and on another device, and reload after saving edits.

## 02. About me

Give visitors a brief, personal introduction in Marcell's own voice.

- [x] Introduce Marcell and his preferred nickname, Mazuh.
- [x] Describe what he does in a few authentic lines. Consult him on personal wording as needed.
- [x] Include relevant social and professional links.
- [x] Confirm a contact method with Marcell and add it to the homepage.

**Acceptance** — Visitors can quickly tell who Mazuh is, what he does and how to reach him. Marcell recognizes his voice in the copy, and visitors can follow LinkedIn for the full résumé.

## 03. My projects

Make independent software a central reason to visit the site.

- [x] Explore Marcell's public GitHub repositories.
- [x] Discuss the shortlist with Marcell and agree on featured projects.
- [x] Present the selection with a plain-language explanation of what each project does and why it helps.
- [x] Link to relevant applications, repositories, documentation or demos.

**Acceptance** — Visitors can find the projects easily, understand which ones might help them without knowing the technology stacks, and follow a working link to try or explore each one.

## 04. Beyond software

Introduce Marcell's personal reflections, literary criticism, book reviews and essays.

- [x] Add a short personal section about these interests.
- [x] Identify [Caderno de Mazuh](https://notebook.mazuh.com/) as a Portuguese-language Substack publication and link directly to it.
- [x] Keep the section independent of Substack embeds, copied posts and synchronization.

**Acceptance** — Visitors know what to expect and which language they will read before following the link. The section works without loading anything from Substack.

## 05. Technical writing

Help readers discover and enjoy technical articles. Marcell selected “Problema da mochila” for the homepage and approved a one-time conversion of all five public WordPress posts. Keep their dated URLs and use Markdown in `articles/` for future writing.

- [x] Select the first article with Marcell and feature a curated selection on the homepage.
- [x] Create a dedicated archive.
- [x] Convert all five approved articles to Markdown and serve their HTML pages and embedded images locally.
- [x] Support English and Portuguese with visible language indicators, correct HTML language attributes and publication dates.
- [x] Set readable long-form typography and style code blocks, images, quotations, lists and tables.
- [x] Connect articles, archive and homepage with simple navigation.

**Acceptance** — Readers can choose an article by topic, language and date, read it comfortably on a phone or desktop without page-wide horizontal scrolling, then return to the archive or home.

## 06. Writing and publishing

Let Marcell publish a technical article from one Markdown source through a simple Git workflow.

- [x] Use `YYYY-MM-DD-article-name.md` for chronological sorting and the publication date. Keep only the title and language in the Markdown header and use a reusable HTML template.
- [x] Convert Markdown with Pandoc and generate the archive automatically using Make and standard Unix tools.
- [x] Keep homepage features manually curated.
- [x] Provide simple build and preview commands compatible with `make lan`.
- [x] Document a complete worked example in [INSTRUCTIONS.md](INSTRUCTIONS.md), from writing and previewing to publishing with Git.

**Acceptance** — Following the example, Marcell can create one Markdown file, preview the article and updated archive on another device, and publish through Git without editing generated HTML or changing the featured selection.

## 07. Visual identity and refinement

Marcell chose Index for the technical site, with numbered sections, monospace labels and side-by-side project names and descriptions on wider screens.

- [x] Compare visual alternatives with Marcell using actual pages and gather feedback before choosing a direction.
- [x] Refine typography, color, spacing, proportions, layout and hierarchy.
- [x] Clarify links and interactive states.
- [x] Refine project presentation and long-form reading.
- [x] Check consistency across pages on mobile, tablet and desktop.

**Acceptance** — Marcell has compared and approved the direction. Visitors can scan projects, identify links and comfortably read articles across screen sizes, with a consistent visual identity throughout.

## 08. Sharing and discoverability

Help people recognize pages in search results and shared links.

- [x] Write meaningful titles and meta descriptions and add a favicon.
- [x] Add Open Graph and appropriate article metadata.
- [x] Check local social previews for the homepage and an article.
- [x] Assess whether a sitemap and `robots.txt` would help. Add them where useful.

Keep the existing page titles. Reuse the original WordPress MS logo for the favicon, Apple touch icon and sharing thumbnail. Give each page its own description. Articles can supply a description in Markdown or use the opening paragraph. Verify live social cards after deployment.

Skip a sitemap while all seven pages are linked from the homepage or archive. There are no crawler restrictions to put in `robots.txt`.

**Acceptance** — Visitors can distinguish the site and individual articles by their titles and descriptions. Shared previews accurately identify the linked page, and the favicon is recognizable in a browser tab.

## 09. Accessibility and final polish

Review the complete visitor and author experience. Use independent specialist reviews where useful.

- [ ] Check semantic HTML, screen reader navigation and image alternatives.
- [x] Verify keyboard navigation, visible focus and color contrast.
- [ ] Test responsive layouts and browser compatibility, including a mobile browser.
- [x] Check for broken links, performance issues and unnecessary complexity.
- [x] Keep the README to the site title and description. Place the copyright notice in the site footer.
- [x] Follow the developer and publishing documentation and correct gaps.
- [x] Fix issues, retest affected flows and document remaining limitations.

Chromium and macOS WebKit passed layout checks on all seven pages at 320, 390, 768, 1024 and 1440 pixels. All 19 code examples wrap within their containers. Chromium keyboard and accessibility tree checks covered every link. The example in [INSTRUCTIONS.md](INSTRUCTIONS.md) passed in a temporary copy with Pandoc 3.9.

All local references resolved. Automated external checks were inconclusive for LinkedIn, Quora and two Portuguese Stack Overflow links. In a mobile browser, check the archive list, article navigation, code wrapping and linked images with a screen reader.

**Acceptance** — Visitors can navigate by keyboard, find projects and read articles across supported browsers and screen sizes. Marcell can resume previewing and publishing from the documentation and has reviewed any remaining limitations.

## 10. Automated checks

Give Marcell one command to catch regressions across the whole site before publishing. Keep the checks small, use the Python standard library and leave deployment unchanged.

- [x] Add `make check`. Rebuild articles and the archive in memory and compare them with `docs/` to catch missing or stale HTML without changing the working tree.
- [x] Check internal links, fragments, images and stylesheets. Keep external requests out of the checks.
- [x] Check basic HTML structure, duplicate IDs, page titles, language attributes and image alternatives. Allow empty alternatives for decorative images.
- [x] Check descriptions, canonical URLs, Open Graph metadata, article dates and icons.
- [x] Run the same command in one GitHub Actions workflow on pushes and pull requests. Account for the build’s use of macOS `sips` and use a consistent Pandoc version.
- [x] Document the command in [INSTRUCTIONS.md](INSTRUCTIONS.md) and verify that failures identify the affected file and the problem.

Local verification used the same Pandoc 3.9 archive as CI. Confirm the first GitHub Actions run after pushing.

**Acceptance** — A clean checkout passes locally and on GitHub. A stale article, broken local link or missing description fails the check with a useful message. Running the checks leaves source and published files untouched.
