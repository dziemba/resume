# Open questions

Most collection questions are answered. What is left is either optional or a decision for the writing phase.

## Draft status

- `resume.md` is still the long first draft (about 1,550 words, more than three pages).
- Claude proposed cutting it to about two pages in Niko's confirmed priority order: fold strategy and evaluation into the migration bullet, merge the proxy bullets, shorten gravy, combine RFCs and mentoring, and drop backup and restore, the pull-through git cache and the vaguest SoundCloud bullets. Niko said on 2026-12-14 to leave the cut for now and do it later. Do not cut until he asks.
- Dump-based claims: confirmed by Niko as "all correct" (see `spotify.md`).
- Scale figures: approved by Niko.
- Still open: anything that sounds unlike Niko.

Choices Claude made in the draft, not yet commented on by Niko:

- Spotify start shown as Jan 2022 (he joined on 31 January; LinkedIn says Feb 2022).
- One Spotify entry with no team names and no internal codenames.
- Never included: Helios removal, the GitLab evaluation, the security working groups and container signing, the 2022-2023 reliability work, the smaller 2026 services, PR counts.
- A summary paragraph and a skills section, both short.
- No LinkedIn link. Claude recommends adding one once Niko has updated the profile.

## Gaps from the reviews that stay open (2026-12-14)

Niko answered the first 20 questions of the second review on 2026-12-14; the answers are in `spotify.md` under "Answers to the second review". What they did not settle:

- No measured before-and-after for the CI migration (build time, queue time, flakiness, cost). Niko described what Buildkite makes possible instead. No cost figure of any kind.
- Proxy reliability: "super reliable", no number.
- When the first production repository moved to Buildkite; whether CI-caused flakiness went away with RBE in production; who signed off the three big decisions. Not answered, low priority.

## Waiting on Niko

- Repository counts (he said he will get back on this). Three things to settle together: the total number of repositories on CI (about 2,000 was from memory); whether "about 50% moved to Buildkite" counts repositories or components, given his later "polyrepos mostly still on legacy systems"; and whether "thousands of repositories" in the build-identity bullet fits that total (one key per repository). Until then the draft gives no share for the CI migration.

## Second review: questions still open (2026-12-14)

Numbering continues from Niko's answers (he used 1 to 20), so an answer given by number can be resolved here. "CI migration" means legacy CI to Buildkite; "GitHub migration" means GitHub Enterprise Server to GitHub Enterprise Cloud with data residency. Remove each once answered.

Older roles:

21. SoundCloud CI: when he built the GoCD system, what it replaced, alone or with a team, and whether about 150 engineers is who it served.
22. What the October 2020 promotion to Staff at SoundCloud was for.
23. Concrete examples for "coordinated technical changes", "advised on architecture" and the JVM performance bullet, or cut the first two.
24. ad2games ad server: language, his own work or a team's, what kind of ad serving.
25. Sykus: number of schools, what he built versus his co-founder, technologies, how it ended.

Skills and interview exposure:

26. Rust (proxy filters) and C++ (Xhive): did he write the Rust himself, and would he want to be interviewed on either? Was the controller firmware hand-written?
27. Technologies line: additions and removals; whether BuildBuddy and GitHub Expert Services may be named publicly.

Decisions (Claude's recommendation in brackets):

28. Spotify start shown as Jan 2022 [yes, and change LinkedIn from Feb].
29. Years on the Spotify sub-sections, to show how scope grew [yes]. Needs the build-identity year, which he gave as "2024 I believe? but not sure".
30. Drop the 1:1 line [yes].
31. Xhive: keep the entry [yes], and keep or delete its line "Hand-written for the first two years. Since late 2026 I build it by directing AI coding agents". Niko said "we're not including that anyway" when asked whether hand-writing stopped a year ago or in October 2026; if the line stays, that still needs an answer.

Follow-ups from his answers:

32. "6 engineers in the CI team": including him or not? The draft says "in a CI team of six engineers".
33. Git tarball cache: the dump says he rewrote an existing cache as a Java service, and the draft says "which I rewrote". Created or rewrote?
34. Two dump details still unconfirmed: the cutover of other teams' tooling onto the proxy (about 63 PRs in about 28 repositories), and backup "with monitoring and a recovery plan".
35. Did any of his work on Spotify's open-source GitHub Java client reach the public repository?
36. New details now in the draft that may not be public: the two legacy CI systems, the 2027 plan for the remaining repositories, the app caught polling the pull request API, the `gh` CLI `api_host` setting, the team of six. OK to show?

## Follow-ups from Niko's preferences (2026-12-14)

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

- Interview language: Niko is undecided between Java and C++. This affects how firmly C++ is presented.

## Optional details

- SoundCloud: concrete examples behind "organization-wide technical changes" and "architecture consultations", if those bullets are kept. Confirm the reading that about 150 engineers is the number of people the CI system served.
- Sykus: technologies beyond Linux and netboot, and how the company ended.
- Education: start and end months of the studies, if months are shown there.
- Any work before or during university besides Sykus? LinkedIn shows nothing earlier.

## Not Claude's task

- Niko will update LinkedIn himself once the resume is done, so that it matches (education in particular).
