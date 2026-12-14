# What I did at Spotify

Dec 14, 2026 · Niko Dziemba

## Summary

Staff Engineer at Spotify, Platform organization, based in Germany. Joined in late January 2022. I have spent the whole time on developer infrastructure: continuous integration (CI), build systems and version control. My teams were Pipedream (CI platform) and then HotSauce (CI, version control and code review).

Over five years I moved from operating Spotify's legacy CI system, Tingle, to setting the technical direction for what replaced it. I wrote the RFCs and built the systems that moved Spotify's CI from Jenkins-based Tingle to Buildkite on Kubernetes, and that gave the Bazel backend monorepo its CI and remote build execution. Since 2026 I have also led security and migration work on the GitHub platform, including the-pass, the proxy that inspects GitHub traffic during the move to GitHub Enterprise Cloud.

Output across the tenure: about 2,550 pull requests on Spotify's GitHub Enterprise and about 50 RFCs, design docs and strategy docs.

## Timeline

Each year moved one level up: from operating CI, to choosing its replacement, to building it, to securing the code platform underneath it.

| Year | Team | Focus | PRs (GHE) |
| --- | --- | --- | --- |
| 2026 | HotSauce | GitHub Enterprise Cloud migration, the-pass proxy, VCS traffic limits, Garnish/Spritz, monorepo merge-to-deploy | 638 (to Dec 11) |
| 2025 | Pipedream | Backend monorepo CI on Buildkite, Bazel remote build execution (RBE) on Kubernetes, ARM builds | 778 |
| 2024 | Pipedream | Buildkite evaluation and MVP, Tingle-to-Buildkite translation (t2bk), build identity without long-lived credentials | 351 |
| 2023 | Pipedream | Tingle V2 strategy, Helios removal, GHE backup and restore, container signing, credential impersonation experiment | 347 |
| 2022 | Pipedream | Onboarding on Tingle CI, tech-health ADRs, alerting, VCS trial (GitHub Enterprise Server alternatives) | 432 |

## Accomplishments

### Moving Spotify's CI from Tingle to Buildkite (2023 to 2026)

- Wrote the Tingle Tech Strategy 2023 and the CI tech roadmap, and co-wrote the Tingle V2 product vision. Leadership finalized the strategy in April 2023. The roadmap set a design target of 100x the current load.
- Led the 3-month technical evaluation of Buildkite for the CI build-vs-buy decision (with Annelle de Jager). We ran the full Java backend golden path on Buildkite: integration tests, deploys, docs and build identity. The executive summary found no blockers and predicted that 99+% of Tingle pipelines could move to Kubernetes.
- Designed and built t2bk, the compiler that turns existing Tingle build definitions into Buildkite pipelines. Teams onboard by adding one line to their build config and can still revert to Tingle. I opened the PRs that moved CI for 31 repositories to Buildkite, and review builds for 18. Tingle tasks become parallel Buildkite steps.
- Built the Buildkite agent infrastructure on Kubernetes (k8s-infra, kite-builder, monitoring), and later ran the Tingle-to-Buildkite migration at scale.
- Removed Helios, the end-of-life host platform under Tingle's build agents, in 2 weeks against a planned month-long KR. I led both the options analysis and the implementation.

### CI and remote builds for the Bazel backend monorepo (2024 to 2026)

- Showed with measurements that ephemeral Kubernetes pods cannot give Bazel a warm server and a large disk cache. A 50 GB snapshot took about 3 minutes to restore, and overlay filesystems ran at least 3x slower. Wrote the replacement design, "RFC: Backend Monorepo on Buildkite" (accepted November 2024).
- Built that design: long-lived Buildkite agents on several Kubernetes clusters, with local SSD caches, a persistent Bazel server, warmup builds and Docker-in-Docker. All monorepo builds moved off Tingle in January 2025.
- Wrote and delivered "RFC: RBE for Backend Monorepo" (accepted June 2025). It replaced a hand-built remote build execution cluster with self-hosted BuildBuddy executors on GKE in three pools, including integration tests with Docker. In the proof of concept, a full build and test of the monorepo ran in under 4 minutes on about 100 workers, and CI-caused flakiness disappeared. Managed RBE would have cost an estimated 2x to 10x more.
- Proposed removing target-determinator, which cost 2 to 3 minutes per build and was heading for 6+ minutes. A cached full test run took 30 seconds instead, about 10x faster.
- The monorepo grew to over 1,300 components by November 2025. A single CI build can use thousands of cores, and review builds are usually faster and more reliable than the polyrepo Tingle builds they replaced. I wrote the engineering blog post about it.
- Delivered ARM builds for the P1 Monorepos bet.

