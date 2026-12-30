# Government, defence and university research money

*Research report. Last edited 2026-12-29 14:53 CST. Later corrections are in [decisions](../../decisions.md).*

Checked 2026-12-29. This is research, not legal or investment advice.

**How to read this.** "Fact" means a page we opened says so. "Claim" means a funder or company says it about itself. "Our judgement" is ours. "Fit" means fit with the project *as it is documented today*, plus the steps listed.

## Short answer

**No government programme we found would fund this project today, and none is likely to fund "build a Sea Duck" as a whole.** Public money buys narrow, testable pieces of research from a legal entity or a university. We rate no funder "strong". The realistic order is: (1) publish one useful, tested open tool or dataset; (2) win a university partner, because NASA's best-matched money goes to universities and students; (3) form a US entity and apply for a planning grant from the National Science Foundation (NSF) or a small-business research grant. The first realistic amounts are tens of thousands to about $300,000. The US small-business programmes (SBIR and STTR) lapsed in October 2025 but are [authorised again until September 30, 2031](https://www.everycrsreport.com/reports/IN12705.html), and several are open now. The most relevant warning: the US defence research agency DARPA spent [about $98 million](https://www.defensenews.com/air/2025/07/09/darpa-ends-cargo-seaplane-program-eyes-new-uses-for-tech/) on a cargo seaplane and stopped before building one.

## Words you will meet

