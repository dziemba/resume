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

## Answers to the second review — 2026-12-14

Niko's answers to the numbered questions in `open-questions.md`, in his words where quoted. Where they differ from earlier sections of this file or from the dump files, these take precedence.

### Why the CI migration happened

- "We had two systems: TeamCity (for client use-cases) and Tingle for mostly everything else. Tingle was Spotify-built with tons of custom complexity. it used jenkins under the hood but all the job orchestartion was hand-built. Having two systems was a lot of maintenance effort, and building a custom CI system also not worth it. So we consolidated on the market leader buildkite at that point. We still do all the agent/infra hosting ourselves, but orchestration is handled by buildkite".

### What Buildkite gives that Tingle did not

- "Tingle only had a single agent per pipeline. Buildkite allows fully concurrent steps, on K8s, with differernt architectures (amd,arm64) and also with GPU support and various cpu/mem sizes, all on an auto-scaling K8s cluster".
- No measured before-and-after figures (build time, queue time, flakiness, cost) were given, and no share for pipelines that worked unchanged through the compiler.

### State and order of the CI migration

- "monorepos all on BK. polyrepos mostly still on legacy systems but will all be moved in 2027".
- Why the monorepos went first: "legacy systems couldn't handle the scale/infra/size requirements of the monorepos. so they had prio. since we're moving most stuff into monorepos, polyrepos got downprioritized since they work fine for now on the legacy systems."
- Of the monorepos, the backend and data monorepos were Niko's work ("backend+data was me"). The client monorepo was not (see "Monorepos on Buildkite" above).
- Claude's note: "polyrepos mostly still on legacy" sits badly with the earlier "about 2,000 repositories in total, of which about 50% have moved". Possibly the 50% counts components, with the monorepo components included. Niko is checking the repository count (question 1), so the draft carries no share until he reports back.
- When the first production repository moved was not answered.

### Team and rollout

- "6 engineers in the CI teeam." Whether the six include Niko is not stated.
- "we made the move painless (just a single line change usually in the pipeline config), so we sent out PRs and only had the owning teams approve/merge them."
- "We had an EM/PM doing their job, I did the tech part but was also heavily involved in business stuff".
- This replaces the earlier "many other engineers helped" as the description of who worked on it.

### Buildkite platform

- "Built much of" the agent platform is the right wording ("much of is probably fine"). On the colleague named in the dump as author of the MVP architecture doc: "I don't think annelle did much tbh".

### Remote build execution

- The earlier cluster was a BuildBuddy proof of concept: "BB cluster was hand-built by the monorepo folks in a day or so, it was just a POC. I crated the productionized version of it".
- Before RBE: "we had 20min+ builds on a single agnet just doing bazel build itself".
- Whether CI-caused flakiness went away in production was not answered.

### the-pass

- It covers both GHES and GHEC-DR, "and literally everything goes through it now (browser traffic is just TLS pass through), everything else is tls-terminated".
- "`gh` cli got a new api_host key because I pushed github to build this".
- Reliability: "super reliable".
- Examples of what its data made possible: "we caught a vibecoded app that lists PRs aggressively by polling the API every second. this was super easy to identify and block in the proxy. we also inspect git traffic so we can see who does full clones of the monorepo and isn't using the spotify-provided installer wrapper that uses the GCS tarballs".
- About 3,000 is also the number of engineers the CI platform serves ("yes").

### Git tarball cache and taste-tester

- The draft's cache bullet covers both services from the dump: the git tarball cache (buildkite-git-cacher) and taste-tester. "taste-tester then uses the tarballs to seed its initial clone."
- When he built taste-tester: "not sure when I built it, probably a few months ago".
- The dump says he rewrote the tarball cache as a Java service; Niko has not said in his own words whether he created or rewrote it.

### Build identity

- "one key per repo. we did this in 2024 I believe? but not sure". Do not state the year until he is sure.

### Decisions made on his recommendation

- Confirmed as "the 3 big ones": buying Buildkite instead of building a second version of the in-house system, self-hosting remote build execution, and Spotify-owned pull requests. Who signed off was not answered.

### Interviewing and on-call

- He did both, "but nothing interesting there". Not resume material. The question about open-source contributions was not answered.

### Gravy update

- Both exit criteria the gravy file leaves unreported were met ("yes").
- The production version is being built by "me and half of the team".
- The "Spotify-owned Pull Requests" RFC is accepted.

### His role in the GitHub migration

- "the actual migration was done by other engineres in the team (it's mostly just busywork/runbooks etc.)". Niko gave this under the number 20; Claude reads it as the answer to the question about his role in the GHES to GHEC-DR migration (number 31 in the list), which showed as a second "20" on his screen.
- So his part is the proxy and the hard technical problems, not moving the repositories. Do not credit him with the repository moves.

### Hand-written code

