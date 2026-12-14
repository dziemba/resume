# Skills and languages

Source: Niko, 2026-12-14.

## Programming languages

- Java: primary language at Spotify.
- Go: "a bunch" at Spotify, and at earlier jobs.
- Rust: the Envoy filters for the-pass are all Rust now, "a big chunk". There is no Lua any more; the dump's skills table is out of date on this.
- Earlier jobs: Scala, Java, Go, Ruby, as on the 2021 resume.
- Do not list YAML.
- C++: through the personal project Xhive (see `xhive.md`), not through employment. Hand-written from June 2024 until about October 2026.
- Interview language: asked which language he would be comfortable being interviewed in with live coding, Niko said "probably java (or c++?)" (2026-12-14). He is undecided and asked whether he should practise one and commit to it. Claude's recommendation: Java, his main language across SoundCloud and Spotify, with C++ listed as project experience.

## How Niko sees it

- "I feel I'm mostly post-language, in both this timeline and my seniority. Anything backend/infra related I can pick up easily."
- He has not written code by hand in the last year; it has all been done through AI agents. He would rather the resume not say that explicitly ("don't mention that explicitly maybe"). The gravy work is the place where directing AI agents is stated openly, with his approval.
- He questions whether a long keyword list is needed, and is willing to compile one if it is useful.

## Technologies

The dump's skills table (`spotify-dump.md`) lists Buildkite, Bazel, BuildBuddy RBE, Tekton, Jenkins, Docker, Kubernetes/GKE, Google Cloud services, AWS S3, Puppet, GitHub Enterprise Server and Cloud, Envoy and cosign. Niko has not gone through it item by item; the only corrections so far are Rust instead of Lua, and no YAML.

## Language depth — 2026-12-14 (second review)

Source: Niko.

- Rust: "never wrote much rust myself but I can read it". Claude took Rust out of the languages line; it stays in the proxy bullet ("The filters are written in Rust").
- C++: "i'm okay with hand-written".
- Xhive controller firmware: not hand-written.
- Niko asked for a numbered list of technology options to pick from for the skills section.

## Skills section picks — 2026-12-14

Niko chose from Claude's numbered list: Java, Go, C++, Scala, Ruby; Bazel, Buildkite, BuildBuddy / remote build execution, Docker; Kubernetes, GKE, Google Cloud, AWS; Envoy; and for version control GitHub Enterprise Server and Cloud, the GitHub APIs and git internals, as "maybe 2 nice points from this". He also asked for "some linux stuff (excl. netboot)"; the draft lists plain "Linux". Not picked: Rust, Starlark, Jenkins, Tekton, GoCD, Puppet, the data stores, Spark, cosign and the rest. He added: "I never know what to really include here and whatnot".
- Later the same day Niko asked to add "some databases? bigtable, postgres, pubsub?". Added as a "Data" line. Claude's note: the evidence in `info/` is the gravy proof of concept for Postgres and Bigtable, and the dump's Pub/Sub module rewrite and ADR for Pub/Sub.
- Niko also asked to add BigQuery (2026-12-14). Evidence in `info/`: the dump's service that streams Buildkite logs into BigQuery, and the webhook archive replay in the gravy proof of concept.
- Interview language: Java (Niko, 2026-12-14). Settles the earlier "probably java (or c++?)".