### GitHub platform: operations, migration and security (2022 to 2026)

- Led a 3-person, 3-month working group on alternatives to GitHub Enterprise Server. Recommended GitLab as viable, analysed migration paths, and presented the result to Platform leadership (Platinum Leads).
- Built GHE backup and restore to GCS and S3, with metrics, alerts and a recovery plan, and costed the retention options. Found a bug in GitHub's backup-utils, where a restore ran the same rsync three times. My patch made restores about 25% faster. Upgrading rsync for zstd compression cut a full Spotify restore from 149 to 108 minutes. I shared the findings with GitHub.
- Designed and own the-pass, the Envoy proxy in front of GitHub for the move to GitHub Enterprise Cloud with data residency ("Proxima"). The RFC was accepted. The proxy logs every API request with the caller's identity, and it can rewrite expensive requests. GitHub's cloud does not provide either. I moved it to production on GKE ahead of the June 2026 go/no-go. When a load balancer failure took it down on 2026-05-28, I rolled back, fixed it and restored traffic.
- Wrote the RFCs that bring gh CLI, git and LFS traffic under the-pass inspection (7-step rollout, proof of concept validated). Another accepted RFC blocks on-the-fly repository archive downloads, one of the most expensive operations on GHES, with a temporary allowlist for 9 automation accounts.
- Champion for VCS API traffic limits for AI agents and humans in the 2027 plan. The plan assumes up to 5x traffic growth within 6 months and has the-pass capturing 100% of internal integration traffic.
- Wrote "RFC: Spotify-owned Pull Requests", a 4-phase direction that moves pull request data and workflows off GitHub's rate-limited API. Designed Spritz, a multi-tenant rebuild of the Garnish GitHub-state service that heals its own data within 24 hours and was tested at 10x Spotify scale.

### Build security and identity (2022 to 2024)

- Represented CI in Platform's supply chain security working group and the production deployment security working group. Led the Tingle container signing KR.
- Wrote "RFC: TBI Without Long-Lived Credentials" (accepted). It replaces per-repository service account keys, many of them several years old, with short-lived tokens from a fake GCE metadata server in each pipeline. I prototyped it and ran experiments on production pipelines.
- Wrote "RFC: TBI Without Declarative-Infra" (accepted). It gave Pipedream full ownership of build identities after two incidents caused by split ownership.
- Supported Internal Audit's review of GitHub Enterprise.

### Reliability and code quality on Tingle (2022 to 2023)

- Wrote my first RFC at Spotify, which removed Tingle's tip merge. Wrote and implemented a series of ADRs (immutable head builds, non-blocking table locks, low-priority master builds, PubSub usage), and the team adopted the ADR format.
- Proposed and led the "Improve Alerting" KR: fixed broken alerts, fixed log levels and reduced pager fatigue. Reviewed the on-call process after on-call exhaustion.
- Upgraded the build agents to support multi-arch Docker builds, which made builds and tests much faster on M1 Macs.
- Rewrote and owned apollo-pubsub-module, including emulator-based integration tests, and released it for company-wide use.

### Services and migrations shipped without an RFC (from PR history)

