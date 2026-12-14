# Job search notes

Claude's assessment and research from 2026-12-14, kept so later sessions can tailor the resume. Opinions and search results, not facts from Niko. His own requirements are in `preferences.md`.

## How strong the profile is, by role

Judgement from general market knowledge up to mid-2026.

| Role | Strength | Why |
| --- | --- | --- |
| Staff engineer, developer infrastructure (CI, build, monorepo) | Strong | Bazel and remote execution at this scale, plus leading a CI migration at a known company, is rare |
| Infrastructure for AI agents and AI developer tools | Good | CI and source control under agent-driven load is a current problem; gravy and the proxy are direct evidence |
| Build and developer-platform roles at trading firms | Good | Large monorepos, build speed matters, they pay for it. Best way into finance |
| Traffic, edge and API-platform teams | Not assessed in detail | Added after Niko named the proxy as his favourite work |
| General platform or cloud infrastructure, staff level | Solid | Kubernetes at scale, GCP and Envoy carry over; weaker for databases, networking or classic SRE |
| General backend or product engineering | Moderate | Last product-facing work was 2018. Niko does not want this anyway |
| Core trading systems (low-latency C++) | Long shot | No professional C++ or recent low-latency work. Not a target |

## What limits him more than the resume

- Coding interviews: most processes still gate on live coding, and he has not hand-written code in a year. Practising Java is the highest-value preparation. Claude recommended committing to Java as the interview language.
- Few seats: staff-level developer-infrastructure roles are scarce in one city, and hiring is slow.
- No public footprint: no talks, posts or open source.
- The degree: minor in tech, moderate in finance.

## Which roles are more durable as AI changes the work

- More exposed: well-specified, easily verified implementation work; cost-centre teams at companies cutting costs.
- More durable: accountability for systems where failure is expensive; technical judgement under ambiguity; infrastructure that agents run on; directing agents with verification.
- The company matters as much as the role: profitable firms with few engineers cut less readily.

## Amsterdam companies

From web searches on 2026-12-14. Listings came largely from aggregators and some were months old, so they show what each company hires for, not confirmed openings.

Closest to his field at staff level:

- Databricks: Staff Software Engineer, Developer Experience; prefers Bazel; moving into a larger Amsterdam office. [listing](https://www.databricks.com/company/careers/engineering/staff-software-engineer---developer-experience-8029676002)
- Uber: staff and senior staff roles in Developer Platform (build systems, deployment tooling, JVM frameworks). [listing](https://www.themuse.com/jobs/uber/staff-software-engineer-developer-platform)
- Adyen: Staff Engineer, Developer Experience, and Build Tooling Engineer; Gradle rather than Bazel; office-first. [listing](https://job-boards.greenhouse.io/adyen/jobs/6950894)
- TomTom: Senior Build System Engineer for a Bazel monorepo; probably below his level. [listing](https://jobs.spacetalent.org/companies/tomtom/jobs/51337010-senior-build-system-engineer)

Trading firms, platform side:

- IMC: Software Build Engineer for multi-language monorepo build systems. [listing](https://www.wearedevelopers.com/en/jobs/ext/7117618/software-build-engineer)
- Optiver: infrastructure software engineering. [listing](https://optiver.com/working-at-optiver/career-opportunities/7301572002/)
- Da Vinci Derivatives: Build Engineer, C++ on GitLab CI; likely too junior. [listing](https://job-boards.eu.greenhouse.io/davinciderivatives/jobs/4671776101)
- Flow Traders: nothing matching found.

AI and developer tools:

- EngFlow: Bazel remote execution vendor, hires remotely across EMEA. [listing](https://jobs.firstminute.capital/companies/engflow-gmbh/jobs/82508358-release-engineer)
- Together AI and Mistral: infrastructure roles in Amsterdam; looser fit.

Not confirmed: Booking.com (no matching listing found; worth checking directly).

Claude's suggested first three: Databricks, Uber, IMC.

## Against the pay floor

Niko's minimum is 200k EUR liquid compensation. Rough sort from approximate pay knowledge; verify before relying on it.

- Likely above: trading firms (cash plus bonus); large public tech paying in tradable stock, such as Uber and Booking.com.
- Depends on the equity: Databricks (check whether its stock counts as liquid).
- Probably below: Adyen at staff level may fall short; TomTom and most startups.
- Unclear: private AI companies, where equity is usually not liquid.

## Practical points

- Dutch expat tax ruling: employees recruited from abroad can have part of their salary exempted from income tax for several years. As far as Claude knows, the contract must be signed while still living outside the Netherlands. Rules have been changing; Niko should check with a Dutch tax adviser before setting a moving date.
- Possible variant of the resume for trading-firm platform roles: move performance work and the C++ projects up.

## Interview notes

- Why leaving: moving to Amsterdam.
- Education: no degree. A direct question gets a direct no; "I left to run my company and then went into engineering full-time" is a good answer.
- endil: inspired by the book "Crafting Interpreters"; ran on a physical Raspberry Pi.
- Hands-on coding: he directs AI agents for all code now. Be ready for probing on this.
- Interview language: Java, decided by Niko on 2026-12-14. C++ he is "okay with hand-written". Rust he can read but "never wrote much"; it is off the skills line and only named in the proxy bullet.
- Skills line exposure (Claude's caution): Postgres and Bigtable are listed, and the only recorded work with them is the gravy proof of concept, which agents wrote under his direction. Expect questions on schema design or tuning.
- SoundCloud promotion to Staff: no key project behind it ("just because I was good I guess"). Have a plain answer ready.
- Cost: "cost was never really an issue, growth was more important". Useful if asked what the migrations saved.
