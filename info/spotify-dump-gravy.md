# What I did at Spotify: the gravy proof of concept

Dec 14, 2026 · Niko Dziemba

Gravy is a proof of concept for "RFC: Spotify-owned Pull Requests", which I wrote in October 2026. Gravy serves a GitHub-compatible REST and GraphQL API from Spotify's own datastore. Integrations could then move off GitHub's rate-limited API by changing a base URL instead of being rewritten. I ran it in December 2026 as one engineer steering a lead AI coding agent and its subagents. My part was to set the questions and exit criteria, give access, and decide the questions the agents raised. The project log records 148 such decisions.

## Why it exists

- GitHub's limits. A rate-limit report projected that 37 of 126 integrations break a GitHub limit at 10x today's PR volume. 83% of requests are reads, and 48% of reads repeat the same request from the same caller within 5 minutes.
- Tooling. Spotify's own review tools (Xirp, Crane, PR Inbox, MergeMasher) already replace parts of the GitHub PR workflow. They need data that GitHub cannot hold, such as comments that live only at Spotify.

## What it had to prove

| # | Question | Exit criterion |
| --- | --- | --- |
| P1 | Can gravy serve a GitHub-compatible REST and GraphQL API? | At least 99% of sampled requests match GitHub after normalization. `octokit`, `gh` and PyGithub work with only the base URL changed |
| P2 | Which datastore: Decibel on Bigtable, or Cloud SQL Postgres? | One recommendation, backed by the same contract tests, load profile and cost estimate on both |
| P3 | Does it scale to 10x today's traffic? | The 10x read and write mix within latency targets, and a full archive backfill within 24 hours |
| P4 to P6 | Can gravy own entities, such as comments, alongside GitHub's, with IDs that never collide? | Gravy-owned comments served mixed with GitHub's, in GitHub's order, with correct counts and pagination |
| P7 | Can a whole PR be gravy-owned, with GitHub holding only the git data? | `gh` and `octokit` create, review, approve and merge a gravy-owned PR on a test repo |

## What was built

- A Java service in the Bazel backend monorepo, on a branch that is not merged and not deployed: about 85,000 lines in 344 Java files, and 147,000 lines with the parity test data and docs. 250 commits from 2026-12-04 to 2026-12-07.
- It covers pull requests, issue and review comments, reviews and review threads, check runs and suites, commit statuses, and PR search, on both GitHub Enterprise Server and GitHub Enterprise Cloud.
- Three ingestion paths: live webhooks, a replay of the BigQuery webhook archive (back to February 2024), and background scraping of GitHub's API. No client request makes gravy call GitHub for data.
- Two store implementations behind one interface, Decibel on Bigtable and Cloud SQL Postgres, with a shared contract test suite.
- A parity harness. It sends the same request to GitHub and to gravy, normalizes both responses and diffs them, using recorded and live cases.
- A GitHub client with named request budgets, hard caps, and a write guard that blocks writes to any repository except the test repository.
- Gravy-owned reviews, approvals and comments. A required `gravy/approval` check run tells GitHub that a PR is approved.

## Results

- **Go/no-go passed (2026-12-04).** GitHub's merge queue on GHES merged a PR whose only required check was gravy's `gravy/approval` check run. The queue merged 63 seconds after the PR entered it.
- **10x load holds on both stores** on production-sized data (November 2026), with no shed requests: 360 requests and 106 webhooks a second. Postgres ran on 8 vCPUs at 20% CPU with every read route at p99 60 ms or less. Decibel ran on 3 Bigtable nodes, the hottest at 40 to 49%. Before the agents profiled and fixed the hotspots, Decibel answered only 50 of 360 requests a second.
- **Cost.** Postgres costs about a third of Bigtable at the 10x size. At 100x, estimates put Postgres at about $135 a day and Bigtable at about $490 to $645 a day.
- **What breaks first.** At 100x, one hot repository row breaks on both stores before capacity does. Postgres caps one row at 180 to 205 writes a second. Coalescing repository writes holds at 100x on both stores.
- **History import, measured.** 12 months of webhooks for three monorepos (78.7 million webhooks, 51.3 million entities) loaded in 95 minutes on Postgres and about 3 hours on Bigtable. The estimate for both hosts over 12 months: 6.3 hours on Postgres, 12.5 hours on Bigtable. Both fit the 24-hour backfill bound.
- **Where GitHub's limits actually bite.** Of 108,392 throttled REST requests on GHEC in 7 days, 67% were file-contents reads and 0.06% were reviews and comments. Content writes are the risk as volume grows: one bot account peaked at 217 of its 500-an-hour limit, so it breaks at about 2.3x today's volume.
- **Recommended first deliverable.** Gravy owns bot reviews, review comments, thread resolution and PR comments, and people keep approving on GitHub. Four GitHub-side readers of approvals, plus a guardrail service on GHES, would miss approvals made only in gravy.
- **Datastore.** The PoC kept both stores and made no final pick, at my request. The trade-offs and the remaining hot-row fixes are written up for that decision.

## Draft resume bullet

- Led a proof of concept for moving Spotify's pull request data off GitHub: a GitHub-compatible REST and GraphQL API over Spotify's own store, built by directing AI coding agents. Proved GitHub's merge queue accepts approvals from the new system, showed 10x production load on both Postgres and Bigtable, and measured cost and limits at 100x.

## Numbers to check

- The 85,000 lines and 250 commits came from AI agents working under my direction. Say so wherever the numbers could be read as hand-written code.
- The 100x numbers are estimates from targeted benchmarks. Full load tests were ruled out as too expensive.
- Cloud prices in the cost figures are list prices that the PoC did not confirm.
- Whether P1 (99% parity) and P7 (a fully gravy-owned PR) met their exit criteria is not stated in the parts of the docs I read.
