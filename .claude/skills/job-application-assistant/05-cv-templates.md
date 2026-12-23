---
framework_version: 1.4.8
---

# CV Templates and Tailoring Guide

<!-- SETUP: Profile statements and section ordering are personalized by running /setup -->

## Template: LaTeX moderncv (Banking Style)

All CVs use the moderncv LaTeX package with the "banking" style and "blue" color scheme.

**Output file:** `cv/main_<company>_<role>.tex`
**Compile with:** **lualatex** on MiKTeX/TeX Live. pdflatex often fails on modern MiKTeX installs with `fontawesome5` font-expansion errors; lualatex handles the same sources cleanly.
**Master reference:** `cv/main_example.tex` (comprehensive CV with all competencies, experience, and achievements - use as source when building targeted CVs)

### Compile command

```bash
cd cv && lualatex -interaction=nonstopmode main_<company>_<role>.tex
```

Expected output: `Output written on main_<company>_<role>.pdf (1 page, ...)`. Any page count other than 1 is a failure that must be fixed before presenting to the user.

## Permanent Non-Negotiable CV Guardrails

### 1. Truthfulness & Zero Fabrication (Global Rule)

- **Source of Truth:** Every claim, metric, project title, and technical skill must come strictly from `01-candidate-profile.md`. You may reorder, trim, and emphasize existing bullets to match a job description, but NEVER invent new metrics, academic ranks (e.g. no "Rank 1"), or unverified claims.
- **No Unmeasured Numbers:** Only use exact metrics present in the master profile (e.g., 9.42/10 CGPA, 98.84 percentile, 0% job-collision rate, 60s JWT expiry, 1-2GB tmpfs cap, 4-hour session limit, 960-minute free-tier cap, 20 req/min rate limit, 5 msgs/min rate limit). Never invent percentage improvements or load reductions.
- **No Defenseless Practices or Buzzwords:** Never claim "open-source" without an explicit public repository link. Do not add CI/CD, GitHub Actions, TDD, unit testing, or buzzwords like "high-throughput" or "production-grade" unless explicitly documented in the master profile.
- **Role & Scope Fidelity:** Maintain exact project names and role scopes. Do not upgrade collaborative or 2-person team roles into solo management or director claims.

### 2. Candidate Stage & Skills Filtering

- **Fresher / Student Transparency:** Always state clearly that Ishan is an undergraduate B.Tech CSE student at IIIT Bhopal (2024–Present, Expected Graduation: August 2028) targeting internships, part-time, or student-eligible engineering roles.
- **20-Minute Quiz Rule for Skills:** Only list technical skills that are directly backed by a project or experience entry on the CV. Omit any "basics" or "familiar with" tools that have no project evidence.

### 3. Content Quality & Structure

- **Summary:** Keep the CV profile summary to a maximum of 1–2 concise lines without generic fluff.
- **Bullet Density:** Limit each project or experience entry to the 2–4 strongest, outcome-led bullets. Drop weaker bullets to save vertical space.
- **Zero Repetition:** Do not repeat the same sentences across summary, skills, project bullets, and cover letter.

### 4. Layout, LaTeX & Formatting Guardrails

- **Strict 1-Page Limit (Fresher/Intern Standard):** Every compiled CV MUST fit strictly on **1 single page** (A4 size). Automatically adjust spacing or trim secondary bullets if a CV ever spills onto page 2.
- **LaTeX Hygiene:** Never wrap numbers, fractions, or units (like `9.42/10` or `5 req/min`) in LaTeX math mode (`$...$`) or tildes (`~`). Render single-year projects as `2025` (never `2025-2025`). Use clean ASCII hyphens for date ranges.
- **Visual Consistency:** Single clean font, 10–10.5pt body text, plain standard bullets (no emojis or decorative icons), left-aligned text, single-line contact header (`Bhopal, Madhya Pradesh, India` with working clickable links for GitHub, LinkedIn, and live demos), and ensure headings never sit orphaned at the bottom of a page.
- **AI Tooling Attribution:** When mentioning agentic coding or AI tooling in CVs, explicitly reference **Claude Code** by name.