- Asked which note is right (no hand-written code in the last year, or Xhive hand-written until about October 2026), Niko answered: "does it matter? we're not including that anyway". Unresolved; the Xhive entry in the draft still says "Hand-written for the first two years".

## More answers — 2026-12-14 (second review, second round)

- CI team: the six engineers include Niko.
- Git tarball cache: "let's just say I wrote it from scratch". The dump calls it a rewrite of an existing cache as a Java service. The draft says "which I also wrote", which holds either way.
- Confirmed ("yes"): he moved other teams' tooling and services onto the proxy, and backup and restore came with monitoring and a recovery plan.
- Open source: "nothing noteworthy (github-java-client is no longer open source and ugly anyway)".
- Fine to show on the resume ("all fine to share"): the two legacy CI systems, the 2027 plan for the remaining repositories, the app caught polling the pull request API, the `gh` CLI `api_host` setting, the team of six.
- Decisions: Spotify start shown as Jan 2022; years on the Spotify sub-sections; the 1:1 line dropped.
- Years on the sub-sections are Claude's, taken from the dump: CI migration 2023 – present, monorepo CI and RBE 2024 – 2026, GitHub platform 2023 – present, build security 2023 – 2024 (RFC dated September 2023 in the dump; Niko: "we did this in 2024 I believe? but not sure"). Niko has not checked them.
- Removed from the resume on 2026-12-14: asked whether to drop the years from the four sub-headings (they are unverified, and a date range in a sub-heading can look like a separate job to parsing software), Niko said "yes". The sub-headings stay, without years.

## Repository counts — 2026-12-14

- Niko: "spotify has 27k repos currently, 600 (incl the monorepos) on ghec-dr, the rest still on ghes". This replaces the earlier "more than a hundred polyrepos" on GHEC-DR.
- How the 27k relates to the earlier "about 2,000 repositories" for CI is not settled; see `open-questions.md`.

## Third review answers — 2026-12-14

Source: Niko, replying to the third review in `draft-review.md`.

- Monorepos as the outcome: "the main blockers/bottlenecks were the monorepos, which are now on ghec-dr and buildkite. so that's a huge win, and we're just left with the long-tail." He proposes to "remove the repo count completely and just focus on monorepo outcomes". Claude's note: the section "the-pass and the move to GitHub Enterprise Cloud" above records the client monorepo's move to GHEC-DR as planned for January 2027; asked Niko which monorepos he means.
- Solo work and enabling teams: "yes, I built a lot of stuff solo. I like that. but it doesn't go over well. I also like enabling teams in the right setting. so let's fudge the resume a bit in that direction but without lying."

## Third review, numbered answers — 2026-12-14

Source: Niko, answering Claude's 21 questions. Quotes are his. Where they differ from earlier sections, these take precedence.

### Monorepos

- Client monorepo: "still on ghes but fully on buildkite now". So all monorepos run on Buildkite; only the backend and data monorepos are on GHEC-DR. Niko asked whether the resume could "fudge that a little"; Claude's answer is that no fudging is needed, the resume states each fact separately.
- Share of work in the monorepos: "80% backend work, 100% client work. 70% data work".

### Team

- CI migration, who did what: "can't remember tbh. I led the work and we all worked on various things, so even split. everybody did a little bit of everything".
- Production version of Spotify-owned pull requests: "it's me + 3 engineers". He did not say in so many words that he leads the group.
- Integrations moved onto the proxy: "100+ integrations, most of them 'for free' through the github-java-client my team owns, the rest one-by-one. I did the documentation and the PRs, teams just had to approve basically."

### What was wrong with the legacy CI for the monorepos

- "doing a huige bazel build on a single machine causes very slow build times, flakiness. also the old system didn't have a great log viewer, didn't support auto-scaling of agent pools and didn't have arm64 machines. it was fine for polyrepos but completely not fine for big monorepos. also we didn't have a proper identity/auth split for master vs PR etc. also another huge issue was the bazel workdir wasn't persistet across runs (we had a tarball thingy that copied state but it was super slow)".

### Remote build execution

- The 3 to 5 minutes for small changes includes tests: "incl tests due to fully paralallelization of builds+tests in RBE workers + fast agents with local SSDs and cross-job persistent bazel state and even keeping bazel servers running across jobs". The earlier "20min+" was the Bazel build step alone.

### TeamCity

- "teamcity is close, the main monorepo usecases are off it, now just some small longtail stuff". Not shut down yet.

### the-pass

- "Can rewrite expensive requests": Niko was not sure what Claude meant by the question. Asked again with an explanation.
- The move to GHEC-DR was not transparent to users: "no we made the move explicit". Do not claim the proxy hid the move.
- Carries all traffic since May 2026.
- Outages: "no real outage due to (14)", where 14 is: "whole team oncall for it. it has thousands of unit+integration+regression tests that run in CI. rollout is slow/staged, with drains etc. no canary."
- `gh` `api_host`: "allows people to use `gh` cli as normal but forces all api requests to go ghrough the specifyed host, which is our proxy endpoint".

