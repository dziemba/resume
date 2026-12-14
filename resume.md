# Niko Dziemba

Staff Engineer, developer infrastructure

Berlin, Germany (relocating to Amsterdam in 2027) · EU citizen · niko@dziemba.com · [linkedin.com/in/niko-dziemba](https://www.linkedin.com/in/niko-dziemba/)

## Summary

Staff engineer working on developer infrastructure: continuous integration, build systems and version control. At Spotify, where these systems serve about 3,000 engineers, I set the technical direction for CI and led its migration to Buildkite, built the CI and remote build setup for the Bazel monorepos, and built the proxy that all of Spotify's GitHub traffic runs through. Before that I spent five years at SoundCloud on anti-abuse systems and engineering productivity. I usually write the strategy or RFC and then build the core of the system myself.

## Experience

### Spotify — Staff Engineer

Berlin · Jan 2022 – present

Part of the Platform organization, with a cross-team scope covering CI, build systems and version control for about 3,000 engineers and 27,000 repositories.

**CI migration to Buildkite, 2023 – present**

Spotify ran two CI systems, one of them built in-house on top of Jenkins with its own job orchestration. Maintaining both was a lot of effort, and building our own CI system was not worth it, so we consolidated on Buildkite. Buildkite handles the orchestration, and we still host all agents and infrastructure ourselves.

- Wrote the 2023 technical strategy for Spotify's CI platform and led the three-month evaluation of Buildkite that settled the build-or-buy decision.
- Led the migration from the in-house system to Buildkite on Kubernetes, in a CI team of six engineers. The monorepos had priority, because the legacy system could not handle their size. The remaining repositories work fine on the legacy systems for now and are planned to move in 2027.
- Designed and built the compiler that translates existing build definitions into Buildkite pipelines. Switching is usually a one-line change and can be reverted, and most pipelines worked without further changes. We opened the pull requests ourselves, so the owning teams only had to approve and merge them.
- Built much of the Buildkite agent platform on Kubernetes, including autoscaling, agent priority, GPU pools, artifact retention and queue metrics. The legacy system gave each pipeline a single agent. Steps now run in parallel on amd64 and ARM machines of different sizes. The platform runs about 17,000 builds a day on three clusters with 30,000 cores and 90 TiB of memory.

**Monorepo CI and remote build execution, 2024 – 2026**

- Designed and built CI for the Bazel backend monorepo, which now has about 3,000 components. After measuring that short-lived Kubernetes pods could not keep Bazel warm, moved to long-lived Buildkite agents with persistent Bazel servers and local SSD caches. All monorepo builds left the legacy system in January 2025, and the data monorepo later started directly on the same setup.
- Wrote the RFC for remote build execution and delivered it. The monorepo team had set up a proof-of-concept BuildBuddy cluster by hand, and I built the production version: self-hosted executors on GKE, after a comparison at list prices put a managed service at 2 to 10 times the cost. It runs for the backend and data monorepos on 14,000 cores and 50 TiB of memory. Before it, the Bazel build alone took more than 20 minutes on a single agent. Builds for small changes now take 3 to 5 minutes.

**GitHub platform, 2023 – present**

- Designed and built, mostly alone, the Envoy proxy that all of Spotify's GitHub traffic passes through, both to GitHub Enterprise Server and to GitHub Enterprise Cloud with data residency, which Spotify is moving to. It handles about 500 requests per second from about 3,000 people and several hundred integrations, including third-party services. It attributes every API request to its caller and can rewrite expensive requests, neither of which the cloud product offers. The request data shows what each integration does, which ones exceed rate limits, and which GitHub endpoints are slow or time out. It made it easy to find and block an app that polled the pull request API every second, and it shows who clones the monorepo in full instead of using the tooling that seeds clones from cached tarballs. The filters are written in Rust.
- Moved developer tooling and services owned by other teams onto the proxy, and worked with GitHub's Expert Services engineer on the hardest technical parts of the move to GitHub Enterprise Cloud. GitHub added an `api_host` setting to its `gh` CLI after I pushed for it. The team has moved about 600 repositories so far, including the backend and data monorepos.
- Wrote the RFC for Spotify-owned pull requests, since accepted, which moves pull request data and workflows off GitHub's rate-limited API, and then proved it with a proof of concept: a GitHub-compatible REST and GraphQL API served from Spotify's own datastore, so integrations can move by changing a base URL. Built it within a week by directing AI coding agents against a target they could verify, since every response can be compared with GitHub's own. It held 10 times production load on both Postgres and Bigtable, and GitHub's merge queue merged a pull request approved only through the new system. I am now building the production version with half of the team.
- Created a pull-through cache for git and LFS that also computes merge commits for pull requests, after GitHub's API stopped providing them reliably. It runs as a production service and seeds its clones from the git tarball cache for the build agents, which I also wrote.
- Built backup and restore for GitHub Enterprise Server to cloud storage, with monitoring and a recovery plan. Found a bug in GitHub's backup tooling that made restores repeat work, patched it and reported it to GitHub.

**Build security, 2023 – 2024**

- Designed and built most of the system that removed long-lived service account keys from CI. Builds in thousands of repositories now receive short-lived credentials, and no long-lived keys remain.

**Direction**

- Wrote about 50 RFCs, design documents and strategy documents that set the direction for CI and version control.

### SoundCloud — Staff Engineer, Backend Engineering Productivity

Berlin · Oct 2020 – Jan 2022

- Ran the self-hosted CI system with my team: a GoCD server with self-managed agents on AWS and GCP, with about 500 pipelines used by about 150 engineers. We made its configuration fully declarative and improved the agent automation.
- Designed, built and maintained internal Scala and Java libraries used by hundreds of services, covering HTTP and Protobuf RPC, DNS-based load balancing and monitoring adapters.
- Wrote guidelines and runbooks and built automated reporting to find and reduce tech debt across all engineering teams.

### SoundCloud — Senior Software Engineer, Backend Engineering Productivity

Berlin · Jul 2018 – Sep 2020

- Improved the performance of critical JVM backend services through profiling, load testing, A/B testing and GC tuning.
- Built tooling that applied a change across hundreds of git repositories and opened the pull requests automatically. It was used for dependency upgrades and other mechanical changes.
- Maintained core platform backend services in Scala, Java, Go and Ruby.
- Improved the in-house engineering CLI, written in Go, to simplify local development and deployments.
- Created and maintained Docker base images for production and development.

### SoundCloud — Senior Software Engineer, Anti-Abuse

Berlin · Feb 2017 – Jun 2018

- Designed, built and maintained real-time systems that fight spam and fraud across the platform.
- Implemented protections against account takeover, such as logins with stolen credentials and brute-force attacks.
- Worked with data scientists to bring machine learning models into production, using Spark.

### ad2games — Senior Software Engineer, Backend

Berlin · Aug 2014 – Jan 2017

A small ad-tech startup that ran web advertising for computer games.

- Built, mostly on my own, a real-time ad server in Go that handled thousands of requests per second with sub-millisecond latencies. It kept everything in memory and used simple machine learning models to decide which ad to serve.
- Contributed to internal backend systems in Go and Ruby.

### Sykus GbR — Co-Founder and Lead Engineer

Hannover · Jun 2011 – Jul 2014

- Co-founded a small company with a friend while at university. We built and sold a complete system for school computers: Linux machines provisioned automatically over network boot, central file storage for students, filtered web access, and classroom controls for teachers such as locking screens. I built the technology and my co-founder ran the business.

## Personal projects

### Xhive

2024 – present

- A groove box for the iPad that I make techno with: a step sequencer driving its own synthesizers and effects, written in C++23 on CoreAudio and Metal, with real-time audio inside the iPad's CPU budget.
- Includes custom firmware for two hardware MIDI controllers.
- I have finished tracks with it and recorded a one-hour set.

### endil

2020 – 2021

- A small statically typed programming language and its compiler, written in Scala: lexer, parser, type checker, generics through specialization, and its own intermediate representation. It compiles to native code through LLVM, and its programs run bare-metal on a Raspberry Pi.

## Education

University of Hannover, Computer Science, 2011 – 2014

## Skills

- **Languages:** Java, Go, C++; earlier Scala and Ruby
- **CI and build:** Bazel, Buildkite, BuildBuddy remote execution, Docker
- **Infrastructure:** Kubernetes and GKE, Google Cloud, AWS, Linux, Envoy
- **Data:** Postgres, Bigtable, BigQuery, Pub/Sub
- **Version control:** GitHub Enterprise Server and Cloud, GitHub REST and GraphQL APIs, git and LFS protocols

## Languages

German (native), English (near-native)
