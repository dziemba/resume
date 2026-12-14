# Resume

This repo exists to produce Niko's resume. The work is done by Claude, with Niko supplying the facts and making the calls.

## What matters

The goal is a resume that is accurate and reads like a person wrote it. Speed does not matter here. A slow, correct resume beats a fast one with a guessed date or an inflated claim.

## This repo is private

This repo is private and will never be shared. The only thing anyone else will ever see is the finished resume (eventually a PDF).

- It is fine to keep non-public information here: internal project names, raw work dumps, personal details, candid notes.
- Do not push, publish or share the repo or any file in it.
- The resume is the one shared artifact, so check with Niko before non-public information from `info/` goes into it.

## Current phase: collecting information

We are only gathering material for now. Do not draft the resume, or sections of it, until Niko says collection is done.

During collection:

- Record what Niko says in `info/`, one markdown file per topic (for example one per employer, plus education, skills, projects). Create files as topics come up.
- Keep Niko's own wording and details. Raw and complete is better than polished here; editing happens in the writing phase.
- Note where each fact came from when it is not Niko directly (an old CV, LinkedIn, a repo, a public page).
- Track gaps and unanswered questions in `info/open-questions.md`, and remove them once they are answered.

## Later phase: writing

Once Niko says so, write the resume to `resume.md` from the material in `info/`. Output is markdown. PDF export is a later concern; do not build tooling for it yet.

## Ask, don't guess

If anything is even slightly unclear, ask Niko before writing it down or acting on it. This covers, among other things:

- dates, titles, team sizes, numbers, and technology names
- who did what: Niko's own work versus the team's
- anything that contradicts something already recorded
- how to phrase or weigh something when more than one reading is plausible

Never invent or round up a fact, and never fill a gap with something that merely sounds likely. If a detail is missing, leave it out and add it to the open questions.

## Writing style

- Plain, specific language. Say what was built or done and what came of it.
- No filler and no buzzwords ("results-driven", "passionate", "leveraged", "spearheaded").
- Numbers only when Niko has given them.
- It should sound like Niko. When unsure about tone, ask.

## Git

- Always commit directly to `master`. No branches, no pull requests.
- Commit after each meaningful addition or change, with a message that says what was added.