### Git caches

- What they improved: "both. 500+ CI agents pulling a large monorepo on scale-up/redeploy breaks github and is super slow. even without load, a full clone takes 20min. pulling and extracting the tarball just 1min."

### Hardest parts of the GHEC-DR move (with GitHub's Expert Services engineer)

- "rewriting history of services-pilot (backend monorepo) from 3mio to 200k commits (everything squashed) which caused significant slowdown. also the secondary rate limit stuff". Not clear: whether the slowdown came from the 3 million commits or from the rewrite, and what was done about the secondary rate limits. "services-pilot" is an internal name.

### Languages

- The pipeline compiler, the build identity system and the merge-commit cache are "all java".

## the-pass does not rewrite requests — 2026-12-14

Source: Niko, asked for an example of "can rewrite expensive requests".

- "for now the proxy just logs and blocks certain things. but it would enable us to put caches etc in there easily (this is planned with the upcoming gravy work)".
- This corrects the dump's claim, which Niko had confirmed in bulk as "all correct". The phrase is removed from `resume.md`. Caches in the proxy are a plan, not done; do not claim them.
- For the hardest parts of the GHEC-DR move (history rewrite, secondary rate limits) Niko pointed to an issue in GitHub's private customer repository for Spotify (number 1097). It contains Spotify internals: only a summary may be committed here. Claude could not open it on 2026-12-14 (no GitHub CLI or work login on this machine).

## Slow merges in the backend monorepo — summary of a GitHub support issue (2026-12-14)

Source: Claude's summary of issue 1097 in GitHub's private customer repository for Spotify, read with Niko's permission on 2026-12-14. Niko asked that only a summary be kept here, so there are no hostnames, paths, console output or raw benchmark tables. Niko opened the issue on 2026-03-09 and GitHub closed it on 2026-03-31. The other party is GitHub's Expert Services engineer.

- Problem: the GitHub Enterprise Server instance was overloaded by the background jobs that compute merge commits for pull requests. A merge in a fresh clone of the backend monorepo took about 25 seconds.
- Niko's first guess: the repository was badly packed on the server, because running git maintenance on a clone brought the merge down to about 5 seconds.
- GitHub's engineer explained how GitHub repacks large repositories and doubted that packing was the cause. He asked for checks on the server and for more benchmarks.
- Niko ran the server checks and a benchmark matrix over both monorepos (backend and client): clone type, how far a branch is behind, kind of maintenance, and the commands merge, merge-base and merge-tree. He published the scripts as gists. Findings:
  - Repacking of any kind made no real difference; the clone was already well packed.
  - The speed-up came from writing the commit graph, which git maintenance also does. Benchmarked alone it had the same effect (merge-base from about 14 seconds to about 2).
  - How many commits a branch is behind matters a great deal. The backend monorepo was importing components with their full git history, about 10 components a day at the time, so its main branch gained about 58,000 commits in three days against about 820 in the client monorepo, roughly 70 times more.
- Both agreed on the root cause: the imported history, not packing or the server's commit graphs, which were checked and found fresh.
- Options discussed: slowing or stopping the imports, grafting, or squashing each component into a single commit, which Niko called a last resort at the time. Imports were expected to take another one to two months. Niko also planned to check whether feature branches could be kept more up to date.
- The issue was later linked from a GitHub proposal of July 2026 to squash the component imports. Claude has not read that proposal.
- Claude's reading, not confirmed by Niko: this is the background to his "rewriting history … from 3mio to 200k commits (everything squashed) which caused significant slowdown", meaning the imported history caused the slowdown and the squash was the fix. It also explains the merge-commit cache (taste-tester), built "after GitHub's API stopped providing them reliably". Open: who did the squash and when, whether it happened as part of the move to GHEC-DR, and what it changed in numbers.

## The history rewrite and the backend monorepo's move to GHEC-DR — 2026-12-14

Source: Niko, after Claude's summary of the support issue above.

- "I built a tool that rewrote the git history. this was then used to create a fresh repo (git only, no github metadata) that we pushed to ghec-dr. so the rewrite+ghec-dr migration was done at the same time. I built the spec for the tool and most of the implementation, the rest of the team tested it extensively and did the actual migration/runbook/coordination etc."
- What it fixed: "merge time, local git operations super slow, git maintenance slow (also a concern on the github server side) etc. etc." No figures.
- This confirms Claude's reading above: the imported history caused the slowdown and the squash was the fix. The date of the move is not recorded.
- The data monorepo did not move; it started on GHEC-DR (see "Monorepos on Buildkite"). The resume bullet therefore names only the backend monorepo.
- Not answered: whether the figure of about 58,000 commits in three days may be published. It is not in the draft. The secondary rate limits are still unexplained and not in the draft.
