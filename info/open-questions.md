# Open questions

Most collection questions are answered. What is left is either optional or a decision for the writing phase.

## Draft status

- `resume.md` is still the long first draft (about 1,300 words, roughly three pages).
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

## Gaps found in Claude's review of the first draft (2026-12-14)

The draft says what was built and at what scale, but rarely what changed as a result. Facts that would close the gaps:

- Before and after for the CI migration: build times, queue times, reliability, cost, or anything else measured on the legacy system versus Buildkite.
- Share of builds or engineers now on Buildkite. If the monorepos carry most of the activity, "about half of 2,000 repositories" undersells it.
- How many engineers the CI and GitHub platforms serve in total.
- Any cost figure: CI spend, or what self-hosting RBE saved.
- Leadership facts: how many engineers worked on the migration under Niko's technical lead, how many teams had to adopt it, and decisions he got the organization to make.
- Reliability of the proxy: availability target or record.
- Whether to show how his scope grew from 2022 to 2026, which the grouping by area currently hides.

## Second review: questions put to Niko (2026-12-14)

Claude re-read `resume.md` against everything in `info/` and asked Niko the 31 questions below. "CI migration" always means legacy CI to Buildkite; "GitHub migration" means GitHub Enterprise Server to GitHub Enterprise Cloud with data residency. The numbers match the ones used in the conversation, so an answer given by number can be resolved here. Remove each once answered.

Possible errors and contradictions:

1. Build-identity bullet says "thousands of repositories"; the CI migration bullet says "roughly 2,000 repositories" in total. Both from Niko, and the 2,000 was from memory. Which holds, and can it be checked?
2. "Along with all monorepos" credits the CI migration he led with the client monorepo, which he said was moved "not by Niko". Part of the CI migration he led, or separate?
3. "All of Spotify's GitHub traffic" through the proxy (summary and bullet). The dump mentions later RFCs to bring gh CLI, git and LFS traffic under it and a 2027 plan to capture 100% of internal integration traffic. Does git/LFS traffic go through it today? GHES traffic too, or only GHEC-DR?
4. The draft's "pull-through cache for git and LFS that also computes merge commits" may merge two services from the dump: taste-tester ("imported" and hardened, July 2026) and buildkite-git-cacher (rewritten as a Java service). Niko said he created taste-tester from scratch. One thing or two, and created when?
5. `skills.md` says no hand-written code in the last year; `xhive.md` says Xhive was hand-written until about October 2026. The line "Hand-written for the first two years" depends on which is right.
6. "Built the Buildkite agent platform": the dump lists a colleague as sole author of the MVP architecture doc. Is "built the platform" fair, or "built much of"?
7. Dump details in the draft that were not in the list Niko confirmed: the cutover of other teams' tooling onto the proxy (about 63 PRs in about 28 repositories), backup "with monitoring and a recovery plan", and RBE "replaced a hand-built cluster" (built by whom?).

Outcomes:

8. CI migration: why Spotify left the legacy CI system, in a sentence.
9. Before and after on Buildkite: build time, queue time, flakiness, cost; and the rough share of pipelines that worked unchanged through the compiler.
10. Share of all CI builds now on Buildkite, or builds per day still on the legacy system.
11. When the CI migration proper started, the target date for shutting the legacy system down, and what holds up the remaining half.
12. RBE: what small-change builds took before the 3 to 5 minutes; whether CI-caused flakiness went away in production.
13. Proxy: one or two concrete things its data or request rewriting made possible; reliability since the 2026-05-28 outage.
14. Whether about 3,000 is also the number of engineers the CI platform serves.
15. Build identity: the year the last long-lived key went, and roughly how many keys.

Leadership:

16. CI migration: engineers on it, teams that had to move, and who drove adoption.
17. Decisions the organization made on his recommendation (build-or-buy, self-hosted RBE, Spotify-owned pull requests) and who signed off.
18. Interviewing, on-call or incident command, internal talks, open source (did any github-java-client work reach the public repository?).
19. Gravy: both exit criteria met? Who builds the production version? Is the RFC formally accepted?
31. GitHub migration: the draft reports its progress (both monorepos and 100+ repositories on the cloud instance) but never says what his role in it is beyond the proxy. Who leads it technically, and what did he do on "the hardest technical parts" with GitHub's Expert Services engineer?

Older roles:

20. SoundCloud CI: when he built it, what it replaced, alone or with a team, and whether about 150 engineers is who it served.
21. What the October 2020 promotion to Staff at SoundCloud was for.
22. Concrete examples for "coordinated technical changes", "advised on architecture" and the JVM performance bullet, or cut them.
23. ad2games ad server: language, his own work or a team's, what kind of ad serving.
24. Sykus: number of schools, what he built versus his co-founder, technologies, how it ended.

Skills and interview exposure:

25. Rust (proxy filters) and C++ (Xhive): hand-written or agent-written, and would he want to be interviewed on them? What existed in Xhive at the October 2026 switch? Was the controller firmware hand-written?
26. Technologies line: additions and removals; whether BuildBuddy and GitHub Expert Services may be named publicly.

Decisions (Claude's recommendation in brackets):

27. Spotify start shown as Jan 2022 [yes, and change LinkedIn from Feb].
28. Years on the Spotify sub-sections, to show how scope grew [yes].
29. Drop the 1:1 line [yes].
30. Keep the Xhive entry [yes].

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

- Gravy: it is being built now and has not shipped. Ask for the current state. Also confirm the reading that both exit criteria the gravy file leaves unreported (99% API parity, a fully gravy-owned pull request) were met.
- Interview language: Niko is undecided between Java and C++. This affects how firmly C++ is presented.

## Optional details

- SoundCloud: concrete examples behind "organization-wide technical changes" and "architecture consultations", if those bullets are kept. Confirm the reading that about 150 engineers is the number of people the CI system served.
- Sykus: technologies beyond Linux and netboot, and how the company ended.
- Education: start and end months of the studies, if months are shown there.
- Any work before or during university besides Sykus? LinkedIn shows nothing earlier.

## Not Claude's task

- Niko will update LinkedIn himself once the resume is done, so that it matches (education in particular).