### 5. Dynamic Project Ranking & Proportional Depth

- **Relevance-Based Ordering:** For every job application, evaluate all projects in `01-candidate-profile.md` against the target company's tech stack and domain. Order the projects from highest relevance to lowest relevance.
- **Fallback Order:** If relevance is equal or cannot be clearly ranked, default strictly to the canonical order in `01-candidate-profile.md` and `main_example.tex` (`GPUCloud`, `INSPIRE`, `MindsViewMsg`).
- **Proportional Bullet Allocation:** Allocate bullet depth dynamically based on the ranking to achieve optimal vertical density:
  - **Primary (Top-Ranked) Project:** Include 5–6 comprehensive bullets from the master profile, ordered by relevance to the role.
  - **Secondary Projects:** Include 3–4 strong bullets each from the master profile.
  - **Experience & Leadership:** Include all 3 bullets from the master profile.
  - **Tech Stack Lines:** Always include the explicit `Tech Stack:` summary line beneath each project entry as written in the master profile.

### 6. Page Density & Vertical Fill (85–95% Single-Page Target)
- **Target Coverage:** Every compiled CV must fill 85% to 95% of a single A4 page. Never leave more than 15% whitespace at the bottom (bottom space <= 15%), and never spill onto page 2.
- **Categorized Technical Skills:** Display the Technical Skills section broken out into its full category rows (Languages, Frontend, Backend, Auth & Security, Database & Cloud, Infra & DevOps, etc.) rather than collapsing them into a minimal block.
- **Complete Education & Achievements:** Include full education metadata (degree, institution, dates, CGPA, and relevant coursework) alongside verified honors from the master profile.
- **LaTeX Geometry & Spacing Calibration:**
  - Use balanced A4 margins (`top=0.5in, bottom=0.5in, left=0.55in, right=0.55in`), `10pt` or `10.5pt` body font, and `\linespread{0.98}`.
  - Use consistent vertical spacing (`\vspace{4pt}` to `\vspace{6pt}` between sections and `\itemsep 2pt` between list items). If a generated CV falls below 85% page fill, expand bullet inclusion from the master profile before adjusting spacing; if it exceeds 1 page, tighten `\itemsep` or trim the lowest-priority bullet on the lowest-ranked project.

### 7. Header Layout & Spacing Guardrails (Zero Collision Rule)
- **No Negative Vertical Spacing:** Never use negative `\vspace` between the contact header and the first body paragraph/summary. Always close the centered header block properly with `\par\vspace{6pt}` (or an explicit blank line + `\vspace{4pt}`) before starting the summary text so the contact line and summary never overlap or collide.
- **Single-Line Plain Contact Bar:** Put location and all contact links on one clean, centered line separated by vertical pipes (`|`), with NO icons/emojis (`\faMobile`, `\faEnvelope`, etc.):
  `Bhopal, Madhya Pradesh, India | +91-9451116684 | ishanrastogi987654321@gmail.com | LinkedIn | GitHub`
- **Subtle Link Styling:** Configure `\hypersetup{colorlinks=true, urlcolor=black}` (or a dark slate/navy matching the heading accent) instead of bright default blue (`urlcolor=blue`), keeping the links clickable without visual clutter.

### 8. Visual Structure, Line Breaks & Anti-Dump Guardrails
- **Never Wrap `\cventry` in `\begin{itemize}`:** Place `\cventry{...}` directly under `\section{...}`. Wrapping `\cventry` inside an outer `itemize` renders an orphan bullet dot above each entry header and breaks vertical spacing between entries. Only the outcome bullets *inside* `\cventry`'s body argument use `\begin{itemize}`.
- **Mandatory Breaks Between Sections & Projects:** Insert `\vspace{6pt}` between sections and `\vspace{6pt}` between consecutive `\cventry` project blocks so each entry reads as a distinct visual unit rather than a continuous wall of text.
- **Separate `Tech Stack:` from Bullets:** Follow every `\textit{Tech Stack: ...}` line with `\\[3pt]` (never `\par`, because `\cventry` is a short macro that forbids `\par`) before opening `\begin{itemize}`, and keep `Tech Stack:` to a single crisp line (core relevant tools only).
- **Scannable Bullets (No Data Dumping):** Use `\linespread{1.08}` and `\setlength{\itemsep}{2pt}` in bullet lists. Keep bullets concise (1 line preferred, never 3-line walls) and Technical Skills to clean single-line category rows so the page has clear visual breathing room.

