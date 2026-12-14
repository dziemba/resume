# Review of the first draft

Claude's assessment of `resume.md` (the long first draft) from the point of view of a recruiter and a hiring manager, 2026-12-14. These are opinions, not facts from Niko. The facts needed to fix the gaps are listed in `open-questions.md`.

## Strengths

- Trajectory and tenure: five years at SoundCloud, five at Spotify, staff level at both, no short stints.
- Concrete scale: 30,000 cores, 17,000 builds a day, 2,000 repositories, 500 requests per second.
- Strategy through to delivery: wrote the strategy, ran the evaluation, built the compiler, led the migration. Shows a staff engineer who still builds.
- Skills in demand: Bazel, remote build execution and Buildkite at this scale are rare, and the agent-directed work comes with a verification story.

## What a hiring manager would flag

1. No outcomes. Almost nothing says what improved (speed, reliability, cost). The only result figure, "3 to 5 minutes for small changes", has no before.
2. Thin evidence of leading people. Only "with many engineers contributing" and the 1:1 line. Niko has since said he dislikes hand-holding, so the 1:1 line should go; the migration is the leadership evidence and needs numbers (engineers, teams).
3. Three of five headline items are unfinished: the migration is half done, the GitHub move is in progress, gravy has not shipped. Finished work (monorepo CI, RBE in production, no long-lived keys, the proxy) should be prominent.
4. "About half of 2,000 repositories" may undersell the migration. If the monorepos carry most builds, the share of builds or engineers is the better figure.
5. Narrow specialization. Eight years of CI and developer tooling is ideal for platform roles; for other roles the relevant hooks (sub-millisecond ad server, anti-abuse, C++) sit at the bottom.
6. No visible growth. Same title since 2020, and grouping by area hides how his scope grew.
7. The AI lines cut both ways. Some readers will be impressed, some sceptical, and a sharp one will probe how hands-on his coding still is. A matter for interview preparation.

## What a recruiter would miss

- A LinkedIn link. Add one once Niko has updated the profile.
- Plain-language value near the top, such as who and how many people the systems serve.
- Skimmability: three pages, several four-sentence bullets.
- Weak SoundCloud lines, for example "Coordinated technical changes across the engineering organization".
- The education line has no degree and its dates match Sykus exactly. Niko should have his answer ready.

## Resolved since the review

- "Why leave now?": he is moving to Amsterdam (see `preferences.md`).
- The proxy bullet now mentions what its request data is used for.
- Second review, 2026-12-14 (details in `spotify.md` and the other topic files). Now in the draft: why the CI migration happened, the team of six and the pull-request rollout, a before figure for remote execution (more than 20 minutes), two concrete uses of the proxy's data, about 3,000 engineers and 27,000 repositories near the top, years on the Spotify sub-sections, the LinkedIn link. Removed: the 1:1 line, "about half of 2,000 repositories", two vague SoundCloud bullets, and the claim that he created SoundCloud's CI system.
- Points above that stay true: no measured before-and-after for the CI migration, no cost saving to claim, and the draft is still more than three pages.
- First cut, 2026-12-14: the draft went from 1,589 to about 1,200 words (see `open-questions.md` for what was removed). Still above the two-page target of 900 to 1,000 words.
