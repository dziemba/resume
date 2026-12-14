# Open questions

Most collection questions are answered. What is left is either optional or a decision for the writing phase.

## Draft status

- `resume.md` is still the long first draft (about 1,300 words, roughly three pages).
- Claude proposed cutting it to about two pages in Niko's confirmed priority order: fold strategy and evaluation into the migration bullet, merge the proxy bullets, shorten gravy, combine RFCs and mentoring, and drop backup and restore, the pull-through git cache and the vaguest SoundCloud bullets. Niko has not yet said to go ahead, so the cut has not been made.
- Dump-based claims: confirmed by Niko as "all correct" (see `spotify.md`).
- Scale figures: approved by Niko.
- Still open: anything that sounds unlike Niko.

Choices Claude made in the draft, not yet commented on by Niko:

- Spotify start shown as Jan 2022 (he joined on 31 January; LinkedIn says Feb 2022).
- One Spotify entry with no team names and no internal codenames.
- Never included: Helios removal, the GitLab evaluation, the security working groups and container signing, the 2022-2023 reliability work, the smaller 2026 services, PR counts.
- A summary paragraph and a skills section, both short.
- No LinkedIn link. Claude recommends adding one once Niko has updated the profile.

## Gaps found in Claude's review of the first draft (2026-12-14)

The draft says what was built and at what scale, but rarely what changed as a result. Facts that would close the gaps:

- Before and after for the CI migration: build times, queue times, reliability, cost, or anything else measured on the legacy system versus Buildkite.
- Share of builds or engineers now on Buildkite. If the monorepos carry most of the activity, "about half of 2,000 repositories" undersells it.
- How many engineers the CI and GitHub platforms serve in total.
- Any cost figure: CI spend, or what self-hosting RBE saved.
- Leadership facts: how many engineers worked on the migration under Niko's technical lead, how many teams had to adopt it, and decisions he got the organization to make.
- Reliability of the proxy: availability target or record.
- Whether to show how his scope grew from 2022 to 2026, which the grouping by area currently hides.

## Follow-ups from Niko's preferences (2026-12-14)

- Proxy analytics: what was the request data from the proxy used for afterwards (reports, decisions, problems found)? He named this as a highlight, and the draft does not mention it.
- Mentoring line: Niko dislikes hand-holding junior engineers. Claude recommends dropping the 1:1 line from the Spotify entry.
- Order: Claude recommends moving the proxy higher in the Spotify entry, since it is his favourite work and the kind he wants more of.
- "Why are you leaving?" has a simple answer for interviews: the move to Amsterdam.

## To decide when writing

- Spotify dates: Niko joined on 31 January 2022, LinkedIn shows Feb 2022. Pick one and keep LinkedIn consistent.
- Spotify teams: mention Pipedream and HotSauce at all? Claude recommends a single entry described by area, with the cross-team scope stated.
- Skills section: Claude recommends one short line of languages (Java, Go, C++, Rust; Scala and Ruby from earlier jobs) and one of technologies, no keyword list. Niko has not gone through the dump's technology table item by item.
- Mentoring: one modest line or none. Niko described regular, informal 1:1s with 2-3 engineers at a time, varying over time.
- Xhive: Claude recommends a short personal-project entry that says it is built in C++, hand-written until late 2026 and with AI agents since. Niko has answered the questions about it but has not explicitly said to include it.
- taste-tester: Niko said it "maybe" should be mentioned.

## Needs an update from Niko before writing

- Gravy: it is being built now and has not shipped. Ask for the current state. Also confirm the reading that both exit criteria the gravy file leaves unreported (99% API parity, a fully gravy-owned pull request) were met.
- Interview language: Niko is undecided between Java and C++. This affects how firmly C++ is presented.

## Optional details

- SoundCloud: concrete examples behind "organization-wide technical changes" and "architecture consultations", if those bullets are kept. Confirm the reading that about 150 engineers is the number of people the CI system served.
- Sykus: technologies beyond Linux and netboot, and how the company ended.
- Education: start and end months of the studies, if months are shown there.
- Any work before or during university besides Sykus? LinkedIn shows nothing earlier.

## Not Claude's task

- Niko will update LinkedIn himself once the resume is done, so that it matches (education in particular).
