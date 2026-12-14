# Review of the first draft

Claude's assessment of `resume.md` (the long first draft) from the point of view of a recruiter and a hiring manager, 2026-12-14. These are opinions, not facts from Niko. The facts needed to fix the gaps are listed in `open-questions.md`.

## Strengths

- Trajectory and tenure: five years at SoundCloud, five at Spotify, staff level at both, no short stints.
- Concrete scale: 30,000 cores, 17,000 builds a day, 2,000 repositories, 500 requests per second.
- Strategy through to delivery: wrote the strategy, ran the evaluation, built the compiler, led the migration. Shows a staff engineer who still builds.
- Skills in demand: Bazel, remote build execution and Buildkite at this scale are rare, and the agent-directed work comes with a verification story.

## What a hiring manager would flag

1. No outcomes. Almost nothing says what improved (speed, reliability, cost). The only result figure, "3 to 5 minutes for small changes", has no before.
2. Thin evidence of leading people. Only "with many engineers contributing" and the 1:1 line. Niko has since said he dislikes hand-holding, so the 1:1 line should go; the migration is the leadership evidence and needs numbers (engineers, teams).
3. Three of five headline items are unfinished: the migration is half done, the GitHub move is in progress, gravy has not shipped. Finished work (monorepo CI, RBE in production, no long-lived keys, the proxy) should be prominent.
4. "About half of 2,000 repositories" may undersell the migration. If the monorepos carry most builds, the share of builds or engineers is the better figure.
5. Narrow specialization. Eight years of CI and developer tooling is ideal for platform roles; for other roles the relevant hooks (sub-millisecond ad server, anti-abuse, C++) sit at the bottom.
6. No visible growth. Same title since 2020, and grouping by area hides how his scope grew.
7. The AI lines cut both ways. Some readers will be impressed, some sceptical, and a sharp one will probe how hands-on his coding still is. A matter for interview preparation.

## What a recruiter would miss

- A LinkedIn link. Add one once Niko has updated the profile.
- Plain-language value near the top, such as who and how many people the systems serve.
- Skimmability: three pages, several four-sentence bullets.
- Weak SoundCloud lines, for example "Coordinated technical changes across the engineering organization".
- The education line has no degree and its dates match Sykus exactly. Niko should have his answer ready.

## Resolved since the review

- "Why leave now?": he is moving to Amsterdam (see `preferences.md`).
- The proxy bullet now mentions what its request data is used for.
- Second review, 2026-12-14 (details in `spotify.md` and the other topic files). Now in the draft: why the CI migration happened, the team of six and the pull-request rollout, a before figure for remote execution (more than 20 minutes), two concrete uses of the proxy's data, about 3,000 engineers and 27,000 repositories near the top, years on the Spotify sub-sections, the LinkedIn link. Removed: the 1:1 line, "about half of 2,000 repositories", two vague SoundCloud bullets, and the claim that he created SoundCloud's CI system.
- Points above that stay true: no measured before-and-after for the CI migration, no cost saving to claim, and the draft is still more than three pages.
- First cut, 2026-12-14: the draft went from 1,589 to about 1,200 words (see `open-questions.md` for what was removed). Still above the two-page target of 900 to 1,000 words.

## Third review, of the two-page PDF (2026-12-14)

Claude's assessment after reading `resume.pdf` cold, as a recruiter or hiring manager would. Opinions, not facts from Niko.

### Red flags and gaps

1. The two "present" projects read as barely started once the reader does the arithmetic. The opener says 27,000 repositories; the GitHub bullet says "about 600 repositories so far"; the CI bullet says the rest move in 2027, three years in, with no share given. The page never says that the monorepos are where development is moving, which is what makes the order sensible. A share of builds or engineers would fix it.
2. It reads as a strong solo builder more than a staff engineer. "Mostly alone", "most of", "mostly on my own" and the summary's "build the core of the system myself" outweigh the one "led". The influence evidence in `info/` is off the page or phrased as paperwork ("Wrote the RFC"): three large decisions made on his recommendation, the data monorepo reusing his setup, GitHub adding `api_host` to `gh` at his push, other teams' tooling moved onto the proxy.
3. Only one before-and-after on the page (20+ minutes to 3 to 5), and it is the last sentence of the longest bullet. The CI migration has none.
4. The proxy carries all GitHub traffic and the page says nothing about its availability. First question an EM asks.
5. The Expert Services bullet is the weakest on page 1: no named problem, and its one number belongs to other people's work.
6. SoundCloud: five years, seven bullets, no results, and the promotion to Staff is hidden because the three roles look like three jobs.
7. Education has no degree and the same dates as Sykus. Known; interview answer is in `job-search.md`.
8. Skills against experience: Rust is in the flagship bullet but not in the skills; Java is his main language and appears nowhere in the Spotify entry; Postgres and Bigtable have thin backing.
9. Sub-section years are unverified by Niko; a reference check or interview could expose a wrong one. (Resolved 2026-12-14: years removed.)

### Strengths that are under-presented

- Decisions won (buy Buildkite, self-host remote execution, Spotify-owned pull requests).
- Leverage: six engineers serving 3,000; the compiler that let the team migrate others by pull request; the data monorepo copying the backend setup.
- The proxy: his most distinctive work, third on the page under the bland heading "GitHub platform".
- Finished work with complete outcomes (no long-lived keys left; all monorepo builds off the legacy system) sits below unfinished work.
- Range before developer infrastructure, and the compiler thread (endil, then the pipeline compiler at work).
- Xhive's engineering discipline (tests, real-time sanitizers) is invisible behind "a groove box I make techno with".

## PDF check for parsing software and AI tools (2026-12-14)