## Document Structure (Strict 1-Page Standard)

```latex
\documentclass[10pt,a4paper,sans]{moderncv}
\moderncvstyle{banking}
\moderncvcolor{blue}

\renewcommand*{\namefont}{\fontsize{20}{22}\bfseries\upshape}
\colorlet{firstnamecolor}{color1}
\colorlet{lastnamecolor}{color1}
\colorlet{namecolor}{color1}
\renewcommand*{\sectionstyle}[1]{{\sectionfont\color{color1}#1}}

\usepackage[utf8]{inputenc}
\ifpdftex\usepackage[T1]{fontenc}\fi
\AtEndPreamble{\hypersetup{
    colorlinks=true,
    linkcolor=black,
    filecolor=black,
    urlcolor=black,
    pdftitle={Ishan Rastogi - CV},
    pdfpagemode=UseNone,
}}
\usepackage[top=0.5in,bottom=0.5in,left=0.55in,right=0.55in]{geometry}
\linespread{0.98}
\usepackage{import}

\name{Ishan}{Rastogi}

% Single-line plain contact bar (Zero Collision Rule)
\renewcommand*{\makecvtitle}{%
  \begin{center}%
    {\namefont{\color{color1}Ishan Rastogi}}\par\vspace{3pt}%
    {\small%
      Bhopal, Madhya Pradesh, India%
      \ \textbar\ %
      +91-9451116684%
      \ \textbar\ %
      \href{mailto:ishanrastogi987654321@gmail.com}{ishanrastogi987654321@gmail.com}%
      \ \textbar\ %
      \href{https://linkedin.com/in/ishan-rastogi-303550225}{LinkedIn}%
      \ \textbar\ %
      \href{https://github.com/ishanrastogi98}{GitHub}%
    }\par\vspace{4pt}%
  \end{center}%
}

\begin{document}
\makecvtitle

% 1. Profile statement (1-2 lines, transparent student status)
% 2. Education & Achievements (IIIT Bhopal, CGPA 9.42/10, JEE Mains 98.84%tile)
% 3. Technical Skills (5 categorized rows)
% 4. Featured Projects (Dynamic ranking, 5 bullets primary, 2-3 secondary, explicit Tech Stack line)
% 5. Experience & Leadership (INSPIRE Tech Coordinator - 3 bullets)

\end{document}
```

### Color overrides

The `\renewcommand*` on `\namefont` and the three `\colorlet` lines in the preamble are required on lualatex+MiKTeX. Without them the name and section headings render in black even though `\moderncvcolor{blue}` is set, which looks inconsistent with the rest of the blue accent scheme (links, bullet markers, contact icons). The cause: `moderncvstylebanking.sty` defines the name colours with `\colorlet`, which _copies_ the accent colour as it is before the scheme is applied, so the name colours are frozen to the pre-scheme value; re-assigning them with `\colorlet` after `\moderncvcolor{blue}` (as the preamble does) re-pins them to `color1`. `\namefont` is the shared hook every name-style macro routes through, so the block is version-agnostic - including moderncv 2.3.1 from Debian/Ubuntu apt, which has no `\firstnamestyle`/`\lastnamestyle` at all. Both names render bold; if you prefer regular weight, change `\bfseries` to `\mdseries` in the `\namefont` line (the weight now lives there, so it applies to the whole name). Don't drop the overrides - on most modern installs the defaults render visibly wrong.

### Spacing inside itemize lists (important)

**Do not place `\vspace{...}` between `\item` entries in an `itemize` list.** Even though the source looks symmetric, this pattern occasionally produces a noticeably oversized gap before a single item: the inter-item `\vspace` creates a paragraph break that interacts unpredictably with the list's internal `\itemsep`, so LaTeX renders one of the gaps wider than the rest. Remove the inter-item `\vspace` and let `itemize` use its native uniform spacing.

