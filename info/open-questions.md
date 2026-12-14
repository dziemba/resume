# Open questions

Most collection questions are answered. What is left is either optional or a decision for the writing phase.

## Draft status

- `resume.md` was cut on 2026-12-14 at Niko's request, from 1,589 to about 1,200 words. Claude's target is two pages, roughly 900 to 1,000 words. The long version is in git history (commit 781f617).
- What the cut did: shortened the summary; folded strategy and evaluation into the migration bullet; shortened the proxy bullets (dropped the `gh` `api_host` setting and the monorepo-clone example); shortened Spotify-owned pull requests (dropped Postgres/Bigtable and the merge queue detail); dropped backup and restore; dropped five SoundCloud bullets (tech-debt guidelines, core backend services, the engineering CLI, Docker base images, agent automation); dropped the ad2games "contributed to internal backend systems" bullet; shortened Sykus and the personal projects (dropped the finished tracks and one-hour set).
- Niko on 2026-12-14: "I like the git cache, keep that for now." The pull-through git cache bullet stays.
- Second cut, 2026-12-14, approved by Niko ("yes, apply 1 to 6"): removed the CI migration intro paragraph (the Jenkins-based origin moved into the first bullet), Sykus down to one line, personal projects down to one sentence each, removed the "Direction" sub-section with the "about 50 RFCs" figure, dropped "moved tooling and services owned by other teams onto the proxy", shortened the version control skills line. Now about 1,080 words.
- Fitted to two pages against the PDF render, 2026-12-14, approved by Niko ("do all 3"): Languages folded into the Skills list (first skills line renamed "Programming"); cut the git cache's second sentence (the tarball cache for the build agents) and "I am now building the production version with half of the team"; `render.py` layout tightened to 9.5pt, line height 1.35, margins 14/16mm, smaller heading spacing, and sub-headings kept with their first bullet. Now 1,058 words and exactly two pages: the Spotify entry fills page 1, and page 2 has about five lines to spare.
- Still held back as candidates if space is needed: merging the two SoundCloud productivity roles, and the "planned to move in 2027" sentence.
- Dump-based claims: confirmed by Niko as "all correct" (see `spotify.md`).
- Scale figures: approved by Niko.

Confirmed by Niko on 2026-12-14: one Spotify entry with no team names or codenames; the list of items left out (Helios removal, the GitLab evaluation, the security working groups and container signing, the 2022-2023 reliability work, the smaller 2026 services, PR counts); CI migration stays first in the Spotify entry; Sykus without the number of schools; tone "fine for now"; LinkedIn link added.

## Third-review draft, waiting for Niko (2026-12-14)

`resume.md` was redrafted after the third review (see `draft-review.md` and "Third review, numbered answers" in `spotify.md`). About 1,210 words, still two pages; the Spotify entry now runs two bullets onto page 2. Wording Claude chose and Niko has not yet approved:

- Settled by Niko, 2026-12-14: "without an outage" ("without"); "I now lead the production build with three engineers" ("yes" to leading); the monorepo shares and the history rewrite figures may be published ("yes").
- History rewrite: settled, see "The history rewrite and the backend monorepo's move to GHEC-DR" in `spotify.md`. The new bullet's wording is Claude's and waits for Niko's OK. Still open: what was done about the secondary rate limits.
- "can rewrite expensive requests": removed, the proxy only logs and blocks (see `spotify.md`).
- SoundCloud is one entry, "Senior Software Engineer, then Staff Engineer", with the promotion month in the line under the heading. Niko wanted the team move shown ("I think the move makes sense though no?") and asked whether to "fudge it a bit and make the staff promo also the move to backend prod". Claude's answer: no, the move was Jul 2018 and the promotion Oct 2020, and LinkedIn shows both. The sub-headings now read "Backend Engineering Productivity, from Jul 2018" and "Anti-Abuse, until Jun 2018": single dates, not ranges, to keep the parser risk recorded in `draft-review.md` low. Waiting for Niko's OK.
- "Got GitHub to add an `api_host` setting" for his "I pushed github to build this".
- `render.py` did not produce the named PDF in Claude's session (headless Chrome exits with an error after writing the file); the page count was checked on a PDF printed directly from `resume.html`.

## Fourth-review edits, waiting for Niko (2026-12-14)

Applied on Niko's "go": a result and the 3,000 engineers in the summary; the scope line cut to "with a cross-team scope"; the first CI bullet split in two; "happens in them" for the monorepo shares; heading "GitHub traffic and pull requests"; shorter `api_host` and git cache sentences (the cache bullet no longer says why merge commits are computed). Header says "relocating to Amsterdam" (see `scope.md`). About 1,220 words, two pages. Not achieved: the Spotify entry still runs five lines onto page 2; ending it on page 1 means cutting one more bullet, which is Niko's call.

## Gaps from the reviews that stay open (2026-12-14)

Niko answered the first 20 questions of the second review on 2026-12-14; the answers are in `spotify.md` under "Answers to the second review". What they did not settle:

- No measured before-and-after for the CI migration (build time, queue time, flakiness). Niko described what Buildkite makes possible instead.
- Cost: settled, there is no saving to claim. Niko: "cost was never really an issue, growth was more important, so we didn't really save anything".
- Proxy reliability: "super reliable", no number.
- When the first production repository moved to Buildkite; whether CI-caused flakiness went away with RBE in production; who signed off the three big decisions. Not answered, low priority.

## Settled on 2026-12-14, for reference

- Repository counts: Niko asked whether exact numbers are needed or magnitude is enough. Claude's answer: magnitude is enough. The draft states 27,000 repositories in total and about 600 on GHEC-DR, and gives no share for the CI migration. The earlier "about 2,000 repositories, half on Buildkite" stays unused.
- Sub-section years: removed from the resume on 2026-12-14 with Niko's "yes". Before that he was unsure ("not sure I like these years, should we just remove them? but looks ok"), and they came from the dump unchecked. The years are still listed in `spotify.md` if they are ever wanted back; build security (2023 – 2024) is the least certain.
- BuildBuddy and GitHub Expert Services may be named ("yes fine").

## Follow-ups from Niko's preferences (2026-12-14)

- "Why are you leaving?" has a simple answer for interviews: the move to Amsterdam.

## To decide when writing


## Needs an update from Niko before writing

- Nothing at the moment.

## Optional details

- Sykus: technologies beyond Linux and netboot.
- Education: start and end months of the studies, if months are shown there.
- Any work before or during university besides Sykus? LinkedIn shows nothing earlier.

## Not Claude's task

- Niko will update LinkedIn himself once the resume is done, so that it matches (education in particular).