Claude's assessment, from inspecting `resume.pdf` with exiftool, pypdf, pdfminer, PyMuPDF and pdfium. No real applicant tracking system was tested.

- Metadata: Title "Niko Dziemba", Creator is the headless Chrome user-agent string, Producer "Skia/PDF", creation date, language `en`. No Author, no XMP, no document ID, no file paths or source names, no hidden text, no edit history. Niko: the Creator string is fine, leave it.
- Ligatures: fixed (commit e1e6af7). Chrome wrote fi/ff/ffi/fl as ligature characters into the text layer, so 11 words (Staff, configuration, workflows, profiling and others) could not be found by search. `font-variant-ligatures: none` in `render.py`.
- Bold text: Chrome maps the space in Helvetica Neue Bold to a line feed in the font's text map and corrects it with an ActualText span. pdfium and PyMuPDF honour the span; pdfminer and pypdf do not, and read every bold line one word per line (name, job headings, section headings, the bold skill labels). Two fixes tested: Helvetica or Arial instead of Helvetica Neue (no such problem, still two pages, visible change), or repairing the four font maps with pypdf after Chrome (no visible change, all four engines then read the lines whole). Niko chose the repair ("yes", 2026-12-14); it is `repair_bold_spaces` in `render.py`.
- Sub-section years inside the Spotify entry ("CI migration to Buildkite, 2023 – present"): a rule-based parser could take a date range in a heading for a separate job. Same years that are unverified (review item 9) and that Niko was unsure about. Removed on 2026-12-14 with Niko's "yes".
- Fine as it is: single column, no tables, images or page headers; reading order matches `resume.md` in all four engines; standard section names; bullets carry no stray characters; the LinkedIn link holds the full URL.
- Small, both done on 2026-12-14 at Niko's request ("and do the mailto, and the proper pdf name"): the email is now a `mailto:` link, and `render.py` writes `Niko-Dziemba-Resume.pdf` instead of `resume.pdf`. The file name is Claude's choice.
- After these changes: all 24 bold runs and headings read whole in all four engines, no ligature characters, still two pages with the same page break.

## Second PDF check for parsing software and AI tools (2026-12-14)

Claude's assessment, after Niko asked whether the PDF is "100% ready" for automated parsers and AI tools. Checked `Niko-Dziemba-Resume.pdf` with pypdf, pdfminer, PyMuPDF, pdfium and pdf.js (new; it is what most browser-based tools use), plus a look at the rendered pages. Still no real applicant tracking system tested, so "100%" cannot be claimed.

- Text layer: all 54 blocks of `resume.md` (headings, paragraphs, bullets) come out whole and in source order in all five engines, 1,007 words in and 1,007 out. The only non-ASCII characters are the middle dot, en dash and em dash. No ligatures, no letter-spaced headings read as single letters, no images, one column, both links intact, tagged PDF with language `en`.
- Found and fixed: the repair step in `render.py` relabelled the file as PDF 1.3 (pypdf's default), although Chrome writes 1.4 and the tagged structure needs 1.4. Every engine read it anyway; a strict validator could have complained. `render.py` now keeps Chrome's version. No visible change.
- Remaining risks, all about how a rule-based parser splits text into fields, none about reading the text:
  - "Xhive, 2024 – present" and "endil, 2020 – 2021" are date ranges under Personal projects. Same kind of risk as the sub-section years removed earlier, but lower: they sit inside bullets under a heading that is not Experience. Claude's recommendation: leave them.
  - "Company — Title, Team" on one line: a parser may put the team name into the title field or swap company and title. Cosmetic, and corrected by hand in the application form.
  - No phone number (Niko's decision, `contact.md`) and no degree (`education.md`): those form fields stay empty and get filled in by hand.
- The one test that would settle it: upload the PDF to a real application form (Workday, Greenhouse, Ashby, Lever) and look at what it pre-fills. That sends the resume to an outside service, so it is Niko's call.
- Creator metadata, 2026-12-14: Niko asked "should we also strip the chrome UA in the creator line then?", reopening his earlier "leave it". Claude's recommendation was yes, and it is done: `render.py` now drops the Creator entry (the headless Chrome user-agent string). No parser reads it, so this is tidiness, not a parsing fix. Remaining metadata: Title "Niko Dziemba", Producer "Skia/PDF m159" (the same as any PDF saved from Chrome), the two dates, language `en`. Text extraction rechecked afterwards, unchanged.

## Fourth review, after the third-review redraft (2026-12-14)

Claude's assessment of `Niko-Dziemba-Resume.pdf` as rendered at 14:34 (checked: every block of `resume.md` is in the PDF, two pages). Opinions, not facts from Niko.

Fixed since the third review: the repository arithmetic, decisions phrased as paperwork, the missing before-and-after, proxy reliability, the vague Expert Services bullet, the hidden SoundCloud promotion, Java missing from the Spotify entry, the solo-builder impression.

What stands out now:

1. Density. Page 1 is nine Spotify bullets of three to five lines with no white space, and the entry runs onto page 2. A recruiter skimming sees a grey block; the good numbers sit mid-paragraph.
2. The top of the page has no number. The summary and the scope line both list "CI, build systems and version control" within six lines, and neither carries a result.
3. "they hold about 80% of backend work" is awkward; say where development happens.
4. "GitHub platform" is now the longest and strongest section, still third and under a bland heading.
5. "Relocating to Amsterdam in 2027" gives no month; an Amsterdam recruiter wants to know how soon.
6. SoundCloud is still activity without results. Facts are not available; acceptable at five years back.
7. Unchanged and not fixable on the page: no degree, Staff title since 2020, no public work. Interview exposures: AI-directed coding, Postgres and Bigtable on the skills line, Rust in the proxy bullet.