- **GitHub Enterprise Cloud cutover across the fleet (Jun to Nov 2026).** About 63 PRs in about 28 repositories owned by other teams: the developer CLI (`spt tune`), Backstage, edge config, Fleetshift, GenAI agent runtimes and others. They moved GitHub API, git and LFS traffic onto the-pass under one hostname. I added an IP-allowlisted public ingress and wrote the ADRs that block SSH to GitHub Enterprise Cloud. One change made the proxy setup part of every default `spt tune` run on developer machines.
- **github-java-client (Apr to Aug 2026).** Imported Spotify's open source GitHub client library into the backend monorepo and modernized it. Replaced 20 `create()` overloads with a builder (53 files) and migrated every consumer to a new hostname API (129 files). Added owner-based GitHub App authentication with caching, plus rate-limit metrics, dashboards and alerts for all consumers.
- **taste-tester (Jul 2026).** Imported the on-demand merge commit service for CI into the monorepo (about 5,200 lines) and hardened it in 45 PRs. It now runs as a production service at reliability tier 2, with single-flight upstream fetches, bounded concurrency and queue-depth alerts.
- **buildkite-git-cacher (Apr to Sep 2026).** Rewrote the git tarball cache for Buildkite agents as a Java service in the monorepo (about 4,400 lines), with container integration tests for git, git-lfs, ssh, tar and zstd. Added concurrent repository processing and geometric repacking.
- **bk-logs-to-bigquery (Feb 2026).** New service that streams every Buildkite log line into BigQuery, partitioned by day and clustered by pipeline, build and job, so build logs can be queried.
- **Build priority in the CI scheduler (May 2024).** Added 3-stage priority to governator to cut long queue times. Builds started by people always run first, and bot builds on main move up without race conditions.
- **Ownership of the Tingle services (2022 to 2026).** Main contributor to the CI scheduler and template engine (governator 136 PRs, alchemist 130, tingle-jenkins-library 66, linebacker 61), plus about 8 smaller services.
- **Fleet-wide changes.** Rolled out PRs across many repositories: CI notification settings (32 repositories), service levels (15), decommissions (11), multi-arch build settings (21), and per-service user agents for GitHub API calls (6).

### Technical leadership

