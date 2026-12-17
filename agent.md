# agent.md — repo context for AI agents

Read this first. It contains everything needed to work on this repo without re-reading every file.

---

## 1. What this repo is

A **GitHub profile README** repo for **Rakibul Hasan Rakib** (`r-akib-77`).

- Live profile: <https://github.com/r-akib-77>
- The entire deliverable is **two things**: `Readme.md` (root) and `assets/*.svg`.
- No build step, no application code, no CI, no dependencies.
- The root file is spelled `Readme.md` (capital R). GitHub renders it as the profile README — confirmed on the live profile, which shows `r-akib-77 / Readme.md`. **Do not rename it** unless asked.

---

## 2. Owner facts — use only these, never invent more

| Fact | Value | Source |
|---|---|---|
| Name | Rakibul Hasan Rakib | existing README |
| Role | Full-Stack Engineer | existing README |
| GitHub | `r-akib-77` | profile |
| Codeforces | `rakib_NP` | existing README (verified via CF API) |
| Email | rakibulhasanrakib2004@gmail.com | existing README |
| CP team | **Null Pointer**, role **Team leader** | pre-redesign README |
| Company / location | Vertexora Solutions, Dhaka, Bangladesh | GitHub profile sidebar |

**Role on all six featured projects: `Full-stack developer`** — confirmed by the user on 2026-12-17.
Those repos are owned by the **`britsync07-prog`** account. Never imply sole authorship; the Projects section states this explicitly.

---

## 3. `Readme.md` structure (order is intentional)

1. **Hero** — `<div align="center">` containing: `<picture>` (hero.svg / hero-mobile.svg), 4 badge images, 3 linked contact-button images.
2. `## About` — 3 sentences.
3. `## Featured Projects` — one-sentence note about `britsync07-prog`, then an HTML `<table>` with 6 cards (2 columns × 3 rows).
4. `## Tech Stack` — `<picture>` (tech-stack.svg / tech-stack-mobile.svg).
5. `## Competitive Programming` — `<picture>` (competitive-programming.svg / -mobile.svg) + a markdown link line to the Codeforces profile.
6. `## GitHub Activity` — `<picture>` with **live third-party cards only**.
7. `## Contact` — 3 bullet links (email, GitHub, Codeforces).

Section headings are plain `##`, no numbering, no emojis.

### Project card template (inside `<td>`)

```html
<td width="50%" valign="top">

<h3>NAME</h3>

<p>One-line description, max 15 words.</p>

<p><code>Tag</code> <code>Tag</code> <code>Tag</code></p>

<p>Role: Full-stack developer</p>

<p><a href="REPO_URL">View repository →</a></p>

</td>
```

### The six projects (order matters)

| # | Name | Repo | Tags |
|---|---|---|---|
| 1 | BritCRM | `britsync07-prog/crm` | Next.js, TypeScript, Prisma, LiveKit, MCP |
| 2 | AHS Vault | `britsync07-prog/ahs-app` | Rust, Tauri, Go, React, Kotlin |
| 3 | BritTube | `britsync07-prog/BritTube` | FastAPI, Python, Next.js, MoviePy, MCP |
| 4 | MailSender | `britsync07-prog/mailsender` | TypeScript, Node.js, PostgreSQL, Redis, SMTP |
| 5 | BritTrade AI | `britsync07-prog/britTrade` | React, Node.js, CCXT, SQLite |
| 6 | BlackDesck | `britsync07-prog/stripepay` | Laravel, React, MySQL, Stripe |

Descriptions and tags were taken from each repo's own README. Re-read those READMEs before changing a description — do not guess.

---

## 4. Assets (13 files)

| File | viewBox | Displayed as | Contents |
|---|---|---|---|
| `hero.svg` | `0 0 1000 144` | `width="100%"` | name 40px, role 20px, value line 16px |
| `hero-mobile.svg` | `0 0 360 160` | mobile `<source>` | name 26px, role 20px, value on 2 lines |
| `badge-fullstack.svg` | `0 0 200 44` | `width="200"` | "Full Stack" |
| `badge-product.svg` | `0 0 200 44` | `width="200"` | "Product Builder" |
| `badge-ai-mcp.svg` | `0 0 200 44` | `width="200"` | "AI and MCP" |
| `badge-open-build.svg` | `0 0 200 44` | `width="200"` | "Open to build" |
| `contact-github.svg` | `0 0 272 56` | `width="272"` | GitHub / r-akib-77 |
| `contact-codeforces.svg` | `0 0 272 56` | `width="272"` | Codeforces / rakib_NP |
| `contact-email.svg` | `0 0 272 56` | `width="272"` | Email / Send a message |
| `tech-stack.svg` | `0 0 1000 200` | `width="100%"` | 4 cards: Frontend, Backend, Data, DevOps |
| `tech-stack-mobile.svg` | `0 0 360 848` | mobile `<source>` | same 4 groups, stacked |
| `competitive-programming.svg` | `0 0 1000 128` | `width="100%"` | 2 cards: Team / Codeforces |
| `competitive-programming-mobile.svg` | `0 0 360 272` | mobile `<source>` | same 2 cards, stacked |

**All 4 badges are identical in size; all 3 contact buttons are identical in size.** Keep it that way.

### Geometry constants (keep edits consistent)

