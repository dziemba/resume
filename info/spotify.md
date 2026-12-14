# Spotify

Sources: Niko (2026-12-14), a screenshot of Niko's LinkedIn profile (2026-12-14), and `spotify-dump.md`.

## Staff Engineer

Joined on 31 January 2022 (Niko, 2026-12-14). LinkedIn shows Feb 2022 - Present. Berlin, Germany. Full-time.

- Joined as Staff Engineer; the title has been the same since day one (Niko, 2026-12-14).
- Still employed there as of 2026-12-14.
- Platform organization. Mostly focused on Pipedream (CI platform) in 2022 - 2025 and HotSauce (CI, version control and code review) in 2026; Niko confirmed those years (2026-12-14).
- Officially his scope was always cross-team, so he is not sure the teams should be shown as separate entries on the resume. Claude's recommendation: one Spotify entry, described by area (CI, build systems, version control) with the cross-team scope stated, and no split by team. To be settled when writing.

## Detailed material

`spotify-dump.md` is an unedited copy of `~/Downloads/what-i-did-at-spotify.md`, dated 2026-12-14: a dump Niko generated on his work laptop from PRs, RFCs and other internal sources. It is raw material, to be edited down and polished later. Treat it as follows:

- It is machine-compiled and Niko has not yet confirmed its contents line by line. Its own "Numbers to check and sources" section lists figures that are proof-of-concept or design-time values, and claims that may not have shipped.
- It contains internal names (systems, teams, a colleague, planning terms) and internal details such as an incident and future plans. What can be named on a public resume is an open question.
- Its last section quotes Spotify's internal Staff Engineer expectations. That is reference material for framing, not resume content.
- Do not edit the dump itself. Verified facts get recorded in this file.

Two companion files from the same source, also copied unedited on 2026-12-14 and to be treated the same way:

- `spotify-dump-follow-ups.md` (from `~/Downloads/what-i-did-at-spotify-follow-ups.md`): work found during the research but missing from the main dump, each with a confidence level for Niko's role, plus a list of sources that were never checked (incidents, feedback docs, slide decks, co-written docs). Many items are low confidence.
- `spotify-dump-gravy.md` (from `~/Downloads/what-i-did-at-spotify-gravy.md`): the gravy proof of concept for "RFC: Spotify-owned Pull Requests" (December 2026), run by Niko as one engineer directing AI coding agents. Has its own "Numbers to check" section; note in particular that the code volume was produced by agents under his direction.

## Verified with Niko

Facts below were confirmed or corrected by Niko directly. Where they differ from the dump files, these take precedence.

### Remote build execution (RBE) — 2026-12-14

- The self-hosted BuildBuddy RBE setup is running in production for all of the data monorepo and the backend monorepo.
- Current size: 14k cores and 50 TiB RAM.
- Builds are "still in the 3-5min range now for small-ish changes". This is the production figure; the dump's "under 4 minutes on about 100 workers" was the proof of concept.
- The "managed RBE would cost 2x to 10x more" comparison was based on vendor sticker prices, not quotes or measured spend.

### Removing target-determinator — 2026-12-14

- Never built. The idea is still considered valid and other people are exploring it now, but Niko's team did not get to it.
- Do not use the dump's "2 to 3 minutes down to 30 seconds, about 10x" claim as an accomplishment. The dump's draft resume bullet about it must be dropped.

### Backend monorepo — 2026-12-14

