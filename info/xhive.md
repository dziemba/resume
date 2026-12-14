# Xhive (personal project)

Sources: Niko (2026-12-14) and Claude's read of `~/dev/xhive` on 2026-12-14 (its `AGENTS.md`, folder layout, build targets and git history). Not on LinkedIn or the 2021 resume.

## What Niko said

- A hobby project. It will never be public or released, so he is not sure it is worth mentioning.
- It gives him C++ / audio / real-time / low-level skills, so it may be worth including.

## What the repository shows

- Its own description: "A groove box for making techno: a step sequencer driving its own synths, whose tracks it renders as stems for Ableton. Built in C++23 on Apple's frameworks. All code is written by agents and reviewed by the author."
- A personal instrument for one user, running on an iPad Air 13" (M2); the macOS build is for development and testing. Used in the studio and meant for playing sets on stage.
- Audio through CoreAudio, drawing through Metal. The first commit (2024-06-14) is "Add JUCE"; the current description says Apple's frameworks.
- DSP: 11 synth processors and 18 effects under `src/dsp/`. Of the 11, one is a silence placeholder and one passes audio input through, so 9 are synthesizers proper. Some effects are modeled on commercial processors. About 63k lines in `src/dsp`, 44k in `src/gui`, 176k in `src` overall, 224k in `tests`.
- Testing and real-time discipline: about 5,200 test cases, builds with thread sanitizer and real-time sanitizer, benchmarks, profiling and soak tests, with a CPU budget set by the iPad.
- Custom firmware for two MIDI controllers: the Melbourne Instruments Roto-Control (RP2040 main board, about 4.9k lines, SysEx over USB MIDI) and the Midi Fighter Twister (about 1k lines). The docs describe how the Roto-Control's official firmware was read.
- History: about 4,860 commits, all by Niko. About 1,070 from June 2024 to September 2026, then about 3,800 from October to mid-December 2026.

## Confirmed by Niko — 2026-12-14

- He wrote the code by hand from the start (June 2024) until recently; the commit history puts the change around October 2026. Since then everything is written by agents.
- He has finished music with it and recorded a one-hour set. He has not performed with it yet.

## Open

- Whether to include it, and how. Claude recommends a short entry; see `open-questions.md`.
- How deep Niko's own C++ is, since the resume should not imply more than he would want tested in an interview.

## Decisions — 2026-12-14 (second review)

- Keep the entry (Niko: "yes").
- The line about hand-writing and AI agents is deleted from the draft ("delete the line maybe"). The question of when hand-writing stopped is therefore moot for the resume.
- The controller firmware was not hand-written.