- **hero.svg** — text x=24; name baseline 56; role baseline 88; value baseline 116.
- **hero-mobile.svg** — text x=24; name baseline 44; role baseline 74; value baselines 102 and 126.
- **badges** — icon 20×20 at (16,12); label x=48, baseline 26.
- **contact buttons** — icon 20×20 at (18,18); label x=52 baseline 23; value x=52 baseline 43.
- **tech-stack.svg** — 4 cards 238×200 at x = 0, 254, 508, 762 (16px gaps); title baseline 40; item baselines 72, 96, 120, 144, 168; text x = cardX + 24.
- **tech-stack-mobile.svg** — 4 cards 312×200 at x=24, y = 0, 216, 432, 648; text x=48.
- **competitive-programming.svg** — 2 cards 492×128 at x = 0, 508; label baseline 36; title baseline 68; sub baseline 96.
- **competitive-programming-mobile.svg** — 2 cards 312×128 at x=24, y = 0, 144.

---

## 5. Design system (tokens)

**Colours — these six only:**

| Token | Hex | Use |
|---|---|---|
| background | `#020617` | hero card fill |
| card | `#0F172A` | all inner cards |
| border | `#1E293B` | 1px strokes |
| text | `#F8FAFC` | primary text |
| muted | `#94A3B8` | secondary text |
| accent | `#38BDF8` | single accent |

**Fonts:**
- Sans (headings + body): `-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif`
- Mono (handles / tech labels only): `ui-monospace, SFMono-Regular, Menlo, Consolas, 'Liberation Mono', monospace`
- **No web fonts.** Fira Code / Inter / JetBrains Mono do not load in SVGs on GitHub.

**Type scale (1000px-wide SVGs) — only these sizes:** 40 (name), 26 (section title), 20 (card title), 16 (body), 14 (label). Nothing below 14px.
**Weights:** 400 and 600 only.

**Spacing / shape:** 8px grid, 24px card padding, 16px gaps, 12px radius, 1px borders. Cards in a row have identical width and height.

---

## 6. Hard rules (from the 2026-12-17 redesign brief)

Do not break these without asking:

- Palette, type scale and weights above — nothing else.
- No animations, no typing SVGs, no letter-spaced all-caps paragraphs, no emojis in headings, no fake terminal, no wave footer.
- **Never invent stats, numbers, awards or experience.** The only numbers on the page come from live endpoints.
- Every image needs `alt` text. Every link must work.
- No clipped or overflowing text; must stay readable on a phone.
- Project cards: name, description ≤ 15 words, 3–5 tags, repo link, role line.

### Deliberate deviations (don't "fix" silently)

1. **Mobile variants use a 360px viewBox, not 1000px.** A 1000px SVG in a 358px phone column renders 16px text at ~6px. The three full-width desktop SVGs are 1000px as specified; each has a `-mobile.svg` twin switched via `<picture><source media="(max-width: 600px)" srcset="…">`.
2. **Email button reads "Send a message"**, not the address — a 30-char address cannot fit at 16px in a button that must match the other two. The address is in the Contact section.
3. **Projects are an HTML table, not SVG** — SVG images cannot contain working links. On mobile GitHub wraps the cells; text stays full-size.
4. **GitHub Activity is third-party live data.** The service truncates the display name (`Md. Rakib...`); that is the service, not the layout.
5. **`<picture>` + relative `srcset` is verified in Chrome, not yet on github.com.** Worth eyeballing after the first push; worst case phones fall back to the desktop asset.

---

## 7. Live endpoints used

```
https://github-profile-summary-cards.vercel.app/api/cards/profile-details?username=r-akib-77&bg_color=020617&title_color=38BDF8&text_color=94A3B8&border_color=1E293B&icon_color=38BDF8
https://github-profile-summary-cards.vercel.app/api/cards/stats?username=r-akib-77&bg_color=020617&title_color=38BDF8&text_color=94A3B8&border_color=1E293B&icon_color=38BDF8
```

`profile-details` (700×200) on desktop; `stats` (340×200) on mobile. Other cards exist (`repos-per-language`, `productive-time`, `most-commit-language`) if the section is ever reworked.

---

## 8. How to verify a change

1. **Preview render** — build an HTML page with GitHub's `.markdown-body` CSS. Desktop: 895px card with 26px padding = **843px content**. Phone: 390px viewport − 16px padding = **358px content**. Screenshot with headless Chrome (`--headless=new --screenshot=…`). Note: Chrome on Windows clamps `--window-size` to a ~485px viewport, so for phone renders use a fixed-width wrapper (or a 390px iframe) instead of a narrow window.
2. **Overflow check** — inline every SVG into a page, measure `getBBox()` of each `<text>` against its card rect and the viewBox, print results with `--dump-dom`. Target: 0 failures.
3. **Rule audit** — grep assets for `font-size`, `font-weight`, hex colours, `<animate`, `letter-spacing`, web-font names.
4. **Link check** — HEAD each URL. Codeforces returns **403 to bots**; verify the handle with `https://codeforces.com/api/user.info?handles=rakib_NP` instead.

Helper scripts used for the redesign (`gen_assets.py`, `build_preview.py`, `build_check.py`) live in `C:\Users\rakib\AppData\Local\Temp\opencode\` and are **not** part of the repo — recreate them if needed. The SVGs are plain hand-editable files; just keep them on the tokens above.

---

## 9. Current state (as of 2026-12-18)

- The redesign is **complete and verified**: 13 assets, 77 text nodes, 0 overflow failures, palette/size/weight audits passing.
- Changes are **staged but not committed or pushed** (`git status` shows M/A/D entries).
- Nine legacy assets were deleted in the redesign (recoverable from git history): `github-stats.svg`, `stats.svg`, `languages.svg`, `profile-view.svg`, `terminal.svg`, `null-pointer.svg`, `null-pointer-team.svg`, `what-i-build.svg`, `profile-info.svg`.
- `.opencode/` is staged but is **not** profile content — it is local agent tooling (design skills) and includes `__pycache__` artifacts created by running those skill scripts. Consider unstaging it or adding it to `.gitignore`.
- Open items: confirm the `<picture>` mobile swap works on github.com after the first push.