- The backend monorepo now has about 3k components (the dump's 1,300 was the November 2025 figure).
- The blog post Niko wrote about monorepo CI is internal only. Niko: "probably not worth mentioning".

### Tingle to Buildkite migration — 2026-12-14

- Tingle is still alive. More than 50% of components have been migrated to Buildkite, and all of the monorepos run on Buildkite.
- Overall size: about 2,000 repositories ("2000 repos overall I believe"; from memory, not checked).
- Niko led the migration; many other engineers helped.
- t2bk meant that most things "just magically worked" when moved, without manual rework.
- Not clear yet: whether "50%+ of components" and "2,000 repos" count the same thing, and whether 2,000 is everything on CI or only what is being migrated.

### Build identity without long-lived credentials — 2026-12-14

- TBI stands for Tingle Build Identity.
- It is live. There are no more long-lived keys.
- Niko built most of it ("I believe I built most of it").
- Scale: thousands of repositories/keys. No exact count.

### GitHub Enterprise backup and restore — 2026-12-14

- The backup and restore system is still in use.
- Niko does not know whether GitHub fixed the backup-utils bug upstream. Do not claim an upstream fix.
- Niko is not sure about the numbers (patch "about 25% faster"; full restore 149 to 108 minutes) or how they relate. They come from his June 2023 internal write-up, not from memory. If a figure is used at all, keep it rough (restores about a quarter faster) and confirm with Niko first.

### the-pass and the move to GitHub Enterprise Cloud — 2026-12-14

- Spotify is actively moving from GHES to GitHub Enterprise Cloud with data residency (GHEC-DR). Not finished.
- Already on GHEC-DR: the data monorepo, the backend monorepo, and more than a hundred polyrepos ("hundred+").
- Planned: the client monorepo in January 2027, then the rest of the polyrepos, and eventually shutting down GHES. These are plans, not done.
- All traffic goes through the-pass: humans, internal integrations and external integrations (for example third-party SaaS).
- Scale: about 500 requests per second, about 3k human users, "many hundreds" of integrations/apps.
- Niko built it mostly alone; the team helped with smaller things around it.

### Removing Helios — 2026-12-14

- The dump's account is accurate, including 2 weeks against a planned month.
- Afterwards the build agents ran on plain systemd-docker-run with the existing Puppet setup.
- Niko: "a smaller win and not really technically interesting". Candidate for cutting.

### Gravy — 2026-12-14

- The proof of concept "worked as expected". Claude's reading: this includes the two exit criteria the gravy file leaves unreported (99% API parity, and a fully gravy-owned pull request).
- It is being actively built now and has not shipped. Niko will give an update when there is more progress.
- Reception: the proof of concept was well received by the team. The original "Spotify-owned Pull Requests" RFC was well received by the most senior technical leaders. Gravy itself has not been shared more widely yet because it is still being built.
- AI framing, approved by Niko: saying it was built by directing AI agents is fine. Focus on execution speed and on the high level of verifiability by AI agents. His point: it is not slop because the target is very well defined (API compatibility with GitHub), and the add-on features are human-designed (those come later).

### Monorepos on Buildkite — 2026-12-14

- Client monorepo: moved to Buildkite recently, not by Niko. Do not credit him with it (this also covers dci2bk unless he says otherwise).
- Data monorepo: started as a greenfield monorepo directly on GHEC-DR and Buildkite, built on the lessons from the backend monorepo. Niko: "it just stole its setup basically".

### Buildkite platform — 2026-12-14

- Niko built everything he opened PRs for (autoscaler, agent priority, GPU pools, artifact retention, queue metrics, per the follow-ups file).
- Scale: 3 clusters, about 17k daily builds on Buildkite, 30k cores and 90 TiB RAM for agents in Kubernetes.
- Not clear yet: whether the 30k cores / 90 TiB include the RBE capacity (14k cores / 50 TiB) or are separate from it.

### Working with GitHub on the migration — 2026-12-14

- The main contact with GitHub was Niko's engineering manager (David), not Niko.
- Niko worked on the complex technical parts together with GitHub's Expert Services engineer (Patrick). Do not describe him as the main contact.

### Smaller items from the follow-ups file — 2026-12-14

- None of them matter much to Niko (Tingle V2 hackweek proof of concept, Cloud Spanner evaluation, approved programming languages ADR, scheduler database investigation, Go leak fixes).
- The PR-view UI proof of concept feeds into the gravy work and may be worth a mention there.

### Priorities and remaining dump items — 2026-12-14

- Order of importance, proposed by Claude and confirmed by Niko: (1) leading the Tingle-to-Buildkite migration, (2) CI and remote builds for the monorepos, (3) the-pass, (4) gravy, (5) build identity without long-lived keys.
- Most of the other dump items do not matter to Niko: the GitLab evaluation working group, the security working groups and container signing, the 2022-2023 Tingle reliability work, and most of the 2026 services.
- taste-tester may be worth a mention. In Niko's words it is "a pull-through git + lfs cache that can also compute merge_shas for PRs - which github's API stopped delivering reliably". The dump describes it as an on-demand merge commit service imported into the monorepo and hardened to a tier 2 production service. Niko created it from scratch (2026-12-14).
- Mentoring: Niko had regular 1:1s with a few engineers "where we discussed various things"; nothing formal, and he is not sure it counts. The dump's "mentored a junior engineer weekly" is more specific than what he said. If mentioned, keep it to what he described. Asked how many and for how long, he said: "not sure, maybe 2-3 at the same time, varying people over time?"
- Feedback docs and the other unchecked sources: ignore (Niko).

### Capacity figures — 2026-12-14

- The two sets of figures are separate: 30k cores and 90 TiB RAM for CI agents, and 14k cores and 50 TiB RAM for RBE workers.
- About 2,000 repositories in total, of which about 50% have moved to Buildkite.

### Dump-based claims in the first draft — 2026-12-14

Niko confirmed as "all correct" the claims Claude listed from the dump files: he wrote the 2023 CI strategy; he led the three-month Buildkite evaluation; the legacy CI system is Jenkins-based; the monorepo design story (short-lived pods could not keep Bazel warm, long-lived agents with persistent Bazel servers and local SSD caches, all monorepo builds off the legacy system in January 2025); the proxy attributes every request to its caller and can rewrite expensive requests, which GitHub's cloud does not offer; gravy was built within a week; he found, patched and reported the backup-utils bug; about 50 RFCs, design docs and strategy docs.

### What the proxy's request data is used for — 2026-12-14

- In Niko's words: it "allows us to see exactly each single api request in detail, so we can ask which integration is doing what, exceeds rate limits, which endpoints are slow/timeout on GH side" and more.
- This is the part of the proxy work he values most alongside the networking: the data for analysis and later problem-solving.
