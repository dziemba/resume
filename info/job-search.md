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

- Dutch expat tax ruling ("30% ruling", 27% for anyone starting from 1 January 2027): see the section below. Sign the contract while still living in Berlin, and check with a Dutch tax adviser before setting a moving date.
- Possible variant of the resume for trading-firm platform roles: move performance work and the C++ projects up.

## Working through an Employer of Record, and the expat tax ruling — Claude's research (2026-12-14)

Niko asked whether a job with an international company that has no Dutch entity and hires him through an Employer of Record (EOR) comes with the regular employee rights, and whether he gets the expat tax ruling. From Claude's general knowledge plus a web search on 2026-12-14; not legal or tax advice, and not checked by an adviser.

Rights:

- The EOR is a Dutch company and becomes the legal employer. Dutch employment law applies in full: dismissal protection, at least 20 days' holiday at full-time, 8% holiday allowance, sick pay of at least 70% for up to two years, transition payment on dismissal, and the social insurances (unemployment, disability, state pension).
- An EOR normally counts as payrolling under Dutch law. Payroll employees are entitled to the same terms as comparable staff of the client (or of the client's sector if it has none in the Netherlands), and to an "adequate" pension with a minimum employer contribution.
- Claims go against the EOR, not the foreign company. If the company ends its contract with the EOR, the EOR still has to follow Dutch dismissal rules, which in practice means a settlement offer.
- Things to check in an offer: permanent or fixed-term contract, pension contribution, how equity is granted and taxed (it comes from the foreign parent, outside the EOR contract), and whether the EOR is registered under the Wtta (admission scheme for companies that lend out staff; rules apply from 1 January 2027, lending without admission is banned from 1 January 2028).

Expat ruling:

- Works with an EOR: the employer must be a Dutch payroll-tax withholding agent, and the EOR is one. Employer and employee apply jointly, so the EOR has to agree; get it into the contract. Apply within four months of the start date.
- Conditions: recruited from abroad; lived more than 150 km from the Dutch border for more than 16 of the 24 months before the first working day (Berlin is far enough); salary above the threshold. Maximum five years. Niko confirmed on 2026-12-14 that he has never lived in the Netherlands and has been in Berlin the whole time, so on these two points he qualifies and no earlier Dutch stay shortens the five years.
- Rate: 27% tax-free for rulings starting from 1 January 2027 (it was 30%). Proposed 2027 salary threshold about EUR 50,436 taxable salary, before indexation; the final figure was not found. The allowance only applies up to a salary cap (EUR 262,000 in 2026, from Claude's memory, not verified).
- The ruling does not move automatically to a new employer. A new application is needed, and the gap between jobs must be at most three months (from Claude's memory, not verified). This also applies if the company later opens a Dutch entity and takes him over from the EOR.

Order of steps (Niko asked on 2026-12-14 whether anything comes before finding a job; from Claude's general knowledge, not verified):

- Nothing has to happen before the job search. Finding the job and signing the contract is the first step.
- Until the contract is signed: do not register at a Dutch address, do not deregister from Berlin, and do not start working from the Netherlands. Any of these can cost him the "recruited from abroad" status.
- Keep proof of living in Berlin for the last 24 months (registration certificate, rental contract, bills) for the application.
- During the offer stage: get the employer's agreement to apply for the ruling written into the contract.
- After signing: resign at Spotify (3 months' notice), look for housing, move, register with the municipality to get a citizen service number (BSN), take out Dutch health insurance within four months of registering, file the ruling application within four months of the start date.
- As an EU citizen he needs no visa or work permit.

Sources: [business.gov.nl on the 27% change](https://business.gov.nl/amendment/30-percent-ruling-compensation-down-to-27-percent/), [business.gov.nl on the ruling](https://business.gov.nl/regulations/30-percent-ruling/), [BDO](https://www.bdo.nl/en-gb/insights/2027-the-year-of-the-27-ruling), [Rijksoverheid on the Wtta](https://www.rijksoverheid.nl/themas/werk/hervormingen-arbeidsmarkt/aanpak-missstanden-bij-uitzendbureaus-en-andere-uitleners).

## Interview notes

- Why leaving: moving to Amsterdam.
- Education: no degree. A direct question gets a direct no; "I left to run my company and then went into engineering full-time" is a good answer.
- endil: inspired by the book "Crafting Interpreters"; ran on a physical Raspberry Pi.
- Hands-on coding: he directs AI agents for all code now. Be ready for probing on this.
- Interview language: Java, decided by Niko on 2026-12-14. C++ he is "okay with hand-written". Rust he can read but "never wrote much"; it is off the skills line and only named in the proxy bullet.
- Skills line exposure (Claude's caution): Postgres and Bigtable are listed, and the only recorded work with them is the gravy proof of concept, which agents wrote under his direction. Expect questions on schema design or tuning.
- SoundCloud promotion to Staff: no key project behind it ("just because I was good I guess"). Have a plain answer ready.
- Cost: "cost was never really an issue, growth was more important". Useful if asked what the migrations saved.

## Before applying — Claude's checklist (2026-12-14)

Claude's advice after Niko asked what to do before applying besides coding practice in Java. Opinions from general knowledge of hiring processes, not facts from Niko and not checked against any company's current process.

1. Coding practice in Java, by hand: plain editor, no AI assistance, timed, talking aloud. He has not hand-written code in a year, so the typing and the standard library need to come back before the algorithms do. Medium difficulty is enough for most staff infrastructure loops; trading firms ask harder.
2. System design outside his own field. He will be asked to design things that are not CI (a rate limiter, a job scheduler, a cache, a metrics pipeline). Practise the format: requirements, numbers, design, failure modes, in 45 minutes.
3. Project deep-dives: four stories he can tell for 30 minutes each with numbers, trade-offs, what went wrong and what he would change (CI migration, remote build execution, the proxy, the slow-merge investigation).
4. Behavioural stories for a staff role: a disagreement he won and one he lost, a project that failed or slipped, influencing without authority, working with a weak contributor. His dislike of hand-holding should not come out as contempt.
5. Prepared answers, already noted under "Interview notes": the degree, why he is leaving, how much he codes by hand, the SoundCloud promotion, what the migrations saved.
6. Referrals before cold applications: former Spotify and SoundCloud colleagues at the target companies.
7. Order: interview first at one or two companies he cares less about, then the top choices.
8. LinkedIn updated to match the resume (education in particular) before the first application.
9. Logistics: three months' notice (so decide when to start applying); check the contract for a non-compete clause; check equity vesting and bonus dates before resigning; the Dutch expat tax ruling with an adviser before signing; current pay data for the target companies.
10. One real upload of the PDF to an application form to see what it pre-fills (still open from the parser checks).

### System design practice — Claude's suggestion (2026-12-14)

Niko asked how to train for system design interviews. Claude's advice, from general knowledge:

- Learn one fixed structure and use it every time: clarify requirements and scale, estimate numbers, sketch the API and data model, draw the high-level design, go deep on one or two parts, then failure modes and trade-offs.
- Practise out loud, timed at 45 minutes, drawing in a whiteboard tool, about 10 to 12 problems. Likely for infrastructure roles: rate limiter, distributed job scheduler, distributed cache, key-value store, message queue, metrics or logging pipeline, artifact store, a CI system, a notification system, a URL shortener as a warm-up.
- Reading: "Designing Data-Intensive Applications" (Kleppmann) for the fundamentals where his notes are thin (databases, replication, consensus); "System Design Interview" volumes 1 and 2 (Alex Xu) for the interview format.
- Mock interviews: Claude as interviewer for the first rounds, then two or three with a person (a colleague who interviews at staff level, or a paid mock service).
- Memorise a short list of numbers for estimates (requests per day to per second, sizes, typical latencies and throughput of a database node, a cache and a queue).

### When to start applying — Claude's recommendation (2026-12-14)

Niko asked whether to apply now or wait until January. Claude's recommendation: send applications in the first two weeks of January 2027, all within a few days of each other, and use the rest of December for interview practice, LinkedIn and contacting people for referrals. Reasons: he is not interview-ready yet (no hand-written code in a year), processes started now stall over the holidays, and applications sent together produce offers that can be compared. The exception is referral conversations, which can start now because they are informal and slow.

### LinkedIn version — 2026-12-14

Niko asked whether to make a slimmed-down, "understated" version for LinkedIn. Claude recommended yes: the profile is public (colleagues, manager, vendors), a profile full of results announces a job search, and its job is to be found by keyword and to match the resume on titles, dates and education. Niko approved the tone of a sample ("tone is right, write linkedin.md"). The text is in `linkedin.md` at the repo root. Found while writing: LinkedIn shows the Spotify start as Feb 2022, the resume says Jan 2022; Claude recommends changing LinkedIn.
