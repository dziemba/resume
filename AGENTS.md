# Resume

This repo exists to produce Niko's resume. The work is done by Claude, with Niko supplying the facts and making the calls.

## What matters

The goal is a resume that is accurate and reads like a person wrote it. Speed does not matter here. A slow, correct resume beats a fast one with a guessed date or an inflated claim.

## This repo is private

This repo is private and will never be shared. The only thing anyone else will ever see is the finished resume (eventually a PDF).

- It is fine to keep non-public information here: internal project names, raw work dumps, personal details, candid notes.
- Do not push, publish or share the repo or any file in it.
- The resume is the one shared artifact, so check with Niko before non-public information from `info/` goes into it.

## Current phase: writing

Niko declared collection done on 2026-12-14 and asked for the first draft. The resume lives in `resume.md`, written from the material in `info/`. The draft is long on purpose; it gets cut and polished together with Niko.

- Every statement in `resume.md` must trace back to something in `info/`. If a claim rests only on an unverified dump file, list it in `info/open-questions.md` until Niko confirms it.
- Decisions about what goes in, what gets cut and how things are worded are Niko's. Give a recommendation, then ask.
- Output is markdown. `./render.py` renders it to `resume.html` and `Niko-Dziemba-Resume.pdf` (both gitignored; needs uv and Google Chrome). The script is simple on purpose; layout and styling get revisited later.
- After every edit to `resume.md`, run `./render.py`. It fails unless the PDF is exactly two pages. If it fails, fix the length before committing.

## Recording new information

New facts still come up while writing. When they do:

- Record what Niko says in `info/`, one markdown file per topic (for example one per employer, plus education, skills, projects). Create files as topics come up.
- Keep Niko's own wording and details. Raw and complete is better than polished here; editing happens in the writing phase.
- Note where each fact came from when it is not Niko directly (an old CV, LinkedIn, a repo, a public page).
- Track gaps and unanswered questions in `info/open-questions.md`, and remove them once they are answered.
- Advice and research that came up in conversation (market assessment, target companies, draft reviews) also gets written down, in `info/job-search.md` and `info/draft-review.md`, marked as Claude's assessment.

## Ask, don't guess

If anything is even slightly unclear, ask Niko before writing it down or acting on it. This covers, among other things:

- dates, titles, team sizes, numbers, and technology names
- who did what: Niko's own work versus the team's
- anything that contradicts something already recorded
- how to phrase or weigh something when more than one reading is plausible

Never invent or round up a fact, and never fill a gap with something that merely sounds likely. If a detail is missing, leave it out and add it to the open questions.

When asking, give each question enough context to be answered without looking anything up: say what the source claims, then exactly what you need to know. Niko asked for this on 2026-12-14 after a round of two-word questions ("I don't remember everything from just 2 words").

## Writing style

- Plain, specific language. Say what was built or done and what came of it.
- No filler and no buzzwords ("results-driven", "passionate", "leveraged", "spearheaded").
- Numbers only when Niko has given them.
- It should sound like Niko. When unsure about tone, ask.

## Git

- Always commit directly to `master`. No branches, no pull requests.
- Commit after each meaningful addition or change, with a message that says what was added.