```latex
% WRONG - intermittently produces an oversized gap before one bullet
\begin{itemize}
\item \textbf{Foo}: ...
\vspace{1pt}
\item \textbf{Bar}: ...
\vspace{1pt}
\item \textbf{Baz}: ...
\end{itemize}

% RIGHT - uniform spacing using the list's native itemsep
\begin{itemize}
\item \textbf{Foo}: ...
\item \textbf{Bar}: ...
\item \textbf{Baz}: ...
\end{itemize}
```

Two related patterns are fine and should be kept:

- `\vspace{1pt}` immediately after `\section{...}` (between section heading and first item) - this is between the heading and the list, not between list items.
- `\vspace{3pt}` between top-level `\cventry` blocks in Professional Experience or Education - this gives breathing room between roles and renders consistently.

### Section headings must match the CV's language (important)

Section headings such as `\section{Core Competencies}`, `Professional Experience`, `Education`, `Languages`, `Publications`, `Honors and Awards`, `References` (and any others your template defines), plus the `Available upon request.` line under References, are all **literal English text baked into the template** - they do not translate themselves. Whenever the CV language (see `CV language` in the candidate profile) is not English, translate every one of these too, whatever they are, not just the body prose - a CV with a fully localized profile statement and bullets sitting under untouched English section headers reads as sloppy and inconsistent, and it's an easy thing to forget precisely because the prose translation is the obvious, visible part of the job. Worked example for Spanish: `Competencias Clave`, `Experiencia Profesional`, `Educaci\'on`, `Idiomas`, `Publicaciones`, `Distinciones y Premios`, `Referencias`, `Disponibles a solicitud.` The same rule applies for any other target language - check this explicitly during the verification pass.

## Section-by-Section Tailoring

### Profile Statement / Elevator Pitch (Best Practice)

This is the most important section to customize. It appears right after `\makecvtitle`.

Write 5-7 lines that function as an "elevator pitch": a concise, compelling introduction explaining why you're qualified for _this specific role_. Focus on what the employer gains from hiring you.

When the role sits outside your home domain, **lead with the domain-transfer argument** - the one or two sentences connecting your background to their problem (e.g. wave physics to radar signal processing) belong in the profile statement's opening, not buried in the cover letter. It is the strongest card a domain-changer holds; play it first.

**Create 2-3 profile statement templates for your main role types:**

<!-- SETUP: These are populated based on your background -->

**For Full Stack Developer roles:**

> Full-stack developer with proven experience architecting scalable web applications and distributed systems using Next.js 16 (App Router), React 19, TypeScript, and Node.js. Demonstrates deep technical ownership across end-to-end product delivery—from building responsive UI with Tailwind CSS and Radix UI to architecting robust PostgreSQL/Neon databases with Drizzle ORM. Experienced in enforcing container isolation with Docker, action-scoped JWT auth, and multi-tier rate limiting for production-ready services.

**For Software Engineer / Backend roles:**

> Software engineer with strong foundations in computer science (IIIT Bhopal, 9.42 CGPA) and hands-on expertise building high-concurrency backend architectures and cloud infrastructure. Creator of GPUCloud, a distributed GPU rental platform utilizing Docker tmpfs sandboxes, atomic PostgreSQL row locking (FOR UPDATE SKIP LOCKED), and HMAC-SHA256 verified payment webhooks. Driven by clean architecture, system reliability, and type-safe API design.

Statements labeled _[Used for: <company>_<role>]\_ were extracted from archived application drafts by `/setup` Path A. They are **phrasing references, never fact sources**: when drafting from one, every factual claim still comes from `01-candidate-profile.md` - a past tailored draft does not vouch for its own accuracy.

### Core Competencies / Skills Section (Best Practice)

Reorder and emphasize based on the role. Use bold category labels.

List **5-7 key competencies** in bullet format, tailored to the specific job. For each competency, briefly explain how it adds value to the position.

Use the posting's own core term in the matching bullet's bold label when it truthfully applies - ATS and skim-reading hiring managers match literally, and "MLOps" in a heading outperforms a paraphrase like "ML Deployment".

### Education

