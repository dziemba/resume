# Niko Dziemba

Staff Engineer, developer infrastructure

Berlin, Germany (relocating to Amsterdam in 2027) · EU citizen · [niko@dziemba.com](mailto:niko@dziemba.com) · [linkedin.com/in/niko-dziemba](https://www.linkedin.com/in/niko-dziemba/)

## Summary

Staff engineer working on developer infrastructure: continuous integration, build systems and version control. At Spotify I set the technical direction for CI and led its migration to Buildkite, built CI and remote build execution for the Bazel monorepos, and built the proxy that all of Spotify's GitHub traffic runs through. I usually write the strategy or RFC, build the core of the system, and make it cheap for other teams to adopt.

## Experience

### Spotify — Staff Engineer

Berlin · Jan 2022 – present

Part of the Platform organization, with a cross-team scope covering CI, build systems and version control for about 3,000 engineers.

**CI migration to Buildkite**

- Wrote the 2023 technical strategy for the CI platform and recommended buying Buildkite over building a second version of the in-house, Jenkins-based system. Led the three-month evaluation that settled it, then led the migration to Buildkite on Kubernetes in a CI team of six. The monorepos went first, because the legacy system could not handle their size. All of them now run on Buildkite, and they hold about 80% of backend work, 70% of data work and all client work. The long tail of smaller repositories follows in 2027.
- Designed and built the compiler, in Java, that translates existing build definitions into Buildkite pipelines. Switching is usually a one-line change, and we opened the pull requests ourselves, so the owning teams only had to approve.
- Built much of the Buildkite agent platform on Kubernetes, including autoscaling, agent priority and GPU pools. It runs about 17,000 builds a day on three clusters with 30,000 cores and 90 TiB of memory.

**Monorepo CI and remote build execution**

- Designed and built CI for the Bazel backend monorepo, which now has about 3,000 components. The legacy system ran each build on a single machine and could not keep Bazel's state between runs, so builds were slow and flaky. Moved to long-lived Buildkite agents with persistent Bazel servers and local SSD caches. All monorepo builds left the legacy system in January 2025, and the data monorepo later started on the same setup.
- Builds used to take more than 20 minutes for the Bazel build step alone. With remote build execution, builds for small changes now take 3 to 5 minutes, tests included. Recommended self-hosting it, after a comparison at list prices put a managed service at 2 to 10 times the cost. Wrote the RFC and turned the monorepo team's BuildBuddy proof of concept into the production setup on GKE, with 14,000 cores and 50 TiB of memory.

**GitHub platform**

- Designed and built the Envoy proxy that all of Spotify's GitHub traffic passes through, with filters written in Rust: about 500 requests per second from about 3,000 people and several hundred integrations. It attributes every API request to its caller, which GitHub Enterprise Cloud does not offer. That made it easy to find and block an app that polled the pull request API every second. It has carried all traffic since May 2026 without an outage: changes go out in stages, behind thousands of automated tests.
- Moved more than 100 integrations owned by other teams onto the proxy. Most came for free through the GitHub client library my team owns; for the rest I wrote the documentation and opened the pull requests. Got GitHub to add an `api_host` setting to its `gh` CLI, so that people use it as normal while every API request goes through the proxy.
- Tracked down, with GitHub's Expert Services engineer, why merges in the backend monorepo were overloading GitHub: components had been imported with their full history. Specified and mostly built the tool that rewrote that history from 3 million commits to 200,000. The team used it to move the monorepo to GitHub Enterprise Cloud as a fresh repository, which fixed the slow merges and slow local git operations.
- Proposed Spotify-owned pull requests, which move pull request data and workflows off GitHub's rate-limited API. The RFC is accepted. Proved it with a GitHub-compatible REST and GraphQL API served from Spotify's own datastore, built within a week by directing AI coding agents against a target they could verify: GitHub's own responses. It held 10 times production load, and I now lead the production build with three engineers.
- Wrote two git caches in Java: a pull-through cache for git and LFS that also computes merge commits for pull requests, after GitHub's API stopped providing them reliably, and the tarball cache that CI agents start from. A full clone of a large monorepo takes 20 minutes. Fetching and unpacking the tarball takes one.

**Build security**

- Designed and built most of the system that removed long-lived service account keys from CI. Builds in thousands of repositories now receive short-lived credentials, and no long-lived keys remain.

### SoundCloud — Senior Software Engineer, then Staff Engineer

Berlin · Feb 2017 – Jan 2022 · promoted to Staff Engineer in Oct 2020

**Backend Engineering Productivity, from Jul 2018**

- Ran the self-hosted CI system in a team of four: a GoCD server with self-managed agents on AWS and GCP, with about 500 pipelines used by about 150 engineers. We made its configuration fully declarative.
- One of several authors of the internal Scala and Java libraries used by hundreds of services, covering HTTP and Protobuf RPC, DNS-based load balancing and monitoring adapters.
- Improved the performance of critical JVM backend services through profiling, load testing, A/B testing and GC tuning.
- Built tooling that applied a change across hundreds of git repositories and opened the pull requests automatically, used for dependency upgrades and other mechanical changes.

**Anti-Abuse, until Jun 2018**

- Designed, built and maintained real-time systems in Scala that fight spam and fraud in signups, messages and comments.
- Implemented protections against account takeover, such as logins with stolen credentials and brute-force attacks.
- Worked with data scientists to bring machine learning models into production, using Spark.

### ad2games — Senior Software Engineer, Backend

Berlin · Aug 2014 – Jan 2017

- Built, mostly on my own, a real-time ad server in Go for a small ad-tech startup. It handled thousands of requests per second with sub-millisecond latencies, kept everything in memory and used simple machine learning models to decide which ad to serve.

### Sykus GbR — Co-Founder and Lead Engineer

Hannover · Jun 2011 – Jul 2014

- Co-founded a small company while at university and built its product: an automatically provisioned Linux system for school computers.

## Personal projects

- **Xhive, 2024 – present:** a groove box for the iPad that I make techno with, written in C++23 on CoreAudio and Metal.
- **endil, 2020 – 2021:** a small statically typed programming language and compiler, written in Scala, that compiles to native code through LLVM and runs bare-metal on a Raspberry Pi.

## Education

University of Hannover, Computer Science, 2011 – 2014

## Skills

- **Programming:** Java, Go, C++; earlier Scala and Ruby
- **CI and build:** Bazel, Buildkite, BuildBuddy remote execution, Docker
- **Infrastructure:** Kubernetes and GKE, Google Cloud, AWS, Linux, Envoy
- **Data:** Postgres, Bigtable, BigQuery, Pub/Sub
- **Version control:** GitHub Enterprise Server and Cloud, git and LFS
- **Languages:** German (native), English (near-native)
