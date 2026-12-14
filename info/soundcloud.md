# SoundCloud

Source: `~/Dropbox/Privat/Resume Niko Dziemba Aug 2021.pdf` (resume dated August 2021). Bullets are copied verbatim from that resume. Dates, locations and the LinkedIn titles come from a screenshot of Niko's LinkedIn profile (2026-12-14). Niko left SoundCloud in January 2022; nothing about the work between August 2021 and then is recorded yet.

LinkedIn lists SoundCloud as 5 yrs in total, Feb 2017 - Jan 2022.

## Staff Engineer, Backend Engineering Productivity

Oct 2020 - Jan 2022 (LinkedIn). Berlin, Germany. Full-time.

Title on LinkedIn is "Staff Engineer"; the 2021 resume says "Staff Software Engineer". Using "Staff Engineer" (see `scope.md`).

- Designed, implemented and maintained various internal Scala/Java libraries that are used by hundreds of services (HTTP / Protobuf RPC, DNS-based load balancing, monitoring adapters etc.)
- Responsible for creating and maintaining a self-hosted CI system, optimized for maximum performance and high scalability (hosted in AWS/GCP)
- Coordinated various organization-wide technical changes
- Created guidelines, runbooks and automated reporting systems to identify and reduce tech-debt across all engineering teams
- Provided architecture consultations to various engineering teams
- Mentored other software engineers

## Senior Software Engineer, Backend Engineering Productivity

Jul 2018 - Sep 2020 (LinkedIn). Berlin, Germany. Full-time.

- Improved performance of critical JVM-based backend services (profiling, load-testing, AB-testing, GC-tuning etc.)
- Implemented an automation framework to make changes across hundreds of git repositories with no manual intervention (used for upgrading dependencies and various other automatable tasks)
- Maintained various core-platform backend services (Scala, Java, Go, Ruby)
- Improved engineering productivity by making many improvements to the in-house engineering CLI tool (simplifying local development, deployments etc. - written in Golang)
- Created and improved Docker base-images for production and development use

## Senior Software Engineer, Anti-Abuse

Feb 2017 - Jun 2018 (LinkedIn). Berlin Metropolitan Area.

- Designed, implemented and maintained several scalable real-time systems to fight spam and fraud across the platform
- Implemented various security measures to prevent unauthorized account access (stolen accounts, brute force attacks etc.)
- Collaborated with data scientists to productionize ML-models (Spark etc.)

## Additional details

Source: Niko, 2026-12-14.

- August 2021 to January 2022: nothing notable beyond what the 2021 resume covers ("not really").
- Self-hosted CI system: based on a GoCD server with self-managed agents. About 500 pipelines. Daily build count not known ("many"). About 150 engineers working full-time; Claude's reading is that this is the number of engineers the CI system served.
- Automation framework for changes across repositories: mostly used to bump versions, change function/method calls and similar. In Niko's words, "basically just a search&replace wrapped in tooling that cloned repos and created PRs". He calls it "pretty basic for today's standard but back then people were impressed". Do not oversell it.
- Anti-Abuse: Niko does not remember numbers. Agreed not to dig for them; describe this role qualitatively.

## More details — 2026-12-14 (second review)

Source: Niko.

- Self-hosted CI system: he did not create it. "I think it was already there when I came and we just changed it to be fully declarative and with better agent automation." Done "together with a team". About 150 is the number of engineers at the company who used it. "I honestly don't remember much more". The 2021 resume's "Responsible for creating and maintaining" overstates this; do not say he created it.
- Promotion to Staff in October 2020: "just because I was good I guess, there wasn't a key project". Nothing to add to the resume beyond the titles. Niko asked whether to make something up; Claude said no.
- Examples for "coordinated organization-wide technical changes", "architecture consultations" and the JVM performance work: "can't remember". The first two bullets were cut from the draft for that reason; the JVM bullet stays qualitative.

## More details — 2026-12-14 (third review)

Source: Niko.

- Show SoundCloud under one heading with the three roles beneath it ("yes").
- Productivity team while he was Staff: "me + 3 engs". Whether he was its technical lead was not answered.
- Anti-Abuse: "all scala. signups + messages + comments."
- The shared Scala and Java libraries: he was "one of several" authors.