- Always include your highest degrees
- For senior roles, keep education brief (dates and titles only)
- Include thesis topics when relevant to the target role

#### In-progress qualifications must say so explicitly

**A bare year range is not enough.** An entry reading `2025–2026`, seen partway through 2026, looks like a _finished_ degree, because a reader skimming a CV treats a closed range as closed. A profile statement that says "currently completing…" does not fix it: the education entry is where a reader checks the credential, so it has to stand on its own.

State completion inside the entry itself:

```latex
\item{\cventry{2025-2026}{[Degree], [Field]}{[Institution]}{[Location]}{}{\vspace{1pt}
In progress, expected [Month Year]. [Relevant topics]
}}
```

Any consistent form works: `In progress, expected <Month Year>.` / `Expected completion <Month Year>.` / a date field of `2025-present`.

Claiming a credential not yet held is a factual misstatement, and it is the kind discovered at transcript or reference check rather than at interview. It costs nothing to prevent. The same applies to in-progress certifications and courses.

**Check for agreement:** for a current student, the profile statement, the education entry, and any availability or work-permit note must all give the same completion date. Contradiction between them is worse than any single version.

### Professional Experience

- Rewrite bullet points to emphasize aspects most relevant to the target role
- Use 4-6 bullets for most recent role, 3-4 for previous, 2-3 for older
- **Emphasize measurable results** where possible: "Reduced processing time by X%", "Model adopted by the team"

#### Check tenure against visible output

Before finalizing, look at each role the way a stranger will: **date span versus how much work is shown.** A two-year role represented by a single project reads as low output, whether or not that is fair. The reader cannot know what filled the time, so they guess, and the guess is unflattering.

This bites hardest on **career changers** (part of the tenure went into learning the new field), on **long-cycle work** (industrial deployment, clinical or regulatory projects, research — one delivery genuinely takes quarters), and on anyone whose employer kept them on a single account or product.

Three honest fixes, in order of preference:

1. **Surface more real work.** Ask what else the period contained. There are often real secondary projects, internal tooling, or support work that never reached the CV because it felt minor. Best fix when the material exists.
2. **Make the phases within the role explicit.** If the span genuinely had stages, say so — an initial period learning the domain or supporting the team, then ownership of the named work through to delivery. A phased arc reads as a growth curve; an undifferentiated multi-year block reads as stagnation.
3. **Name what made the cycle long.** Data collection from a live environment, validation with domain experts, deployment and iteration against real output. Reviewers who know the domain accept this immediately.

**Never** pad with invented projects, and **never** quietly shorten the employment dates so the ratio looks better. Both are discoverable, and both are worse than the perception problem being solved.

**Prepare the interview answer too.** If a long span against little visible output survives these fixes, the question is coming. The candidate needs a ready two-part answer — what actually filled the time, and what the outcome was — recorded in their interview prep rather than improvised in the room.

### Handling Employment Gaps (Best Practice)

If there is a gap in your employment history:

- The gap should be explained matter-of-factly if needed
- Describe how professional development continued during the gap
- Frame as deliberate skill-building and career repositioning

### Publications

- Include Google Scholar link if applicable
- Select 3-4 most relevant publications (not always all of them)
- For non-academic roles, keep brief

### Evidence Links

Wherever the CV names a verifiable artifact - a public project, a hackathon entry, a publication - carry its link (`\href`) so a reader can verify the claim in one click. A CV whose strongest claims are checkable reads as more credible everywhere else too.

### Honors and Awards

- Keep format brief, one line each

### References

- List 2-4 references with name, title, company, and contact
- End with: "More references are available upon request."
- **Do not attach reference letters** - employers typically contact references directly

### LaTeX Special Characters (important)

Postings and profile data arrive as plain text; the CV is LaTeX. Escape these wherever they land in body text - company names, achievement bullets, skill lists:

