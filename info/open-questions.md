# Open questions

Most collection questions are answered. What is left is either optional or a decision for the writing phase.

## Draft status

- `resume.md` is still the long first draft (about 1,550 words, more than three pages).
- Claude proposed cutting it to about two pages in Niko's confirmed priority order: fold strategy and evaluation into the migration bullet, merge the proxy bullets, shorten gravy, combine RFCs and mentoring, and drop backup and restore, the pull-through git cache and the vaguest SoundCloud bullets. Niko said on 2026-12-14 to leave the cut for now and do it later. Do not cut until he asks.
- Dump-based claims: confirmed by Niko as "all correct" (see `spotify.md`).
- Scale figures: approved by Niko.
- Still open: anything that sounds unlike Niko.

Choices Claude made in the draft, not yet commented on by Niko:

- One Spotify entry with no team names and no internal codenames.
- Never included: Helios removal, the GitLab evaluation, the security working groups and container signing, the 2022-2023 reliability work, the smaller 2026 services, PR counts.
- A summary paragraph and a skills section, both short.
- No LinkedIn link. Claude recommends adding one once Niko has updated the profile.

## Gaps from the reviews that stay open (2026-12-14)

Niko answered the first 20 questions of the second review on 2026-12-14; the answers are in `spotify.md` under "Answers to the second review". What they did not settle:

- No measured before-and-after for the CI migration (build time, queue time, flakiness, cost). Niko described what Buildkite makes possible instead. No cost figure of any kind.
- Proxy reliability: "super reliable", no number.
- When the first production repository moved to Buildkite; whether CI-caused flakiness went away with RBE in production; who signed off the three big decisions. Not answered, low priority.

## Repository counts: partly answered

- Niko, 2026-12-14: 27k repositories in total, 600 of them (including the monorepos) on GHEC-DR, the rest on GHES. In the draft.
- Still open: how many of the 27k build on CI (his earlier "about 2,000 repositories", from memory, may be that or may be wrong), and what the earlier "about 50% moved to Buildkite" counted, given "polyrepos mostly still on legacy systems". The draft gives no share for the CI migration until this is settled.
- "Thousands of repositories" in the build-identity bullet (one key per repository) now fits the total.

## Second review: what is still open (2026-12-14)

All numbered questions are answered except the technologies line. Answers are in `spotify.md`, `soundcloud.md`, `ad2games.md`, `sykus.md`, `skills.md` and `xhive.md`.

- Technologies line: Claude gave Niko a numbered list of options on 2026-12-14; he will say which to keep. Also whether BuildBuddy and GitHub Expert Services may be named publicly.
- Years on the Spotify sub-sections come from the dump and need Niko's check, build security (2023 – 2024) in particular.
- Sykus: the draft leaves out that only two schools used it. Niko has not commented.

## Follow-ups from Niko's preferences (2026-12-14)

- Order: Claude recommends moving the proxy higher in the Spotify entry, since it is his favourite work and the kind he wants more of.
- "Why are you leaving?" has a simple answer for interviews: the move to Amsterdam.

## To decide when writing

- Spotify teams: mention Pipedream and HotSauce at all? Claude recommends a single entry described by area, with the cross-team scope stated.
- Skills section: Claude recommends one short line of languages (Java, Go, C++, Rust; Scala and Ruby from earlier jobs) and one of technologies, no keyword list. Niko has not gone through the dump's technology table item by item.

## Needs an update from Niko before writing

- Interview language: Niko is undecided between Java and C++. This affects how firmly C++ is presented.

## Optional details

- Sykus: technologies beyond Linux and netboot.
- Education: start and end months of the studies, if months are shown there.
- Any work before or during university besides Sykus? LinkedIn shows nothing earlier.

## Not Claude's task

- Niko will update LinkedIn himself once the resume is done, so that it matches (education in particular).
