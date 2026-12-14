# Open questions

Most collection questions are answered. What is left is either optional or a decision for the writing phase.

## First draft: claims that rest on the dump files

These statements in `resume.md` come from `spotify-dump.md` or its companion files and have not been confirmed by Niko in his own words. Confirm or correct each.

- He wrote the 2023 technical strategy for the CI platform.
- He led the three-month Buildkite evaluation, and it settled the build-or-buy decision.
- The legacy CI system is Jenkins-based.
- He designed and built the build-definition-to-Buildkite compiler; teams switch with a one-line change and can switch back.
- Monorepo CI design: he measured that short-lived Kubernetes pods could not keep Bazel warm, then built long-lived agents with persistent Bazel servers and local SSD caches. All monorepo builds left the legacy system in January 2025.
- RBE replaced a hand-built cluster, and he wrote the RFC.
- The proxy attributes every API request to its caller and can rewrite expensive requests, and GitHub's cloud product offers neither.
- He moved tooling and services owned by other teams onto the proxy.
- Gravy was built "within a week" (the gravy file shows commits from 2026-12-04 to 2026-12-07) and held 10x production load on Postgres and Bigtable.
- The pull-through cache runs as a production service.
- Backup and restore: he built it, with monitoring and a recovery plan, and found, patched and reported the backup-utils bug.
- "About 50 RFCs, design documents and strategy documents."

Choices Claude made in the draft, for Niko to confirm or change:

- Spotify start shown as Jan 2022 (he joined on 31 January; LinkedIn says Feb 2022).
- One Spotify entry grouped by area, with no team names and no internal codenames.
- Left out: Helios removal, the GitLab evaluation, the security working groups and container signing, the 2022-2023 reliability work, the smaller 2026 services, PR counts.
- Scale figures included (cores, memory, builds per day, requests per second, repository counts). These are non-public; Niko to confirm they can appear.
- A summary paragraph and a skills section, both short.
- endil added as a one-line personal project, written only from what the repository shows. See `endil.md` for what Niko still needs to confirm.

## To decide when writing

- Spotify dates: Niko joined on 31 January 2022, LinkedIn shows Feb 2022. Pick one and keep LinkedIn consistent.
- Spotify teams: mention Pipedream and HotSauce at all? Claude recommends a single entry described by area, with the cross-team scope stated.
- Skills section: Claude recommends one short line of languages (Java, Go, C++, Rust; Scala and Ruby from earlier jobs) and one of technologies, no keyword list. Niko has not gone through the dump's technology table item by item.
- Mentoring: one modest line or none. Niko described regular, informal 1:1s with 2-3 engineers at a time, varying over time.
- "About 50 RFCs, design docs and strategy docs": Niko left this to Claude. Claude recommends using it once, since written direction is a better measure of staff-level work than PR counts. The figure comes from the dump, so confirm with Niko that it feels right before it is used.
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