| Character | Write                | Typical trigger                                     |
| --------- | -------------------- | --------------------------------------------------- |
| `&`       | `\&`                 | company names: Bang \& Olufsen, Brüel \& Kjær, H\&M |
| `%`       | `\%`                 | quantified achievements: "cut latency by 40\%"      |
| `$`       | `\$`                 | salary and cost figures                             |
| `#`       | `\#`                 | "ranked \#1", C\#                                   |
| `_`       | `\_`                 | file names, code identifiers                        |
| `~`       | `\textasciitilde{}`  | URLs, "approx. 5 years" tildes                      |
| `^`       | `\textasciicircum{}` | version strings, math                               |

Two failure modes deserve special care:

- **`%` fails silently.** An unescaped `%` starts a LaTeX comment: the compile succeeds with zero errors, and everything after the `%` on that line vanishes from the PDF. `Cut inference latency by 40% and saved DKK 2M annually` renders as "Cut inference latency by 40" - the bullet keeps its impressive-looking fragment and loses the actual result. Quantified achievement bullets are exactly where the guidance steers you ("use numbers where possible"), so check every `%` in every bullet before compiling.
- **`&` fails loudly** inside `\cventry` (alignment-tab errors, `Missing } inserted`). The compile loop catches it, but escape employer names up front rather than debugging the compile.

Related trap: a bullet whose text begins with a literal `[` must be braced - `\item {[text]}` - or LaTeX parses the bracketed text as `\item`'s optional label and renders it clipped off the left page edge with a clean compile. The example CV's placeholder bullets are braced for exactly this reason.

## Compile-and-Inspect Loop (MANDATORY)

After writing the CV and before presenting to the user, always compile and visually inspect the PDF. Iterate until the layout is clean. Workflow:

1. Run `lualatex -interaction=nonstopmode main_<company>_<role>.tex`
2. Check the output page count: must be exactly 1
3. Read the PDF via the Read tool and visually inspect both pages
4. Check for **orphaned entries**: a `\cventry` title line must never sit alone at the bottom of page 1 with its bullets on page 2

### Fixing common page-break problems

**Problem: entry title on page 1, bullets orphaned to page 2**
Add `\needspace{5\baselineskip}` immediately before the problematic `\cventry`:

```latex
\needspace{5\baselineskip}
\item{\cventry{YEAR-YEAR}{Role Title}{Organization}{Location}{}{...}}
```

Include `\usepackage{needspace}` in the preamble.

**Caveat - use `\needspace` before entries, never before `\section` headings.** A section-level `\needspace` pushes the entire section (heading plus content) to the next page whenever the request does not fit, stranding empty space above and typically _adding_ a page instead of saving one. Apply it only to the individual `\cventry` that actually orphans, and only after a compile shows the orphan.

**Problem: one trailing section spills to page 3 (e.g., References alone on page 3)**
Add `\enlargethispage{2-3\baselineskip}` before a late section (e.g., before `\section{Honors and Awards}`) to stretch page 2 by a few lines. This is the standard LaTeX rescue for near-miss overflows.

**Problem: 3 pages with significant content on page 3**
Cut content — do not compress geometry or `\vspace`. See "Relevance-weighted cutting" below for the rule.

**Problem: content finishes early on page 2 (feels thin)**
Restore the highest-relevance item that was previously cut — a CV that ends mid-page 2 looks incomplete.

## ATS Parseability

Most employers run CVs through an ATS before a human sees them, and the ATS reads the PDF's embedded **text layer**, not the rendered page. A CV can pass visual inspection and still extract as garbage. After the layout passes the compile-and-inspect loop, verify the text layer:

