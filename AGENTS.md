# Working on mazuh.com

## Purpose and voice

Marcell (Mazuh) is a software engineer who builds independent software and occasionally writes about engineering. Replace his WordPress site with a fast, minimal static home where visitors can discover his projects, writing, interests and ways to reach him. Connect these parts of his life without duplicating his résumé, repository list or literary publication.

- Lead with real content and a personal voice. Skip placeholders, corporate polish and generic marketing copy. Every feature needs a clear purpose and should be enjoyable to maintain.
- Use English for the site, documentation, code, comments, commits and technical communication. Existing Portuguese articles may stay in Portuguese.
- Consult relevant public sources for the current milestone. Never invent personal facts, achievements, projects or contact details. Ask Marcell when wording or intent needs confirmation.

| Reference | Use |
| --- | --- |
| [Current site](https://mazuh.com/) and [articles](https://mazuh.com/artigos/) | Existing voice and technical writing |
| [GitHub](https://github.com/Mazuh) | Project discovery and repository links |
| [LinkedIn](https://www.linkedin.com/in/mazuh/) | Professional profile and résumé |
| [Caderno de Mazuh](https://notebook.mazuh.com/) | Portuguese personal and literary writing. Link only, with no embeds, copies or synchronization. |

## Design and engineering

- Keep every iteration responsive and accessible on phones, tablets and desktops. Let real content shape the minimalist Dracula-inspired dark theme. Favor thoughtful typography, generous whitespace and subtle personality. Save broad visual refinement for milestone 07.
- Avoid generic portfolio layouts, excessive cards, gradients, unnecessary animation, decorative clutter and oversized marketing sections.
- Serve static files from `docs/` compatible with GitHub Pages. Use semantic HTML, vanilla CSS and native browser features. JavaScript requires explicit justification and Marcell's approval. No frontend frameworks, npm, Node.js or external runtime dependencies.
- Use Markdown and Pandoc for technical articles. Automate with Make and standard Unix utilities, using the Python standard library when appropriate. Keep the workflow small and easy to resume after years away. Avoid a general-purpose site generator and recurring infrastructure costs.
- Keep `make serve` for local preview and `make lan` for preview from any device on a trusted network. Keep preview and publishing instructions in [INSTRUCTIONS.md](INSTRUCTIONS.md).
- Leave WordPress export, migration and cancellation, domain management, DNS, email forwarding, GitHub Pages deployment configuration and external infrastructure to Marcell. Never import WordPress content automatically.

## Roles and iteration

Marcell owns product direction, personal content, creative decisions and final approval. The primary agent is technical lead and owns integration, consistency, verification and the result. Keep decisions, coordination and feedback in the main conversation.

Use specialized subagents for substantial independent exploration, research, design, editorial work, implementation, review or testing when useful. Request concise, actionable findings. Keep trivial work local and never assign concurrent edits to the same files.

Marcell often works from an iPad connected to his Mac, but he may review the site on any device.

Marcell often dictates requests. When a phrase has more than one plausible meaning that would change the work, ask a short question or offer a clarification form.

1. Read this file and [ROADMAP.md](ROADMAP.md). Inspect the implementation and working tree. Preserve unrelated changes and never overwrite Marcell's work.
2. Identify the current milestone and open tasks. Reconcile them with Marcell's request and preferences. Work on one milestone at a time.
3. Make the smallest cohesive change. Verify affected behavior and layouts, including the preview workflow where relevant.
4. Update the roadmap, explain what changed and what to review, and report any verification gaps. Allow repeated rounds of feedback and adjustments. Wait for Marcell's approval before advancing.

At the end of every task:

- Consider whether a simple check in `make check` would prevent a recurring mistake. Keep CI boring. Add a check only when its value justifies maintaining it.
- Make sure the network preview is running on a trusted network. Reuse the existing server or start `make lan`, verify the current network URL and include a clickable preview link in the final reply. Leave the server running. Finish the task without waiting for Marcell to test it.

## Progress and Git

- Run read-only checks such as `grep`, `git status` and `git diff` in the sandbox, separately from commands that need elevated access.
- Read the absolute repository root with `git rev-parse --show-toplevel`. Use that literal path in separate `git -C <root> add -- <paths>` and `git -C <root> commit -m "<message>"` commands to match this checkout’s local rules in `.codex/rules/git.rules`. Stage explicit paths, check the staged diff before committing and keep approvals project-local.
- Require explicit authorization for destructive operations and system changes.
- Treat `ROADMAP.md` as the source of truth for progress. Check finished deliverables as agreed tasks are completed. Keep unfinished work unchecked. Record relevant decisions and update the current milestone. Check a milestone only after all acceptance criteria are met and Marcell approves.
- Keep enduring conventions here, human instructions in INSTRUCTIONS.md and completed changes in Git history. At milestone close, ensure a fresh conversation can continue from the repository alone. Omit temporary discussions and rejected drafts.
- Once approved, commit without asking again. Prefer one cohesive commit per approved milestone, splitting when useful. Always include corresponding roadmap updates in the same commit as the work. Verify the diff and checklist agree.
- Use concise English Conventional Commits such as `feat: showcase selected projects`. Never push without an explicit request.