- **SBIR / STTR:** US research money reserved for small companies. Phase I tests an idea; Phase II builds a prototype. STTR requires a research-institution partner. The company keeps its shares.
- **TRL (technology readiness level):** a 1-9 scale from idea to proven in service. Our judgement: the aircraft concept is at 1-2.
- **UEI:** the free ID number from SAM.gov that US federal applicants need. NSF says it [can take several weeks](https://www.nsf.gov/funding/opportunities/pesose-pathways-enable-secure-open-source-ecosystems/nsf26-506/solicitation).
- **Continuing resolution:** a temporary federal budget. NASA is on one [until March 19, 2027](https://www.aip.org/fyi/fy2027-national-aeronautics-and-space-administration), so new NASA calls may slip.

## Who may apply

| Applicant | What is open |
|---|---|
| **An individual, no entity** | Very little. Reclamation water research (next round), DARPA's Lift Challenge (US citizen or permanent resident, under the first event's rules), NLnet in Europe (scope mismatch) |
| **US for-profit company** | All SBIR/STTR; NSF open-source grants; Reclamation |
| **US nonprofit** | NSF open-source grants (if directly tied to education or research); Reclamation. **[Cannot receive SBIR/STTR directly](https://www.sbir.gov/apply)**, but can be a subcontractor |
| **US university or its students** | NASA University Leadership Initiative, NASA student challenges, Navy research, Washington State's JCATI |
| **Non-US entity** | Its own country's programmes. SBIR firms must be [more than 50% owned by US citizens or permanent residents](https://www.law.cornell.edu/cfr/text/13/121.702), or by qualifying US firms |

**Consequence:** the choice between a nonprofit and a company decides which money is reachable. Some projects use both. Ask a lawyer before choosing.

## The table

Ordered by usefulness to this project, not by size.

| # | Funder | Pays for | Typical amount | Who can apply | Status and next date | Similar work funded | What they would need to see | Fit |
|---|---|---|---|---|---|---|---|---|
| 1 | [NSF PESOSE](https://www.nsf.gov/funding/opportunities/pesose-pathways-enable-secure-open-source-ecosystems/nsf26-506/solicitation), successor to POSE | Planning and growing a community around an *existing* open product; hardware designs count | Track 1: up to $300,000, 1 year. Track 2: up to $1.5M, 2 years | US universities, nonprofits, companies. Not individuals | **Open.** March 2, 2027; then first Tuesday of March and September | [Open lab hardware, $289,599](https://api.nsf.gov/services/v1/awards/2229018.json); [open 3D printer, $299,590](https://api.nsf.gov/services/v1/awards/2518296.json) | A public product with outside users; 3-5 letters from users or contributors not directly tied to the team | **Possible** (Sept 2027) |
| 2 | [NASA University Student Research Challenge](https://nari.arc.nasa.gov/usrc) | Student aeronautics projects, partly crowdfunded | [Up to $80,000 in 2020](https://www.nasa.gov/aeronautics/deadline-nears-for-university-student-research-opportunity), plus a $2,000 crowdfunding goal | Students at US colleges | **Unknown.** Last dated deadline we found: March 21, 2024. Awards were made in 2025 | [Open-source metal printer; hurricane-relief aircraft; ocean-water hydrogen drone](https://www.nasa.gov/directorates/armd/tacp/ui/usrc/usrc-awards) | A student team leader and a small, novel question | **Possible** |
| 3 | [NSF SBIR/STTR](https://nsf.gov/funding/opportunities/small-business-innovation-research-small-business-technology/nsf26-510/solicitation) | Risky technology with a market; almost any field | Phase I up to $305,000; Phase II up to $1.25M | US small company; lead person at least 51% employed there | **Open.** Short Project Pitch first, by invitation after. Full proposals March 4 and July 7, 2027 | No seaplane award found | A technical invention, a customer, a lead person | **Possible** |
| 4 | [NASA University Leadership Initiative](https://uli.arc.nasa.gov/rounds) | Large university-led aeronautics research | [About $30M across four teams](https://uli.arc.nasa.gov/news/nasa-selects-four-university-teams-uli-round-9), August 2026 | Universities lead; others would join as partners | **Closed.** No round 10 date found | [Certification-driven aircraft design, $5.8M](https://news.vt.edu/articles/2026/10/eng-aoe-nasa-uli-aircraft-design-certification.html) | A professor who wants our tools or test cases | **Possible**, as a minor partner |
| 5 | [NASA SBIR](https://www.nasa.gov/sbir_sttr) | NASA's listed problems, including [joining printing methods for metal parts over 1 metre](https://www.nasa.gov/wp-content/uploads/2024/01/nasa2026-2027sbirsttrbaaappendix27a-isbir.pdf) | Phase I up to $225,000 | US small company | **Open** until January 20, 2027, 5 pm ET. More batches are released through the year | None checked | Printing expertise, equipment access, a space use | **Possible** later; weak for January |
| 6 | [US Bureau of Reclamation water purification research](https://simpler.grants.gov/opportunity/363375) | Lab and pilot tests of new water treatment | $100,000-$800,000; about 15 awards | Broad, **including individuals**; US only | **Closed** September 29, 2026. Next round not announced | None checked | A new treatment method, not a standard unit on a boat | **Possible**, water module only |
| 7 | [Washington State JCATI](https://jcati.org/node/23) | University research with an aerospace company | $115,000, 10-12 awards | Six Washington public institutions plus a company present in Washington | **Open** until February 26, 2027, 5 pm PST | None checked | TRL 3 or higher, a Washington company, one level of progress in a year | **Possible** only with Washington partners |
| 8 | [Office of Naval Research](https://www.onr.navy.mil/work-with-us/funding-opportunities/announcements) | Basic naval science, including [wave slamming loads](https://www.onr.navy.mil/organization/departments/code-33/naval-engineering-focus-area/surface-ship-hydrodynamics-and) | Not stated on the pages opened | Eligibility text not checked; university-led is our suggestion | **Open** until March 31, 2027 | Ship work, not seaplanes | A named researcher, tank access, a new physics question | **Weak** now; possible through a university |
| 9 | [AFWERX (US Air Force)](https://afwerx.com/wp-content/uploads/26-0423-SBIR_STTR-Reauthorization-Webinar-QA-_Final-1.pdf) and [Navy](https://www.navysbir.com/) SBIR | Specific military needs | One seaplane firm won [$1.25M](https://www.airframer.com/news/release/98224) | US small company | Defence batches are running: one closes January 6, the next opens January 6 and closes February 3, 2027. The Navy's [third batch](https://www.navysbir.com/topics27_3.htm) has no seaplane title | Tidal Flight hybrid seaplane | A military customer, a design, a team | **Weak** now |
| 10 | [DARPA Lift Challenge 2](https://www.darpa.mil/news/2026/lift-challenge-2-prizes) | Prizes: a drone under 55 lb carrying 220 lb | $13M in total | [First event](https://www.darpa.mil/sites/default/files/attachment/2026-09/darpa-dlc-1-rules.pdf): US citizens and permanent residents, including individuals. New rules start appearing January 2027 | Applications open early 2027; event summer 2028 | First event, August 2026 | A vertical-takeoff drone, which the Sea Duck is not | **Weak** |
| 11 | [UK ATI SME Programme](https://www.ati.org.uk/what-we-do/strategy-funding/funding/sme-programme/) | UK aerospace technology | Up to £1.5M; up to 70% of a small firm's costs | UK-registered lead; work done in the UK | [February 1-12, 2027](https://www.ati.org.uk/what-we-do/strategy-funding/funding/competition-dates/), then June and October | None checked | A UK company and its share of the cost | **Weak** |
| 12 | [EU Clean Aviation, Call 5](https://ufukavrupa.org.tr/en/news/clean-aviation-call-5-opens-16-february-2027-eu258-million-eu-funding-across-14-topics) | Airliner propulsion, batteries, icing, hydrogen materials | €258M; topics €3M-€80M | European-led teams; see rules below | Opens February 16, 2027; closing date not set | None for seaplanes | An established partner that needs us | **Weak** |
| 13 | [Canada's INSAT](https://hellodarwin.com/business-aid/programs/insat) (third-party page) | Sustainable aviation technology | Up to 36% of costs, maximum $7M | Canadian companies, at least two together | Described as continuous intake | None checked | Canadian firms and most of the cash | **Weak** |

**US applicants in Europe.** The [EU's country list](https://ec.europa.eu/info/funding-tenders/opportunities/docs/2021-2027/common/guidance/list-3rd-country-participation_horizon-euratom_en.pdf) says organisations from countries that are neither associated nor on its low-to-middle-income list are "not automatically" eligible for funding. The US is in that position. It can join, but should expect to pay its own way. The UK is associated; Canada and Japan are associated for part of the programme.

## Three best fits in detail

### 1. NSF PESOSE Track 1: the best match for "open source"

**Fact.** NSF expects 40-60 awards from about $40 million. Track 1 pays for *planning*: finding users, setting up governance, and working out how the project sustains itself. It does not pay to develop the product. Hardware and hardware designs are named as acceptable. Winners must attend a training programme.

**Why it fits.** The resizable aircraft model, checked simulation cases and printed-part test data could become a shared product that other seaplane and drone designers use. Three past awards we checked range from $289,599 to $300,000, and two are for open physical hardware. All three went to universities.

**What is missing.** An eligible US entity, an employed lead person, a useful product, and at least three letters from outside users or contributors. The repository has none documented.

**Our judgement.** March 2, 2027 is too soon. **September 7, 2027** (the first Tuesday, by NSF's stated rule) is an ambitious but sensible target. The aircraft itself is not the product to pitch. A narrow one is: "an open, validated design toolkit for small water-based aircraft."

**Steps:** release one tool that reproduces a published test; get five outside people using it; ask three for letters; get the UEI; draft seven pages.

### 2. NASA's university route: student challenge first, large grant later

**Fact.** The student challenge has funded printing, disaster-relief aircraft and an ocean-refuelled hydrogen drone. One 2023 winner was an [open-source, low-cost metal printer](https://www.nasa.gov/directorates/armd/tacp/ui/usrc/usrc-awards). Teams must also raise some money from the public. The larger University Leadership Initiative listed [67 interested partners](https://uli.arc.nasa.gov/rounds) in its 2025 round and made four awards.

**Why it fits.** The project needs small-scale hull and flight tests, and students need good projects. The $5.8 million Virginia Tech award treats [certification as a design driver from the start](https://news.vt.edu/articles/2026/10/eng-aoe-nasa-uli-aircraft-design-certification.html) and compares simulation with subscale flight tests, which closely matches this repository's stated approach. That makes it a team to learn from, not a promised partner.

**What is missing.** Any university relationship, and a confirmed open deadline. The White House asked for [about $610M for NASA aeronautics in 2027, against $935M in 2026](https://www.everycrsreport.com/reports/R49530.html); the House committee proposed $850M. Congress has not finished.

**Our judgement.** The most useful thing to offer is a finished problem statement: "Here is a 1/8-scale twin-boom hull, the predictions, and what must be measured." The students apply and receive the money, not this project.

**Steps:** write a two-page student project brief; approach aerospace and naval-architecture departments; check NASA's proposal system, NSPIRES, by hand for the current call.

### 3. NSF small-business grant: the best route for one invention

**Fact.** It starts with a short Project Pitch. A company may send two in 12 months. An invitation lasts for the next two deadlines. The lead person needs no degree but must be at least 51% employed by the company.

**Why it fits.** NSF does not require a military or space use. Candidate inventions: inspectable joints between printed airframe sections; software that resizes a structure and rechecks it automatically; a hull-load prediction tool.

**What is missing.** A company, a lead person, a clear invention and evidence that somebody would buy it.

**Tension to resolve.** Reviewers will ask how the company earns money if the work is open. Decide early what stays open (data, base tools) and what is sold (services, certified parts, hosted software).

**Our judgement.** Sizing calculations alone will not win. A tested joint sample or a validated tool might earn an invitation. July 7, 2027 or later is more realistic than March 4.

## Precedents: what happened to public money for seaplanes

| Project | Public money | Outcome | Lesson |
|---|---|---|---|
| DARPA Liberty Lifter, US | [About $98M](https://www.defensenews.com/air/2025/07/09/darpa-ends-cargo-seaplane-program-eyes-new-uses-for-tech/) | Ended June 2025, no aircraft built. DARPA says simulation and materials tests [proved the concept viable](https://www.darpa.mil/research/programs/liberty-lifter); its director said it [failed to "meet its metrics"](https://aerospaceamerica.aiaa.org/darpa-director-elaborates-on-why-liberty-lifter-seaplane-program-was-killed/) and was "harder than we thought" | Boat-style building and aircraft certification are hard to combine. Study its published findings; do not expect a follow-on |
| Tidal Flight Polaris, US | [$1.25M Air Force SBIR](https://www.airframer.com/news/release/98224) | Awarded 2025 for a ground test rig, not an aircraft | Small awards buy one test article |
| Noemi (formerly Elfly), Norway | [Over $8M from Enova](https://runwaygirlnetwork.com/2023/08/elfly-grant-from-norwegian-government-agency/), 2023; [€3M from Innovation Norway](https://aviationweek.com/aerospace/emerging-technologies/norways-noemi-secures-funds-electric-amphibian-prototype), 2026 | First flight expected by end of 2027 | A national climate goal plus a local company opened the door; private money was needed too |
| Regent, US (skims in ground effect; not a conventional aircraft) | [Marine Corps contract, given as $15M and $20M](https://www.regentcraft.com/news/regent-secures-240-million-series-b-funding-to-scale-seaglider-manufacturing-and-transform-maritime-mobility) (company claim) | $340M raised overall, equity and debt | Defence money followed hardware and was a small share |
| Amphibian Aerospace Albatross 2.0, Australia | [A$7M loan and A$3M equity](https://www.ch-aviation.com/news/165671-amphibian-aerospace-moves-albatross-revival-to-us), Northern Territory | Loan repaid with interest. No new aircraft built. Assembly planned to move to the US | Regional money buys jobs. The regulator said no approval was ever applied for |
| IDINTOS, Italy | [Co-funded by Tuscany](https://etd.adm.unipi.it/t/etd-02022017-230412), led by the University of Pisa | Full-scale two-seat amphibian built by August 2013; no flight evidence found | **Closest precedent for method:** university-led, regional money, small aircraft |
| FUSETRA, EU | [€397,772](https://cordis.europa.eu/project/id/234052/reporting), 2009-2011 | Study only. Called for modern amphibians and named profitability as the main obstacle | The need is documented and still unmet; so is the weak business case |
| KAIKU, Japan | [National K Program](https://www.jamstec.go.jp/e/about/press_release/20260609/), amount not found | Automatic water landing by a [one-fifth-scale](https://www.flightglobal.com/aerospace/shinmaywa-tests-unmanned-amphibian-for-oceanic-research-missions/165028.article) unmanned seaplane, April 2026; full-scale demonstration by fiscal 2033 | Even an experienced seaplane builder starts at small scale and takes years |

**Pattern (our judgement).** Money came for a specific test, a national goal or local jobs. In every aircraft-building case, the recipient was a company, a national agency or a university. We found no public grant to an unincorporated open-source aircraft project.

## Which slice each could pay for

| Slice | First choice | Later | Do not say |
|---|---|---|---|
| Open tools, data and community | NSF PESOSE | NSF SBIR for a product | "Fund our aircraft" |
| Hull and water handling | NASA student challenge | Office of Naval Research through a university | "We need a tank test"; say what is unknown |
| Printed structure and joints | NSF SBIR | NASA SBIR, JCATI | "3D-print an airplane" |
| AI-assisted, certification-aware design | NASA University Leadership Initiative, as partner | NSF SBIR | "AI will certify it" |
| Water module | Reclamation | A state or aid partner | "Solar desalination" with no new method |
| Hydrogen or electric power | None now | Clean Aviation, INSAT or ATI through local partners | "Hydrogen-ready" without a test article |
| Education | NASA student challenge | [Gateways to Blue Skies](https://www.nasa.gov/aeronautics/nasa-student-aviation-challenge-focuses-on-nations-infrastructure/) ($9,000 to up to eight finalists; due February 22, 2027; this year's theme is infrastructure inspection, so only a loose match) | |
| Full-scale prototype and certification | **No public source found** | Defence customer or private capital | |

## Looks like a match, but is not

- **DARPA as "the seaplane funder".** Liberty Lifter is closed. DARPA's [current small-business topics](https://www.darpa.mil/work-with-us/communities/small-business/sbir-sttr-topics) mention no aircraft.
- **NASA as a funder of new aircraft companies.** Its small-business batch now open is about space supply chains. Its aeronautics money goes mainly to universities, large firms and its own centres (our reading).
- **FAA.** It certifies the aircraft; that does not make it a development investor. Its past clean-aviation grants (FAST) appear to have no new round planned, though we could not open the FAA page.
- **ARPA-E and the Department of Energy.** They fund energy breakthroughs, not airframes. We found no open aviation call. The project has no energy invention yet.
- **Large "Strategic Breakthrough" SBIR awards (up to $30M).** They need [an earlier Phase II award and matching money](https://www.everycrsreport.com/reports/IN12705.html).
- **NLnet, Netherlands.** It funds individuals and open projects, €5,000-€50,000, with a deadline on January 3, 2027. But the [open fund](https://nlnet.nl/restack/) is for internet infrastructure, and [60% of the money](https://nlnet.nl/restack/faq/) must go to people tied to eligible European countries.
- **European Innovation Council.** Real money ([grants under €2.5M](https://eic.ec.europa.eu/eic-funding-opportunities/eic-funding-opportunities-2027_en) for start-ups), but for companies near market, not early concepts.
- **Humanitarian purpose as an argument to research agencies.** It adds meaning, but these programmes score technical novelty and capability. Aid funders are a separate search.

## How far there is to go

| Gate | Opens | Our estimate |
|---|---|---|
| 1. One validated open tool, public licence, clear problem statement | University conversations | 2-4 months part-time |
| 2. A professor or student team | NASA student challenge | One academic term or more |
| 3. Legal entity, UEI, employed lead person, budget, conflict-of-interest rules | NSF and Reclamation; SBIR if for-profit | 2-3 months |
| 4. Five outside users, three letters | PESOSE Track 1 | 6-9 months from gate 1 |
| 5. Measured hull or joint data matching predictions | NSF or NASA SBIR, naval research | 9-18 months |
| 6. Flying subscale aircraft and a named customer | Defence SBIR Phase II | 2-4 years |

These times are judgement, not published figures. Two issues to settle before any application: **Disney's rights** in the name and look (use a neutral technical name), and **export-control rules** if defence money or foreign contributors are involved. Take legal advice on both.

## What we could not verify

- The current student-challenge deadline and amount, and whether round 10 of the University Leadership Initiative will happen. NASA's proposal site did not load its list.
- FAA pages, including FAST grants and its university materials centre; the site refused access.
- The full ARPA-E list of open calls; the site failed to load.
- The official defence SBIR calendar. Dates come from the Navy's page. We checked Navy batch 3 by title only and did not read the 83 topics [reported](https://grantedai.com/blog/dow-sbir-sttr-fy27-release-1-25-topics-october-28-opens-november-25-2026-deadline-pre-release-closes-october-27-one-proposal-per-topic-xtech-october-23-strategy) in batch 2.
- INSAT and Clean Aviation Call 5 details, taken from secondary pages.
- Innovate UK Smart Grants. Search results conflict on whether they are paused or running.
- European Innovation Council 2027 deadlines and rules for non-EU founders.
- Whether IDINTOS ever flew, and how much Tuscany paid.
- Australia and Japan: we checked seaplane precedents, not every open programme. US state programmes: only Washington was checked. The best state depends on where the project is based, which the repository does not record.
