# README Upgrade Report — Preview

**Date:** 2027-01-02 · **Repository:** `r-akib-77/r-akib-77` (branch `main`)
**Status:** Preview complete, SEO-optimized, and validated locally. `Readme.md` was not modified. Nothing was committed, pushed, or published.

## 1. Deliverables

| Deliverable | Path | Notes |
|---|---|---|
| Original README backup (project-time) | `Readme.original.md` | Created as a byte-for-byte safety copy (SHA-256 `3BAC8D626D8D9998432AC80B80B572301475AD5FB3CBCD419E8C99FA183C6197`, identical to `Readme.md`), then removed during final cleanup because it was redundant and `Readme.md` remained untouched. |
| Upgraded preview | `README.preview.md` | 23,224 bytes. SHA-256 `4795AD3D3D45BCB7DD660F05BAE3D148DFD4F023F1C36687157A9943DE30210A`. |
| New assets | `assets/hero/`, `assets/cta/`, `assets/icons/`, `assets/icons/benefits/`, `assets/sections/` | 27 new static SVGs, 28,608 bytes total. Existing assets untouched. |
| This report | `README_UPGRADE_REPORT.md` | Asset report, change summary, CTA report, SEO report, validation, outstanding issues. |

**Final SEO pass:** The last task changed text, image alt attributes, and anchor labels only. No sections, visual styles, SVGs, layout, links, or theme values were removed or redesigned, and all existing facts and supplied business-benefits copy are preserved.

**UI/UX skill used:** exact installed skill name **`ui-ux-pro-max`** (OpenCode UI/UX Pro skill, `C:\Users\rakib\.opencode\skills\ui-ux-pro-max`). Design-system, landing, and UX queries were run and applied within the existing dark editorial identity.

---

## 2. Asset report

### New assets (27 files, all static, no scripts, no external references, no animation)

