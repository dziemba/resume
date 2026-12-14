# What I did at Spotify: follow-ups

Dec 14, 2026 · Niko Dziemba

These items came up while I researched the main "What I did at Spotify" doc but are not in it yet. Some sources were never checked at all.

## Work found but not in the main doc

The biggest gaps are the second monorepo on Buildkite and the work as GitHub's technical contact during the migration. "Confidence" means how sure I am of your role and of what the work was: high means a doc or PRs show it directly, low means I only saw a title or a repository name.

| Item | When | Evidence | Confidence |
| --- | --- | --- | --- |
| Data monorepo (`spotify/data`) onto Buildkite: queues and service accounts | Feb 2026 | PRs in `buildkite/long-k8s` | High that you did it. Scope of the migration unknown |
| dci2bk: translating the client CI language (DCI) to Buildkite, likely for the client monorepos | 2025 to 2026 | 21 PRs in `buildkite/dci2bk` | Low. What it does is inferred from the name |
| Buildkite platform features: autoscaler, agent priority, GPU pools, artifact retention, queue metrics | Nov 2024 to 2026 | 128 PRs in `long-k8s`, 126 in `k8s-infra`, 46 in `monitoring` | High. The main doc only says "built the agent infrastructure" |
| GitHub load and restore benchmarks, load-test tooling demo with GitHub, GHES disk-space incident review, recurring GitHub/Spotify migration syncs | May to Sep 2026 | Drive docs and meeting notes you own | Medium. Suggests you were a main technical contact with GitHub; your exact role is not stated |
| Monorepo History Workstream: archiving polyrepo history on import into monorepos (services-pilot has 3 million commits) | Aug 2026 | Drive doc you own, no author line; owners named are Tibebe, Dennis and Johan | Low for your role |
| PR-view UI proof of concept, likely tied to the Spotify-owned Pull Requests direction | 2026 | 27 PRs in `nikod/pr-view-poc-test-repo`; local checkouts `pr-ui-poc` and `gh-pr-view-poc` | Medium |
| SQL Injection Detection deck | Mar 2025 | Drive file title only | Low. Content not read |
| "Approved programming languages ADR" | 2023 or 2024 | Groove epic, Done, owned by you | Medium. Epic has no dates |
| Tingle V2 hackweek proof of concept (tv2poc): Tekton Pipelines, container signing, integration-test practices, presented to the team | 2023 | Your achievements doc | High |
| Cloud Spanner evaluation as a high-availability database for Tingle V2 | Nov 2023 | Slack, #database-users | Medium |
| Governator database slowness investigation | Jun 2024 | Drive doc "Governator DB slowness June 2024" | Medium. Content not read |
| Memory and goroutine leak fixes in `tingle/ale` | 2022 to 2026 | PR titles | Medium. Suggests you wrote Go, which the skills table leaves out |
| Automatic merge-strategy selection in gutter-ng | May 2022 | PR titles | Medium |
| Custom Tekton GKE clusters for Pipedream | Mar 2024 | Slack, #melmac and #declarative-infra | Medium |
| Service identity from GitHub clients, toward service-auth enforcement in the GitHub proxy | Dec 2026 | backend PR #64873 | Medium. In progress |
| Monorepo stewards forum: goal to be a founding member | 2026 | Development plan notes | Low. Not confirmed it happened |

## Sources not yet checked

The incident history and the feedback docs probably hold the most missing wins. Each check below only reads data.

| Source | What it could add | How to check |
| --- | --- | --- |
| Incidents | Incidents you led or resolved. So far only the 2026-05-28 the-pass outage and a 2024 build-identity incident are known | Search the incident tool for incidents with you as commander or responder |
| Slides decks and Sheets in your Drive | Talks and presentations, plus data behind the numbers | Drive search on files you own, type presentation and spreadsheet |
| Docs you co-wrote but don't own | The Tingle V2 product vision (with Soheil Nasirian and David Rubin), team RFCs, Annelle de Jager's Buildkite architecture doc | Drive search on docs shared with you, checked against each doc's edit history |
| Your feedback docs, 2022 to 2026 | Wins named by peers and managers that you would not list yourself | Read the Fall 2022, 2023H1, Jan 2024, Jan 2025 and Jan 2026 feedback docs |
| github.com account `dziemba` | Open source work beyond fabric8 kubernetes-client #4989 | `gh` search for your PRs on github.com |
| Slack recognition | Kudos and shoutouts. The first search sampled about 20 messages per period and found none | Slack search for messages that mention you with words like thanks, kudos or shoutout |
| About 52 PRs from 2026 | Missing from the PR counts and the PR review | `gh` search split by month to get past the 300-result limit |
