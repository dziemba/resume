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