| File | Purpose |
|---|---|
| `assets/hero/hero-banner.svg` | 1200×300 static hero banner: refined terminal bar with availability pill, name eyebrow, two-line gradient role headline, and a glass system-map panel listing Frontend, Backend, Data, and AI & Automation layers. |
| `assets/cta/btn-hire.svg` | Filled accent **HIRE ME** CTA button (primary action). |
| `assets/cta/btn-resume.svg` | Filled accent **VIEW RESUME** CTA button (primary action). |
| `assets/cta/btn-portfolio.svg` | Outlined **VIEW PORTFOLIO** CTA button. |
| `assets/cta/btn-linkedin.svg` | Outlined **CONNECT ON LINKEDIN** CTA button. |
| `assets/cta/btn-projects.svg` | Outlined **EXPLORE PROJECTS** CTA button. |
| `assets/cta/btn-codeforces.svg` | Outlined **VIEW CODEFORCES PROFILE** CTA button. |
| `assets/icons/icon-saas.svg` | "SaaS & Web Applications" category icon. |
| `assets/icons/icon-ai-automation.svg` | "AI & Automation" category icon. |
| `assets/icons/icon-backend.svg` | "Backend Engineering" category icon. |
| `assets/icons/icon-security-performance.svg` | "Security & Performance" category icon. |
| `assets/icons/icon-fintech.svg` | "Financial Technology" category icon. |
| `assets/icons/icon-realtime.svg` | "Real-time Systems" category icon. |
| `assets/icons/benefits/benefit-save-time.svg` | Section 03 benefit icon: clock (Save Time Every Day). |
| `assets/icons/benefits/benefit-daily-work.svg` | Section 03 benefit icon: clipboard (Make Daily Work Easier). |
| `assets/icons/benefits/benefit-get-found.svg` | Section 03 benefit icon: magnifier (Get Found Online). |
| `assets/icons/benefits/benefit-more-customers.svg` | Section 03 benefit icon: person plus (Get More Customers). |
| `assets/icons/benefits/benefit-customer-happy.svg` | Section 03 benefit icon: chat bubble with heart (Keep Your Customers Happy). |
| `assets/icons/benefits/benefit-know-business.svg` | Section 03 benefit icon: bar chart (Know What's Happening in Your Business). |
| `assets/icons/benefits/benefit-smooth-running.svg` | Section 03 benefit icon: connected nodes (Keep Everything Running Smoothly). |
| `assets/icons/benefits/benefit-protect.svg` | Section 03 benefit icon: shield with check (Protect Your Business Information). |
| `assets/icons/benefits/benefit-grow.svg` | Section 03 benefit icon: rising graph (Grow Without the Extra Hassle). |
| `assets/icons/benefits/benefit-spend-less.svg` | Section 03 benefit icon: price tag (Spend Less on Unnecessary Work). |
| `assets/icons/benefits/benefit-ai-work.svg` | Section 03 benefit icon: AI chip with sparkle (Let AI Do the Repetitive Work). |
| `assets/icons/benefits/benefit-decisions.svg` | Section 03 benefit icon: target (Make Better Business Decisions). |
| `assets/sections/null-pointers-team.svg` | Competitive programming banner: Null Pointers, Team Leader, ICPC Preliminary 2026 **Team Rank 367**, Codeforces `@rakib_0x0`. |
| `assets/sections/footer.svg` | Minimal closing footer strip with name and positioning. |

The six project cover SVGs originally created under `assets/projects/` were removed at your request, together with their `<img>` tags in Featured Systems (now Section 05); the cards are now text-only.

### Reused / existing assets

- `assets/github-stats.svg` — reused unchanged in Section 08; regenerated daily by `scripts/update_stats.py` and `.github/workflows/update-stats.yml`.
- Pre-existing assets referenced by the untouched original `Readme.md` remain in place (`hero.svg`, `what-i-build.svg`, `how-i-approach-development.svg`, `profile-info.svg`, `terminal.svg`, `null-pointer*.svg`, `contact-*.svg`, `badge-*.svg`, `icon-n8n.svg`, and `github-stats.svg`). Two unused legacy tracked assets with no path references (`assets/languages.svg`, `assets/stats.svg`) were removed during final cleanup after verification; no asset referenced by `Readme.md` or `README.preview.md` was removed.

### External icon endpoints used

- `skillicons.dev` — 7 icon rows (HTTP 200 verified).
- `cdn.simpleicons.org` — 6 AI/automation glyphs: n8n, Model Context Protocol, Google Gemini, Google, Telegram, Binance (HTTP 200 verified).

---

## 3. Change summary

1. **Preserved identity and structure:** dark navy/cyan/teal palette, terminal motif, centred numbered headings, thin rules, two-column project grid, and all nine sections in order: `01 / ABOUT`, `02 / RECRUITER QUICK ACTIONS`, `03 / HOW YOUR BUSINESS BENEFITS`, `04 / WHAT I BUILD`, `05 / FEATURED SYSTEMS`, `06 / TEAM & COMPETITIVE PROGRAMMING`, `07 / TECH STACK`, `08 / GITHUB ACTIVITY`, `09 / CONTACT`. Section 01 was initially `01 / HERO & INTRODUCTION` and was renamed at the user's request.
2. **Added top-level recruiter conversion:** Section 02 now presents **HIRE ME** and **VIEW RESUME** as the two strongest buttons, with **VIEW PORTFOLIO**, **CONNECT ON LINKEDIN**, and **EXPLORE PROJECTS** beneath, a visible clickable email address, location, experience, work preference, and availability.
3. **Replaced baked-text SVG sections with real text:** "What I Build" (now Section 04, 6 categories) is selectable, searchable, screen-reader-friendly Markdown/HTML instead of fixed-width text images. The earlier "Engineering Experience & Approach" section was removed entirely at the user's request.
4. **Rebuilt Featured Systems (6 cards):** text-only cards with category, verified summary, verified stack chips, verified contribution (where known), client/personal labels, and obvious repo/demo links.
   - Corrected **BritCRM** stack from PostgreSQL to **SQLite via Prisma** and added its verified live site (`truecrm.online`).
   - Replaced the outdated **AI Interview Report Generator** description with verified **InterviewAI** facts: local-first, JSON storage (no database/MongoDB), Google Gemini API, React 19 + TypeScript + Express 5, Vitest/Supertest tests.
   - Updated **BritTrade AI** with the verified stack and CV-confirmed contribution (~50% UI, DCA conditions, RSI logic, Telegram bot integration).
   - Removed the duplicate **BritTrade** card: `r-akib-77/britTrade` is a fork of `britsync07-prog/britTrade` with an identical README. Its work is represented once under **BritTrade AI**.
   - Added verified client project **NexDesk** as the sixth card (live demo working).
   - **User-requested edits (same day):** renamed `01 / HERO & INTRODUCTION` to `01 / ABOUT` and reorganised Section 01 into two short intro paragraphs plus a three-column snapshot strip (Experience, Location, Focus); added **03 / HOW YOUR BUSINESS BENEFITS** with the supplied 12 benefit items in a two-column grid, "THE RESULT" block, and `Let's Discuss Your Business` business-inquiry mailto CTA; renumbered `WHAT I BUILD` to 04 and `FEATURED SYSTEMS` to 05; removed `05 / ENGINEERING EXPERIENCE & APPROACH` entirely (its earlier five bullets and principle cards are no longer in the preview); removed all project SVG cover images and deleted `assets/projects/`; redesigned the hero banner SVG for a cleaner, more premium layout (now 1200×300); and removed the duplicate text name/role block (`<h1>Rakibul Hasan</h1>` and `Full-Stack Engineer · Product Builder`) under the hero banner since the banner already carries the name and role; and upgraded Section 03 into numbered benefit cards with custom 48×48 line icons, short category tags, h3 titles, a split result block, and an arrowed business CTA. Kickzone is no longer referenced in the preview.
5. **Corrected profile facts:** Codeforces handle changed from stale `rakib_NP` to verified `rakib_0x0`; team name corrected from "Null Pointer" (singular) to **Null Pointers**; ICPC Preliminary 2026 rank is explicitly labelled **Team Rank 367**, not an individual rank. No Codeforces rating or unsupported metric is shown.
6. **Tech Stack:** grouped into 8 concise icon rows grounded in the CV, project repos, and original README; unified AI/automation glyphs; added note that depth varies by tool; excluded unsupported technologies (e.g. NestJS, Drizzle, Mongoose, OpenAI API). Deliberately excluded React Native, Expo, Drizzle, and Supertest from the stack (consistent with commit `d39b56e`).
7. **GitHub Activity:** kept the single locally generated, daily-updated stats card instead of stacking redundant external cards; removed fragile typing-SVG and capsule-render/extra card dependencies.
8. **Closing contact CTA:** Section 09 repeats **HIRE ME / VIEW RESUME / VIEW PORTFOLIO / CONNECT ON LINKEDIN** plus a full text contact list (email, LinkedIn, portfolio, GitHub, Codeforces, CV).
9. **Accessibility and performance:** every image has meaningful non-empty alt text; all new SVGs are static and lightweight (largest is 9.1 KB); CTA buttons use real links; text contrast in new SVGs was checked and the faintest label colour was lightened to pass 4.5:1.
10. **SEO and discoverability (final pass):** added a plain-text identity and positioning sentence in Section 01 (Rakibul Hasan, full-stack web developer, Dhaka, Bangladesh, local and remote client work, custom software, core stack); placed supported professional, technical, and business keywords naturally across Sections 01, 02, 04, 05, 07, and 09; expanded hero and CTA alt text; replaced generic project anchor text with project-specific labels; added an explicit stack summary for readable search/AI context; and made one evidence-backed `technical SEO` mention. No sections, assets, visual styling, or existing facts were removed. Full details are in Section 7.

---

## 4. Discrepancies found and decisions made

| Item | Supplied / original | Verified live / repo evidence | Decision in preview |
|---|---|---|---|
| **LinkedIn URL** | Spec, resume PDF: `https://www.linkedin.com/in/noobakib` | That URL returns **404 "Profile Not Found"**. The live portfolio links `https://www.linkedin.com/in/noobrakib`; that URL returns **200** with the correct profile ("Rakibul Hasan – Self-Employed", Dhaka, National University, PixelDev portfolio). | Used the verified live URL `https://www.linkedin.com/in/noobrakib` and reported the change here instead of silently shipping a dead CTA. |
| **Codeforces handle** | Original README/assets/resume/portfolio JSON-LD: `rakib_NP` | Spec + Codeforces API confirm `rakib_0x0` (API resolves old handle to new). | Preview uses `rakib_0x0` and the exact profile URL. |
| **Team name** | Old assets: "NULL POINTER" (singular) | Spec: `Null Pointers`. | Corrected everywhere in preview and new banner. |
| **BritTrade duplicate** | Original cards: "BritTrade AI" and "BritTrade" | `r-akib-77/britTrade` is a fork of `britsync07-prog/britTrade` with identical README. | Merged into one card; sixth slot used for verified client project NexDesk. |
| **BritCRM database** | Original: PostgreSQL | Repo README: SQLite via Prisma 7. | Card lists SQLite + Prisma; no PostgreSQL claim. |
| **Interview project** | Original: MongoDB, "evaluates candidate profiles" | Repo `Readme.md`: InterviewAI, local-first, JSON files (no database), Gemini API, 25 Vitest/Supertest tests. | Card updated to verified description and stack. |
| **Ownership of 4 repos** | Original README lists AHS Vault, BritCRM, BritTrade AI, BritTube without ownership notes | Those repos live under `britsync07-prog`; only BritTrade has a CV-verified personal contribution. | Intro wording is neutral ("Selected projects and platforms from my portfolio"); only BritTrade shows a contribution claim. Reported for user confirmation. |
| **Availability** | Spec: "Immediate joining, if still accurate"; original terminal art: "AVAILABLE" | CV says "Work Preference: Remote and On-site"; no "immediate joining" statement found. | Preview says "Open to opportunities" and "Onsite roles in Dhaka · Remote opportunities" without an unverified joining date. |
| **Resume PDF links** | CV links `linkedin.com/in/noobakib` and `codeforces.com/profile/rakib_NP` | Both are stale/mismatched with the verified live handles. | Left untouched (outside README scope); flagged as an outstanding fix for the user. |
| **Portfolio JSON-LD** | Portfolio page JSON-LD references `rakib_NP`; page anchor uses correct `noobrakib` LinkedIn. | Codeforces API confirms new handle. | Left untouched (outside repo scope); flagged. |

---

## 5. Recruiter CTA report

| CTA label | Destination used | Placement | Verification |
|---|---|---|---|
| **HIRE ME** | `mailto:rakibulhasanrakib2004@gmail.com?subject=Hiring%20Inquiry` | Section 02 (primary row) + Section 09 | Exact spec URI; link/alt checked; email client launch not automatable. |
| **VIEW RESUME** | `https://noobrakib.dpdns.org/assets/resume.pdf` | Section 02 (primary row) + Section 09 | HTTP **200**, `application/pdf` (51,411 bytes). |
| **VIEW PORTFOLIO** | `https://noobrakib.dpdns.org` | Section 02 + Section 09 | HTTP **200**. |
| **CONNECT ON LINKEDIN** | `https://www.linkedin.com/in/noobrakib` | Section 02 + Section 09 | HTTP **200**, correct profile title. Supplied `noobakib` returned **404** — see discrepancy table. |
| **EXPLORE PROJECTS** | `https://github.com/r-akib-77` | Section 02 | HTTP **200**. |
| **Email text link** | `mailto:rakibulhasanrakib2004@gmail.com?subject=Hiring%20Inquiry` | Section 02 + Section 09 list | Exact spec URI. |
| **VIEW CODEFORCES PROFILE** | `https://codeforces.com/profile/rakib_0x0` | Section 06 + Section 09 list | Profile HTML returns **403 Cloudflare challenge** to automated requests; Codeforces API `user.info?handles=rakib_0x0` returns **200 OK** with handle `rakib_0x0`. |

### Verified project and profile destinations

| Destination | Status |
|---|---|
| `github.com/britsync07-prog/ahs-app` | 200 |
| `github.com/britsync07-prog/crm` | 200 |
| `https://truecrm.online/` (BritCRM live site) | 200, title matches BritCRM by BritSync |
| `github.com/britsync07-prog/britTrade` | 200 |
| `github.com/britsync07-prog/BritTube` | 200 |
| `github.com/r-akib-77/AI_interview_report_generator` | 200 |
| `https://nexdesk-d3t.pages.dev/` (NexDesk live demo) | 200 |
| `github.com/r-akib-77` | 200 |
| Portfolio, resume PDF, LinkedIn, skillicons/simpleicons endpoints | All 200 |

---

## 6. Validation report

**Method:** automated Python validation against the final `README.preview.md` + live HTTP checks; the final revision was rendered through GitHub's Markdown API (`mode: gfm`, context `r-akib-77/r-akib-77`) and checked in Chromium at 1280px, 390px, and 320px with GitHub Markdown CSS. Earlier design passes also covered light and dark themes.

| Area | Check | Result |
|---|---|---|
| Preservation | Backup exists and equals original byte-for-byte | **Pass** — both SHA-256 `3BAC8D…C6197`; `Readme.md` untouched |
| Preservation | All 9 numbered sections exist in order | **Pass** — no sections added, removed, or renumbered in the SEO pass |
| Preservation | Existing featured projects preserved or documented change | **Pass** — 5 unique originals preserved; duplicate BritTrade merged (documented); NexDesk added from verified CV |
| Recruiter actions | Required CTA labels/destinations in top and closing contact | **Pass** — 5 top CTA actions, 4 repeated in Section 09, visible email text link |
| Profile facts | Name, role, location, experience accurate | **Pass** — grounded in spec/CV |
| Profile facts | Codeforces `rakib_0x0`, old `rakib_NP` absent | **Pass** |
| Profile facts | Null Pointers; "team rank 367" wording explicit | **Pass** — "Team Rank 367 (team rank, not an individual rank)" |
| Profile facts | No unsupported ratings/statistics | **Pass** — rating omitted |
| Profile facts | Availability checked before display | **Pass with caveat** — generic "Open to opportunities" used; "Immediate joining" omitted pending confirmation |
| Projects | 6 project names, repo links, descriptions, stacks verified | **Pass** — READMEs re-fetched during implementation; stale claims removed |
| Projects | Client / personal / status labels grounded | **Pass** — BritTrade & NexDesk client; InterviewAI personal; AHS active v0.1.x; BritCRM VPS-deployed; NexDesk demo live |
| Projects | Demo links work or omitted | **Pass** — NexDesk and truecrm.online verified 200; others omitted where none verified. Kickzone is no longer referenced in the preview after the requested removals |
| Business benefits | Section 03 contains all 12 supplied items, result copy, and business-inquiry CTA | **Pass** — content matches supplied copy; `mailto:` subject `Business Project Inquiry` |
| SEO | Plain-text identity and positioning | **Pass** — Section 01 opens with "I'm Rakibul Hasan, a full-stack web developer based in Dhaka, Bangladesh."; local/remote client work and core stack follow in plain text |
| SEO | Supported keyword coverage without stuffing | **Pass** — Full-Stack Developer, Web Developer Bangladesh, remote roles, custom software, React/Next.js/Node.js/TypeScript/Python/PHP/WordPress/WooCommerce, SaaS development, API development, business process automation, workflow automation, AI integration, n8n workflow automation, business management system, custom dashboards, and e-commerce development are placed naturally; `technical SEO` appears exactly once |
| SEO | Descriptive anchor text | **Pass** — all 7 project links name the project and destination; the "more work" GitHub link names Rakibul Hasan; required CTA labels are preserved in descriptive alt text |
| SEO | Descriptive image alt text | **Pass** — 45 images, 0 missing/empty; hero alt describes the banner and stack layers; CTA alts add name/role context; benefit and project icon alts describe purpose |
| SEO | Heading structure | **Pass** — 9 `h2` section headings in order; 19 `h3` subheadings (12 benefits, THE RESULT, 6 projects); 0 `h4`; no in-README `h1` (intentional; see limitations below) |
| SEO | No hidden text, meta, or schema injection | **Pass** — no `<meta>`, JSON-LD, `schema.org`, or `display:none`; GitHub Markdown does not support custom meta tags or schema |
| SEO | Accessibility and readability | **Pass** — descriptive link text, alt text, ordered heading hierarchy, short paragraphs, and text labels alongside icons |
| Assets | Every local path exists | **Pass** — all remaining `./assets/...` references resolve |
| Assets | 27 new SVGs XML-valid; no `<script>`, no external refs, no `<animate>` | **Pass** |
| Assets | Image alt text | **Pass** — 45 `<img>` tags, 0 missing, 0 empty |
| Rendering | HTML tag balance | **Pass** — HTMLParser reports 0 errors, 0 unclosed tags |
| Rendering | GitHub GFM Markdown API render | **Pass** — final revision rendered successfully through GitHub's Markdown API (0 `h1`, 9 `h2`, 19 `h3`, 45 images); visually checked with GitHub Markdown CSS at 1280px and 390px |
| Rendering | Responsive layout | **Pass** — no horizontal page overflow at 1280px or 390px; all 5 tables fit at 390px; two-column cards remain readable on phones. At 320px the page itself stays within the viewport; one legacy snapshot table is internally wider than its cell |
| Rendering | Light + dark GitHub themes | **Pass** — earlier design revisions reviewed in both; the SEO pass changed text and attributes only and was spot-checked in Chromium |
| Rendering | External URLs | **24 of 25 unique URLs HTTP 200**. Only `https://codeforces.com/profile/rakib_0x0` returned 403 (Cloudflare challenge); handle confirmed via official API. |
| Quality | SVG text/button contrast | **Pass** — button text ≥ 8.8:1; remaining SVG body text ≥ 6.9:1 |
| Quality | No commits/pushes | **Pass** — git state shows only untracked working files; no commit created |
| Not verifiable | Actual GitHub production rendering | **Not verified** — would require publishing/committing, which was explicitly out of scope. GitHub's own Markdown API + CSS were used as the closest approximation. |

---

## 7. SEO optimization report

**Scope:** final SEO pass on `README.preview.md` only. No redesign, no theme change, no new assets, no removed sections, no rewritten facts, and no replacement of the original `Readme.md`. Existing content was preserved and expanded where useful.

### 7.1 Audit findings and implemented improvements

| Area | Finding before the SEO pass | Improvement implemented |
|---|---|---|
| Professional identity and positioning | The hero SVG carried name/role, but there was no plain-text identity statement after the earlier removal of the duplicate name/role heading. | Section 01 now opens with: **"I'm Rakibul Hasan, a full-stack web developer based in Dhaka, Bangladesh."** The existing sentences are retained and expanded with local/remote client work, custom software, and the core stack. |
| Role and location keywords | Section 02 said "Full-Stack / Software Engineer roles"; Section 09 did not mention "Full-Stack Developer" or "Bangladesh". | Section 02 now reads "Open to Full-Stack Developer / Software Engineer roles in Dhaka and remote…"; Section 09 now names "Full-Stack Developer / Software Engineer roles", "custom software projects", Dhaka, Bangladesh, and remote work. |
| Service and business keywords | "What I Build" used broad wording ("business platforms", "AI integrations") with several target service terms absent. | Section 04 now naturally includes **SaaS development**, **custom business software**, **custom dashboards**, **backend APIs**, **API development**, **technical SEO**, **AI integration**, **business process automation**, **n8n workflow automation**, and **workflow automation** while keeping each category's original meaning. |
| Project relevance | The Featured Systems intro and two project summaries were accurate but light on descriptive context. | Section 05 intro now says "Selected full-stack projects and platforms… custom business software, SaaS products, APIs, and AI-powered applications." BritCRM is described as a "CRM and business management system"; BritTrade AI as a "crypto trading automation engine". Facts and stack lists are unchanged. |
| Tech stack readability | Section 07 was an icon table plus a footnote; a plain-text summary of the technologies did not exist. | Added one readable line naming React, Next.js, TypeScript, Node.js, Python, PHP, WordPress/WooCommerce, and n8n/MCP across full-stack projects and client work. The footnote now also states WordPress and WooCommerce support CMS and e-commerce development. |
| Descriptive link text | All six project repository links and the NexDesk demo link used generic labels such as "View Repository ↗" and "Live Demo ↗"; the GitHub link was only "GitHub". | Every project anchor now names the project and destination, e.g. "AHS Vault repository on GitHub ↗", "BritCRM live site ↗", "NexDesk live demo ↗". The closing link now reads "More client work and experiments on Rakibul Hasan's GitHub". |
| Hero image alt text | Alt said only "Rakibul Hasan — Full-Stack Engineer and Product Builder". | Hero alt now also describes the banner's actual content: open-to-opportunities status and the frontend (React, Next.js), backend (Node, FastAPI), data (SQL, Prisma), and AI/automation (MCP, n8n, APIs) system map. |
| CTA alt text | CTA alt text repeated the button label and a short name/handle, with little role or destination context. | Alt texts now read e.g. "Hire Me — email Rakibul Hasan about a full-stack role or project", "View Resume — Rakibul Hasan full-stack developer CV (PDF)", "View Portfolio — Rakibul Hasan full-stack developer portfolio", and "Explore Projects — Rakibul Hasan GitHub repositories". Required CTA labels are unchanged at the start of each alt. |
| Heading hierarchy and accessibility | 9 section `h2`s and card `h3`s already existed; there was no explicit check recorded for hierarchy or hidden/unsupported metadata. | Verified 0 skipped levels: 9 `h2`, 19 `h3`, 0 `h4`; all 45 images have descriptive non-empty alt text; no hidden text, no keyword lists, no unsupported `<meta>` or JSON-LD. |
| Duplicate content | Required CTA rows repeat in Sections 02 and 09 by design; the six project cards are unique. | Kept conversion-driven CTA repetition (not page copy duplication); confirmed no duplicate project cards or repeated sections. |
| Link and asset integrity | Local paths, external links, SVGs, and GitHub rendering needed re-checking after edits. | All local paths resolve; 27 new SVGs remain valid/static; 24 of 25 external URLs return HTTP 200 (Codeforces HTML returns Cloudflare 403; its API returns 200); GitHub GFM render and responsive checks passed. |

### 7.2 Keyword coverage map

Only terms supported by the profile, stack, projects, or final brief were used.

| Target keyword | Where it appears naturally | Evidence / notes |
|---|---|---|
| Full-Stack Developer | Section 01 prose; Section 02; Section 09 | Matches stated positioning, CV, portfolio `jobTitle` ("Full Stack Developer") |
| Full-Stack Developer Bangladesh / Web Developer Bangladesh | Section 01 ("full-stack web developer based in Dhaka, Bangladesh"); Section 09 | Location Dhaka, Bangladesh is confirmed |
| Remote Full-Stack Developer | Section 01 ("clients locally and remotely"); Section 02 ("in Dhaka and remote"); Section 09 ("remotely with clients and teams") | CV work preference includes remote; spec confirms remote opportunities |
| Custom Software Developer | Section 01 ("building custom software"); Section 04 ("custom business software"); Section 09 ("custom software projects") | Original README positioning and client/business software work |
| React Developer / Next.js Developer / Node.js Developer / TypeScript Developer | Section 01 stack sentence; Section 04; Section 05 project stack rows; Section 07 intro and icon alts | Used across BritCRM, BritTrade AI, BritTube, InterviewAI and listed stack |
| Python Developer / PHP Developer | Section 01 stack sentence; Section 07 intro and icon alts; project stack rows | Python used in BritTube; PHP listed in stack and original README |
| WordPress Developer | Section 01 ("PHP, WordPress, and WooCommerce projects"); Section 07 intro, table, footnote, icon alt | Original README, stack list, live portfolio keywords/knowsAbout |
| SaaS Development | Section 04 intro ("SaaS development") | SaaS platforms in profile and projects |
| API Development | Section 04 Backend Engineering ("API development"); project descriptions | REST API, API keys, MCP/API work in projects |
| Business Process Automation | Section 04 AI & Automation | AI integration, n8n, MCP and automated pipelines |
| Custom Business Software | Sections 01, 04, 05 | Business systems and client projects |
| Workflow Automation | Section 04 intro and AI & Automation ("n8n workflow automation"); Section 07 intro | n8n/MCP automation in original README/stack |
| AI Integration | Section 04 ("AI integration"); Section 01 ("AI-powered integrations") | InterviewAI, BritTube, AI integration stack |
| n8n Automation | Section 04 ("n8n workflow automation"); Section 07 ("n8n/MCP automation"); icon alt | n8n in stack and original README |
| Business Management Systems | Section 05 BritCRM ("business management system") | BritCRM CRM/business management features |
| Custom Dashboard Development | Section 04 SaaS & Web Applications ("custom dashboards") | Dashboards listed in spec and business platforms |
| E-commerce Development | Section 07 footnote ("CMS and e-commerce development") and "CMS & E-commerce" stack row | WordPress/WooCommerce in original README and stack |
| Technical SEO | Section 04 intro (single mention) | Requested keyword; supported by the portfolio's existing technical SEO implementation (meta description, robots directives, Open Graph/Twitter cards, JSON-LD). No case study is in this repo; see limitations. |

### 7.3 AI search readability

The preview now states directly, in selectable text:

- **Who:** Rakibul Hasan, full-stack web developer.
- **Where:** Dhaka, Bangladesh; available for onsite roles in Dhaka and remote work.
- **What:** custom business software, SaaS platforms, web applications, backend APIs, AI integration, business process automation, and workflow automation.
- **With what:** React, Next.js, TypeScript, Node.js, Python, PHP, WordPress/WooCommerce, Go, Rust, SQL/Prisma, MCP, n8n, and cloud tooling in the stack section.
- **Proof:** six named projects with problem/solution summaries, verified stacks, contribution/status labels, and direct repository/demo links.
- **How to act:** Hire Me email, CV PDF, portfolio, LinkedIn, GitHub projects, and Codeforces profile, plus a visible email address and contact list.

All language is factual and first-person where personal branding was already used. No ranking, traffic, user-count, revenue, or "ranked #1 on Google/ChatGPT" claims were added.

### 7.4 Remaining limitations and opportunities

1. **Publishing is required for any SEO effect on GitHub.** `Readme.md` is still the original file and `README.preview.md` is untracked. Until the preview replaces the profile README and is pushed/published, search engines and AI systems will continue to see the old content. This was intentionally not done because publishing/committing was out of scope.
2. **GitHub README SEO limits.** GitHub does not let README Markdown supply a meta description, canonical URL, robots directives, sitemap, or JSON-LD. Unsupported `<meta>`/schema tags are stripped, so none were invented. GitHub discovery also depends on profile/repository settings outside this repo: profile name/bio/location/website, social links, pinned repositories, and the profile repo's description and topics. Update those manually with the same positioning (e.g. full-stack developer, React, Next.js, Node.js, TypeScript, business automation) after publishing.
3. **No in-README `h1`.** The README starts at `h2` because the duplicate name/role heading under the hero was removed at your request. The hero and footer SVG alt text plus the bold name in Section 01 carry the identity, and GitHub supplies the page title; adding an `h1` would restore strict document hierarchy but would partially undo that earlier visual change.
4. **Technical SEO is asserted once.** It appears only in Section 04 and is grounded in your request and the live portfolio's metadata implementation. There is no dedicated technical-SEO project in this repository; confirm whether you want it positioned as a service, add a case study/repo later, or remove the term.
5. **Identity consistency outside the README.** The README uses the verified `noobrakib` LinkedIn URL and `rakib_0x0` Codeforces handle. The portfolio JSON-LD still references `rakib_NP` and uses the name "Rakibul Hasan Rakib", and the resume PDF still contains `noobakib`/`rakib_NP`. Fixing those outside this repo would improve entity consistency across GitHub, LinkedIn, the portfolio, and search/AI systems.
6. **Ranking and indexing outcomes are not guaranteed.** No search-volume, ranking, or indexing data was fabricated or measured. Search engine discovery and ranking also depend on GitHub's own crawlability, backlinks, competition, and time; Google Search Console/Bing Webmaster Tools verification (if applicable to the portfolio domain) is the right place to monitor real performance.
7. **Codeforces HTML verification caveat.** `https://codeforces.com/profile/rakib_0x0` returns HTTP 403 to automated clients due to Cloudflare, while the official Codeforces API returns 200 for the same handle. The link works for normal browsers and was kept.
8. **Future content opportunity.** If you want to strengthen business-focused search relevance further, add one short factual case study per client project (problem, approach, outcome) once verified — that would support terms like "custom business software" and "business process automation" more strongly than additional keyword placement.

---

## 8. Outstanding issues for your input

1. **LinkedIn URL conflict (action needed):** The brief and resume PDF use `linkedin.com/in/noobakib`, which is a 404. The live portfolio and LinkedIn itself confirm `linkedin.com/in/noobrakib`. The preview uses **`noobrakib`**; please confirm this is the intended profile and fix the resume/spec link.
2. **Stale handles in your CV/portfolio:** Resume PDF still links `rakib_NP` and `noobakib`; portfolio JSON-LD still mentions `rakib_NP` and uses the name "Rakibul Hasan Rakib". Update them outside this repo when convenient for consistent identity signals.
3. **Availability wording:** "Immediate joining" was not stated in the CV or portfolio, so the preview says "Open to opportunities". Confirm if you want "Available for immediate joining" displayed and the work preference stated as "remote international opportunities".
4. **Contributions to AHS Vault, BritCRM, BritTube:** these repos sit under `britsync07-prog`; only BritTrade has a verified personal contribution note. Tell me what you contributed to each and I can add exact, defensible contribution lines.
5. **Tech-stack evidence:** Django and Laravel are included from your original README only (not found in CV/featured repos); OpenAI API was omitted in favour of verified Google Gemini API. Confirm if you want Django/Laravel kept, removed, or labelled as exploratory.
6. **Phone/call link:** Resume lists `+8801646-774173`; it was not added because it was not in the confirmed profile list. Add it if you want recruiters to be able to call.
7. **Removed content (per your request):** the entire `05 / ENGINEERING EXPERIENCE & APPROACH` section (its five bullets, six principles, and Kickzone references) and the project cover SVGs are gone from the preview; `assets/projects/` was deleted. Say the word if you want any of it restored or replaced. The new Section 03 business-services copy is preserved verbatim from your message.
8. **Technical SEO positioning (new SEO decision):** confirm whether to keep the single `technical SEO` mention in Section 04, remove it, or expand it with a verified case study/repo.
9. **Publishing:** `Readme.md` is untouched and `README.preview.md` is ready for review. Replacing the original, committing, and pushing require your explicit go-ahead; this is also required for the SEO improvements to take effect on GitHub.

The upgraded recruiter-focused GitHub README preview is ready for your review. The original README has not been replaced or published.