- Wrote about 50 RFCs, design docs and strategy docs that set the direction for CI and version control at Spotify.
- Mentored a junior engineer weekly. Met regularly with Platform staff engineers. Upstream contribution to fabric8 kubernetes-client ([#4989](https://github.com/fabric8io/kubernetes-client/pull/4989)), so the team could use current Tekton without a fork.
- Planning contributor for Pipedream and HotSauce (Spring Launch 2026, SL2027).

## Draft resume bullets

**Staff Engineer, Spotify** (Jan 2022 to present), Platform, CI and version control infrastructure

- Set the technical direction for Spotify's CI platform: wrote the 2023 CI strategy, led the 3-month Buildkite build-vs-buy evaluation, and designed the compiler that moved existing pipelines to Buildkite with a one-line opt-in.
- Designed and built CI for Spotify's Bazel backend monorepo (1,300+ components): long-lived Buildkite agents on Kubernetes with warm Bazel servers and local SSD caches. All builds moved off the legacy system in January 2025.
- Replaced a hand-built remote build execution cluster with self-hosted BuildBuddy RBE on GKE. A full monorepo build and test ran in under 4 minutes on about 100 workers, where the managed service was estimated at 2x to 10x the cost.
- Proposed replacing target selection with cached full test runs, cutting a 2 to 3 minute step per build to 30 seconds (about 10x).
- Designed and own the-pass, an Envoy proxy in front of GitHub for the migration to GitHub Enterprise Cloud. It adds per-user request attribution, request rewriting and abuse controls that the cloud product lacks. I rolled it out across about 28 client and service repositories.
- Cut GitHub Enterprise restore time from 149 to 108 minutes, and found and patched an upstream backup-utils bug that made restores about 25% slower. Reported both to GitHub.
- Removed long-lived service account keys from CI build identities (some several years old) by designing short-lived, impersonation-based credentials that need no pipeline changes.
- Removed the end-of-life Helios host platform from the CI stack in 2 weeks, half the planned time.
- Built and hardened Java services in the monorepo: an on-demand merge commit service for CI (production, tier 2), a git cache for build agents, a Buildkite-log-to-BigQuery pipeline, and a modernized GitHub client library used by every GitHub integration.
- Led a 3-person working group that evaluated alternatives to GitHub Enterprise Server and presented the recommendation to Platform leadership.
- Wrote about 50 RFCs and design docs and about 2,550 pull requests across 194 repositories. Mentored a junior engineer and contributed upstream to fabric8 kubernetes-client.

## Skills and technologies

| Area | Technologies |
| --- | --- |
| CI and build | Buildkite, Bazel, BuildBuddy RBE, Tekton, Jenkins, Docker (multi-arch, Docker-in-Docker) |
| Infrastructure | Kubernetes and GKE, Google Cloud (Pub/Sub, Datastore, GCS, KMS, IAM and workload identity), AWS S3, Puppet |
| Version control | GitHub Enterprise Server and Cloud, backup-utils, git smart HTTP and LFS, GitHub API rate limits |
| Networking and security | Envoy (including Lua filters), TLS termination, load balancers, short-lived credentials, cosign container signing |
| Languages | Java (main), Lua, YAML and Starlark for build config |
| Practice | RFCs and ADRs, technical strategy, build-vs-buy evaluation, incident response, mentoring |

The languages row comes from repository names and doc content. Check it against your own view, and add Go or TypeScript if they apply.

## Numbers to check and sources

Each number below comes from a doc or PR. Several are proof-of-concept or design-time figures, not measured production results. Check each one before it goes on a resume.

| Claim | Source | What to check |
| --- | --- | --- |
| Full monorepo build and test in under 4 min on about 100 workers | Internal RFC "RBE for Backend Monorepo" (Jun 2025) | Proof-of-concept figure. Is there a production number? |
| Managed RBE 2x to 10x the cost | same RFC | Estimate, not a measured saving |
| Target selection 2 to 3 min down to 30 s | Internal RFC "Removing target-determinator" (Jul 2025) | RFC stayed in Draft. Was it shipped? |
| 1,300+ components, all builds off Tingle since Jan 2025 | Internal draft "Monorepo Pipedream Blog Post" (Nov 2025) | Was the post published? Current component count? |
| 99+% of Tingle pipelines can move to Kubernetes | Internal "Pipedream Buildkite PoC Executive Summary" (May 2024) | Prediction. How many pipelines actually moved? |
| CI for 31 repositories, review builds for 18 | PR history (`buildkite/t2bk` rollout) | Total pipelines on Buildkite today would be a stronger number |
| Restore 149 to 108 min, patch about 25% faster | Internal write-up "GHE backup-utils duplicate repo restore issue" (Jun 2023) | Did GitHub take the patch upstream? |
| Helios removed in 2 weeks against a planned month | Own achievements notes (Oct 2023) | Self-reported |
| the-pass rollout in about 28 repositories | PR history, Jun to Nov 2026 | Count of users or requests behind the proxy would be stronger |
| TBI without long-lived credentials | Internal RFC "TBI Without Long-Lived Credentials" (Sep 2023) | Accepted for 2024H1. Was it fully rolled out? |
| About 2,550 PRs in 194 repositories | Spotify GitHub Enterprise search, 2022-02-01 to 2026-12-11 | About 52 PRs from 2026 were not fetched |

Open questions:

- When did your title become Staff Engineer? Your 2023 self-assessment already describes Staff-level work, but no doc states the promotion date.
- The Tech Doc: BuildKite MVP Architecture lists only Annelle de Jager as author. The draft credits you with the t2bk compiler RFC, not with that architecture.
- I did not open your feedback docs or your github.com account (`dziemba`), and the Slack search sampled about 20 messages per period.

Sources: Google Drive docs you own (113 docs), pull requests on Spotify's GitHub Enterprise, Slack messages, Groove epics and Bandmanager.

## Staff Engineer expectations at Spotify (Role Level 6)

### Impact Expectations: Role Level 6, Multi-Team Outcomes

- Sets the standards, norms, and ways of working that durably change how multiple teams and external partners operate in service of shared priorities.
- Independently solves cross-boundary problems where complexity comes from competing priorities, shared systems, or interdependent ways of working.
- Impact shapes organizational capability, including how teams coordinate and what they can collectively deliver toward Spotify's priorities.

### Engineering Expectations: Role Level 6, Staff Engineer

- **Focus:** Structural Leverage for the Studio.
- **Impact:** Creates a visible "flywheel effect" across the studio. Identifies and solves domain-level technical challenges by architecting systems that enable multiple teams to move faster. Creates structural leverage in two forms: removing bottlenecks that slow delivery (systemic inefficiencies, cross-team coordination costs, tooling gaps) and building foundations that make velocity possible (security guardrails, compliance frameworks, trust boundaries, platform capabilities). Compresses delivery cycles and makes the results visible across the organization.
