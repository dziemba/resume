# endil (personal project)

Sources: Niko pointed to `~/dev/endil` on 2026-12-14 and asked whether it is worth including. Everything below is Claude's read of that repository on the same day. Niko's own statements are under "Confirmed by Niko".

## What the repository shows

- A programming language called endil and its compiler, written in Scala 2.13. About 4,300 lines of compiler source, plus a standard library written in endil itself and about 1,000 lines of test programs.
- Compiler structure: lexer, parser (separate prefix and infix parsers), name resolution and scopes, type checker, class specialization for type parameters, removal of unused code, its own IR with basic blocks, and an LLVM IR printer. Native binaries are produced by handing the LLVM IR to clang.
- The language is statically typed with Scala-like syntax: `val` and `mut val`, `def`, classes with type parameters (`class Container[T]`), `pub` visibility, arrays, `loop`/`break`, a ternary operator, `assert`.
- A `raspi/` folder builds a bare-metal program for a Raspberry Pi (ARMv6, `arm1176jzf-s`): `blink.endil` toggles two GPIO pins through memory-mapped registers. Its Makefile installs the binary with a tool from a checkout named `cs140e-20win`.
- Tests: positive and negative test programs with expected output in comments, run from a Scala test suite. The build sets a minimum coverage of 100%.
- History: 522 commits, all by Niko, from 2020-07-26 to 2021-01-03, mostly in August and December 2020. Most commit messages are "WIP". The README has only a title.
- The local checkout was cloned on 2026-12-14 from `github.com:dziemba/endil`. Whether that repository is public is not known.

## Confirmed by Niko — 2026-12-14

- The Raspberry Pi program ran on a physical Raspberry Pi, and it worked.
- Motivation, in his words: he "always got excited at programming languages / compilers", and the book "Crafting Interpreters" inspired him to actually build one.
- The GitHub repository is not public and will not be. No link.
- Decision on including it: Claude recommended one short entry ranked below Xhive; Niko answered the follow-up questions without objecting. It is in the draft and is the first personal project to cut if space gets tight.