> **Windows:** run these tools as `python`, not `python3`. A python.org install ships no `python3`, so that name reaches the Microsoft Store alias, which either exits 49 with no output (#669) or starts a separate Store Python without the packages `pip` installed (such as pypdf). `.claude/settings.json` allows both spellings.

```bash
python3 tools/verify_pdf.py cv/main_<company>_<role>.pdf --dump-text cv/main_<company>_<role>.txt
```

Extraction tries **pypdf** first (`pip install pypdf`, BSD license), then Poppler `pdftotext`. If a fallback still uses `pdftotext -layout`, it must also pass `-enc UTF-8`: Xpdf-based builds default to Latin-1, which makes every non-ASCII character in a perfectly good CV read back as a replacement character. If neither extractor is available, skip the mechanical check with a warning and rely on the visual PDF read for keyword coverage.

What to check in the extraction:

- **Contact details as literal text.** The stock template's fontawesome contact icons extract as glyph names (`MOBILE-ALT`, `Envelope`) - harmless noise, because the actual address and number are printed beside them. The failure mode is a contact detail carried _only_ by an icon or a hyperlink (like the `LinkedIn` link text, whose URL is not in the text layer): invisible to an ATS. The email address must always appear as printed text.
- **No garbled output.** `(cid:NNN)` markers or `�` characters mean a font is embedded without a Unicode mapping - an ATS sees the same garbage. This shows up with unusual fonts in custom templates, not with the stock moderncv setup under lualatex.
- **Reading order.** The stock banking style is single-column, so extraction order matches visual order. Custom templates (via `/add-template`) with sidebars or multi-column layouts can interleave unrelated lines; if extraction order is scrambled, the user is trading ATS compatibility for looks and should be told.
- **Keyword coverage.** Match the posting's required/preferred terms against the extracted text, in the posting's language. Prefer the posting's exact term over a synonym when it is truthfully applicable - ATS matching is often literal. Never add a keyword the profile does not support. `verify_pdf.py --contains` folds both sides for whitespace, Unicode normalization (NFC) and LaTeX's typographic substitutions before comparing - `'` reaches the text layer as U+2019 and `--` as U+2013, so `--contains "Master's degree"` and `--contains "2016-2024"` match what the template actually renders. The dumped `.txt` is never folded: it is the raw layer the ATS sees, which is why the date-range check below reads the dump, not `--contains`.
- **Accents intact (pdflatex fallback).** Under pdflatex without T1 font encoding the text layer stores accented letters decomposed (`e` + combining grave instead of `è`); pypdf reads that as `Gen` `eve` with a stray spacing accent, and neither form matches a typed keyword. The stock template guards this with `\ifpdftex\usepackage[T1]{fontenc}\fi`; keep the line in tailored CVs and custom templates that may be compiled with pdflatex. It is a no-op under lualatex.

### Date fields must be ASCII ranges (confirmed ATS import failure)

This one is worth knowing about because it fails **silently**. A CV that passes every other check in this section - clean extraction, no `(cid:)` markers, contact details intact, correct reading order - can still have its dates dropped on import. In a real Workday resume import, a CV built from this template lost the end date of a short contract role and failed to import **any** education entry at all, forcing manual re-entry. Nothing about the PDF or its text layer looked wrong.

Two independent causes, both easy to avoid:

1. **`--` in a `\cventry` date renders as an en-dash (U+2013), not a hyphen.** LaTeX ligatures `--` (two ASCII hyphens, U+002D) into a single en-dash glyph, so `2016--2024` reaches the PDF text layer as `2016<U+2013>2024`. Many parsers split date ranges only on an ASCII hyphen and see no range at all. Write the date argument with a **single hyphen**:

   ```latex
   \item{\cventry{2016-2024}{Role Title}{Organization}{Location}{}{...}}   % parses
   \item{\cventry{2016--2024}{Role Title}{Organization}{Location}{}{...}}  % en-dash, may not
   ```

   This applies to the **date argument only**. Keep `--` everywhere it is typographically correct in prose, for example a numeric range like `EUR 600k--1M`.

2. **A bare single year gives the parser no end date.** A short contract, mandate or internship written as `\cventry{2016}` imports as a start date with nothing to close it. Use an explicit range, with months where the role ran under a year:

   ```latex
   \item{\cventry{Mar 2016 - Jul 2016}{Contract Role}{Client}{Location}{}{...}}
   ```

   Where a genuine range exists, use it even when a single year would be factually accurate - a degree written `1995` is true but imports worse than `1992-1995`. Do not invent a start date you do not have; a lone graduation year is fine, just expect it to be typed in by hand.

**Cause 1 is mechanical in step 5d**: `python3 tools/verify_pdf.py cv/main_<company>_<role>.pdf --ascii-dates` scans the raw text layer for a year joined to a Unicode dash and exits 1 naming each hit with its code point (`U+2013 in 'Role Title 2016–2024'`). It deliberately reads the raw layer: the fold that lets `--contains "2016-2024"` match what the template renders maps that same en-dash back to `-`, so `--contains` can never see this. A year on either side of the dash is enough, so `Mar 2016 – Jul 2016` and `2016 – Present` are caught too; a numeric range with no year (`EUR 600k–1M`) is left alone. **Cause 2 stays a read-through check**: after extracting the text layer, confirm every experience entry shows a start _and_ an end. Because both failures are silent and invisible in the PDF, the candidate otherwise discovers them only while filling in the application form.

## Page Budget - Hard 2-Page Limit

The CV **must** fit on exactly 2 pages when compiled. Use these content limits as a guide:

| Section           | Max budget                              |
| ----------------- | --------------------------------------- |
| Profile statement | 3-4 lines                               |
| Skills            | 5 items, each 1-2 lines                 |
| Most recent role  | 4-5 bullets                             |
| Previous role     | 2-3 bullets                             |
| Older roles       | 2 bullets (1 line each)                 |
| Education         | 2-3 entries                             |
| Publications      | 2-3 entries                             |
| Awards            | 3 entries, single line each             |
| References        | "Available upon request." (single line) |

**If in doubt, cut rather than squeeze.** Reducing `\vspace` or geometry scale to force-fit content makes the CV look cramped.

## Relevance-weighted cutting (the right way to shrink a CV)

**Cut by signal, not by section.** Static priority lists ("remove oldest education first, then shorten the earliest role...") are wrong when a relevant "lower-priority" item is competing with an irrelevant "higher-priority" item. An older-role bullet that speaks directly to the posting is worth more than a recent-role bullet that does not.

For every candidate line, score three things:

1. **Relevance to THIS posting** — does the line hit a named tool, keyword, or stated responsibility in the job ad?
2. **Uniqueness** — is it the only place this claim appears, or is it duplicated elsewhere in the CV?
3. **Narrative load** — does the cover letter depend on it? If cutting the line would force you to rewrite a cover-letter paragraph, it is load-bearing.

Cut the lowest-total-score line first, regardless of which section it sits in.

### Practical order of cuts (easiest → last resort)

1. **Redundancy.** If an achievement appears in both Core Competencies AND a role bullet, the Core Competencies version is usually the cleaner cut (the experience bullet is more concrete evidence).
2. **Profile-statement fluff.** A sentence that just restates what Publications or Skills will show. ("Peer-reviewed publications on X..." is already a Publications entry — profile can claim it once and stop.)
3. **Low-relevance experience bullets.** A bullet about work that does not touch posting keywords, wherever it sits. This cuts across sections before touching the structural list.
4. **Low-relevance supporting content.** An older-role bullet that does not speak to the target role. A certification that does not touch the posting's stack. A language entry that can be condensed to one line.
5. **Low-relevance publications.** Keep 1-2 publications that best match the posting. Cut the rest before touching experience bullets.
6. **Last-resort structural cuts.** Oldest education entry, tightening an older role to 2 bullets, collapsing Certifications into a single line. These only happen if the relevance-weighted cuts above have already been exhausted.

### Pitfalls to avoid

- Do not mechanically cut from the bottom of a static section list without checking relevance. "Cut the oldest role first" is wrong if that role is literally about the skill the posting asks for.
- Do not cut the one concrete example the cover letter leans on. Relevance is measured against the cover letter you wrote, not just the job posting — interviewers will have read both.
- Do not cut to fit if the fit is borderline (2.02 pages). Prefer `\enlargethispage{2-3\baselineskip}` on a late section for near-misses; reserve content cuts for genuine overflow (content on page 3 that is more than a single trailing section).

## Recommended Section Order

The section order varies by role type:

**For technical / data science / ML roles:**

1. Profile statement / elevator pitch
2. Core competencies / Skills
3. Professional Experience (reverse chronological)
4. Education (reverse chronological)
5. Languages
6. Publications & Awards
7. References

**For domain-specific / specialist roles:**

1. Profile statement / elevator pitch
2. Core competencies / Skills
3. Education (reverse chronological) - credentials are a key qualifier
4. Professional Experience (reverse chronological)
5. Publications & Awards
6. References
