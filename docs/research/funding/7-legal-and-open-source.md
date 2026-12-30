# Panel paper 7: legal structure, licences, export rules and the Disney question

*Research report. Last edited 2026-12-29 15:04 CST. Later corrections are in [decisions](../../decisions.md).*

Checked 2026-12-29. **This is orientation for a first meeting with a lawyer. It is not legal advice.** It assumes a US-based project, which the repository does not confirm. Nobody was contacted.

**How to read this.** Linked pages were opened; rule texts were read in full where quoted. **[Not opened]** means I saw only a search excerpt. **My reading** or **our view** marks judgement.

## The short answer
1. **Do not form a company or charity yet.** For the first $1,000-$50,000, ask to join a fiscal sponsor (an existing organization that holds money for you). Form your own entity when a specific funder requires it.
2. **There is no licence file, so the project is not legally open today.** Add licences before asking anyone for money. This costs nothing but some thought.
3. **Publishing openly solves most export-control problems for a civil, crewed aircraft. It does not solve all of them.** The rule covering military items (ITAR) has no plain "posted on the internet" safe harbour. A large uncrewed version, a folding wing, or Pentagon money each changes the answer.
4. **Take the Disney name and look off anything that raises money.** A federal appeals court has already ruled against a man who built and sold working replicas of a fictional vehicle: the Batmobile.
5. **An open design and a certified aircraft can coexist, but they are different things.** The certified version is one frozen, controlled copy with a responsible owner.

## 1. Which legal home fits which money
| Legal home | Money it opens | Money it closes | Cost and time (source) |
|---|---|---|---|
| **A person, no entity** | Experiment.com, Bambu Lab, Emergent Ventures, Astera (no entity needed) | Most grants, Dassault, all small-business awards | Free. You are personally responsible for debts and claims |
| **Fiscal sponsor, charity type (501(c)(3))** | Tax-deductible gifts, many foundations | Small-business awards, investors | [HCB](https://help.hcb.hackclub.com/en/articles/15409923-who-can-apply-for-fiscal-sponsorship): 7% of income; most groups running in 2-5 business days (its claim) |
| **Fiscal sponsor, non-charity (501(c)(6))**: Open Source Collective | Gifts and company sponsorship | Gifts are not deductible as charity | 10% (see [scout 4](4-community-and-private.md)). Needs [an open licence and an organization-owned repository](https://docs.oscollective.org/interested-in-joining-osc/acceptance-criteria.md) |
| **Your own US charity** | Foundations; NSF open-source grants if tied to education or research | Small-business awards | IRS fee [$600](https://www.irs.gov/node/1975), or $275 for the short form. IRS decides [80% of full applications within 191 days](https://www.irs.gov/charities-non-profits/charitable-organizations/wheres-my-application), short ones within 22 |
| **University host** | NASA student and university money; research labs | You lose some control; the university may own results (our view: ask) | No entity cost. A professor must want it |
| **US company** | NSF and NASA small-business awards, investors, startup programs | Most charity money | Must be [more than 50% US-owned](https://www.law.cornell.edu/cfr/text/13/121.702) for those awards |

**Points people miss**

- **Two official HCB pages disagree.** The help article above says adult-led groups face "no minimum budget". Its [summary page](https://hcb.hackclub.com/llms.txt) says they need a $50,000 yearly budget or a funder's introduction. Ask before relying on either.
- **"Open source" does not guarantee charity status.** The IRS [refused the Yorba Foundation](https://www.eff.org/deeplinks/2014/07/open-source-madness) after nearly five years, because its software could be used commercially. A later [IRS denial letter](https://www.irs.gov/pub/irs-wd/202324012.pdf) said the applicant existed to create "a specific product". Our view: describe the charity as *published research, testing and education*, never as *building an aircraft*.
- **NSF's open-source programme** requires applicants to be [US-based, US-owned and US-controlled](https://www.nsf.gov/funding/opportunities/pesose-pathways-enable-secure-open-source-ecosystems/nsf26-506/solicitation), and scores the licensing plan. Ask whether a fiscal sponsor may apply for you.
- **Sponsors carry legal risk too.** NumFOCUS takes [full legal responsibility](https://numfocus.org/projects-overview) under one model and none under another. SPI [keeps ownership](https://www.spi-inc.org/projects/services/) of assets it holds, and may only pass them to another charity. Before signing, ask: who owns the name and files, can we leave, and **do you accept aircraft and flight-test risk?** I found no sponsor that says yes in writing.

**Recommended path (our view).** *Now:* a sponsor, under the neutral name. *After a measured result:* a university partner. *Only when a small-business pitch is invited or an investor is real:* a separate company. If both exist, the open group owns the shared files and the company pays its own way. A charity must not be run for the private gain of the company's owners.

## 2. Licences: what to put on what
Default law is "all rights reserved". Without a licence, nobody may safely reuse the work, and Open Source Collective will not accept it.

| Item | Suggested licence | Why |
|---|---|---|
| Software (sizing tools) | Apache-2.0 | Permissive, with an express patent grant. Investors accept it |
| Hull, wing and joint designs (CAD) | [CERN-OHL-W v2](https://opensource.org/license/cern-ohl-w) | Made for hardware. Changes to the shared parts stay shared, but they can sit inside a larger closed product. Includes a patent licence and disclaims warranty and liability |
| Test data | CC BY 4.0, or CC0 (no conditions) | CC licences suit data. CC0 [does not give up patents](https://creativecommons.org/publicdomain/zero/1.0/legalcode.en) |
| Reports and images | CC BY 4.0 | Creative Commons [advises against its licences for software and hardware](https://creativecommons.org/faq/) but is fine for documents |
| Name and logo | **Not licensed** | Open files do not have to mean an open name. This is how you stop someone calling an unsafe copy yours |

**Avoid "non-commercial" licences.** Open-hardware rules require [permission to make and sell](https://old.oshwa.org/?p=1497) **[Not opened]**. A non-commercial clause would also muddy the export position in section 4.

**Four things to understand**

1. **Release is permanent.** What you publish openly cannot be made exclusive later. Decide first what stays closed (see section 3).
2. **Licences only reach what the law protects.** Copyright covers drawings and files. It covers a useful object's form, [not its mechanical function](https://www.law.cornell.edu/uscode/text/17/101). Someone may be free to build a similar aircraft without copying your files (our reading).
3. **AI output may have no owner.** The US Copyright Office says AI output is protected [only where a human author determined enough of the expression](https://www.copyright.gov/newsnet/2025/1060.html). Keep a log of which files a person shaped and which an AI produced.
4. **Contributors need a sign-off.** Use the free [Developer Certificate of Origin](https://developercertificate.org/): each person confirms the right to submit the work. It is one line per change.

### "Digitize, resize, refit": check rights before you copy
This is the project's stated method, so it is also its largest avoidable legal risk. Seeing a drawing online is not permission to republish a model made from it.

- Old manufacturer files can still be protected. The FAA refused to release type certificate files for a 1930s aircraft, the Fairchild F-45, [because it said they were trade secrets](https://cyberlaw.stanford.edu/blog/2011/02/foia-trade-secrets-and-restoring-antique-aircraft).
- There is a narrow official route. The FAA [may release engineering data](https://www.law.cornell.edu/uscode/text/49/44704) without the owner's consent if the certificate has been inactive for three years, the owner cannot be found, and release helps safety. It is meant for people keeping aircraft flying or improving them. Paid archives and 3D model sites have their own terms. ASTM bars AI use of its standards (see the [README](../../../README.md)).
- **Rule to adopt:** every imported file gets a line in a source log: where from, who owns it, what terms, was it ever military or marked restricted. No line, no commit. Safest sources are published government research reports and your own measurements.

### Patents
- **Publishing starts a clock.** In the US an inventor has [one year](https://www.law.cornell.edu/uscode/text/35/102) after disclosure to file. In Europe, [anything already public counts against you](https://www.epo.org/en/legal/epc/2020/a54.html), so the right is usually lost at once.
- A US provisional application (a one-year placeholder) costs [$325, $130 for small and $65 for micro applicants](https://www.uspto.gov/learning-and-resources/fees-and-payment/uspto-fee-schedule). Lawyer fees are extra; I found no reliable figure.
- **Our view:** publish almost everything. For the few ideas that could support a company, such as an inspectable printed joint, decide *patent, publish or keep secret* before the first commit. An open licence covers your patents, not other people's. Before a large demonstrator, pay for a search of patents you might infringe.

## 3. Open source meets certification, investors and funders
**Certification.** A type certificate [includes the design itself](https://www.law.cornell.edu/cfr/text/14/21.41), its limits and its data sheet. It can be [sold or licensed](https://www.law.cornell.edu/cfr/text/14/21.47), but someone must hold it and answer for it. A factory must ensure that [only current, correct and approved data](https://www.law.cornell.edu/cfr/text/14/21.137) is used. So:

- The public repository is where ideas are tested. The approved design is a locked copy. A volunteer's change does not enter it without formal review.
- A downloaded copy, even an exact one, is not a certified aircraft.
- Nothing I read forbids publishing a certified design. I found no example of an openly licensed, type-certificated crewed aircraft either. Treat it as new territory.

**A workable split (our view; settle it before publishing more)**

| Keep open | Keep in a controlled or later company layer |
|---|---|
| Sizing tools, hull shapes, scale models, test data, methods, failures, teaching kits | Approved drawings, print settings and process qualification, supplier data, certification evidence, support, the brand |

**What each funder type will think**

| Funder | View of open licences | Watch for |
|---|---|---|
| Open-science funders, Experiment, NSF open-source | Required or a strength | Letters from real outside users |
| Astera | Open by default. **[Astera owns new work](https://jobs.ashbyhq.com/astera/da1f2782-4125-4161-ad86-ff87d8445802)** and gives the resident a permanent free licence | List what existed before you join |
| NSF small-business | Allowed: recipients [keep their intellectual property](https://www.nsf.gov/funding/opportunities/small-business-innovation-research-small-business-technology/nsf26-510/solicitation). But commercial potential is one of three scored criteria | A clear answer to "what do you sell?" |
| Sponsors and software makers | Usually fine | **Refuse any right to block publication.** It can end the research protection in section 4 |
| Investors | Often a problem, unless a paid layer sits on top | They will ask for proof that you own everything |

## 4. US export controls, from the rule text
Two sets of rules matter. **ITAR** (State Department) covers military items. **EAR** (Commerce Department) covers almost everything else. Sharing controlled information with a foreign person *inside* the US also counts as an [export](https://www.law.cornell.edu/cfr/text/15/734.13). A green-card holder is [not a foreign person](https://www.law.cornell.edu/cfr/text/22/120.63).

### What publishing does
| | EAR (civil) | ITAR (military) |
|---|---|---|
| Internet posting | Named outright. Information is "published", and outside the EAR, when made available "without restrictions upon its further dissemination", including by [posting on public internet sites](https://www.law.cornell.edu/cfr/text/15/734.7) | **Not named.** The [public domain list](https://www.law.cornell.edu/cfr/text/22/120.34) covers bookshops, libraries, patents, open US conferences, and public release *after government approval* |
| Fundamental research | Work [ordinarily published, with no accepted secrecy limits](https://www.law.cornell.edu/cfr/text/15/734.8). Not limited to universities | Only at **accredited US higher-education institutions**. Lost if the university or its researchers accept publication limits |
| Exceptions | Encryption software; files to print guns | Do not use publication to "clean" military data |

In 2015 the State Department proposed to spell out that ITAR data needs approval before posting, and said this was [not a new requirement](https://www.govinfo.gov/content/pkg/FR-2015-06-03/html/2015-12844.htm). In 2016 it [left that definition for a later rule](https://www.govinfo.gov/content/pkg/FR-2016-06-03/html/2016-12732.htm). The current text still has no internet entry. **So first confirm the item is not military; only then rely on publishing.**

### Where this project sits (my reading)
A **crewed, civil cargo amphibian on certified engines** does not match any entry in the ITAR aircraft list ([Category VIII](https://www.law.cornell.edu/cfr/text/22/121.1)). It fits the EAR's basic aircraft entry, 9A991, with related technology in 9E991: the lightest level on the [control list](https://www.law.cornell.edu/cfr/text/15/appendix-Supplement_No_1_to_part_774). Public design files should fall outside the EAR. **Six choices change that:**

| Choice | Why it matters |
|---|---|
| **Large uncrewed demonstrator** (README stage 3) | Entry 9A012 applies missile-technology controls to uncrewed aircraft with **300 km or more of range, at any payload**. At 500 kg and 300 km, flight controls are listed too (7A116) and the broad ally exception is barred. Licences are needed for [every country except Australia, Canada and the UK](https://www.law.cornell.edu/cfr/text/15/742.5). August 2026 changes [eased rules for drones flying under 3 hours](https://www.govinfo.gov/content/pkg/FR-2026-08-14/html/2026-16628.htm), not this one |
| **A kit to make a crewed aircraft uncrewed** | Listed by name in 9A012.b.3 |
| **Folding wings or tail booms** for docks and hangars | ITAR lists folding tail booms, and wing-fold systems on turbine aircraft that have, for example, fuel or control surfaces outboard of the fold. EAR lists other turbine wing-fold technology (9E003.j). An innocent idea with real consequences |
| **Advanced flight control** | EAR 7E004 lists methods for fly-by-wire systems that compensate for engine loss or **shifting cargo** in fast stability loops. Ordinary autopilots are partly excluded. ITAR lists drone swarming and control that adapts to hostile threats |
| **Pentagon development money** | ITAR controls aircraft the Defense Department pays to develop, unless the contract says it is for **both civil and military use**. Get that sentence written in |
| **Military features** | Air refuelling, weapons mounts, or aircraft built around military sensors |

**Hydrogen and batteries.** I found no listing for ordinary aircraft hydrogen tanks or fuel cells in a word search of the control list. That is not a full classification. Battery **cells above 350 Wh/kg** are listed (3A001.e). Some cryogenic hydrogen equipment is listed for nuclear reasons.

### Sanctions are separate, and publishing does not always help
The Linux Foundation warns that sanctions rules are strict liability, often [ignore whether work is public](https://www.linuxfoundation.org/blog/navigating-global-regulations-and-open-source-us-ofac-sanctions), and remain unclear for open source. One-way receipt of a contribution is safer than working back and forth with a sanctioned party. Helping Iran, for example, is [broadly prohibited](https://www.law.cornell.edu/cfr/text/31/560.204).

### House rules that keep this simple
1. Work in public from the first draft. Private folders and side chats with foreign contributors are where problems start.
2. Accept no classified, "export controlled", or distribution-marked document, even if it is on the internet.
3. State a civil purpose in the first design documents and keep them. Records made at the time [count as evidence](https://www.law.cornell.edu/cfr/text/22/120.41) of what something was designed for.
4. Before starting the uncrewed demonstrator, wing fold or advanced flight control, stop and ask. Commerce rules promise an answer to a classification request in [14 calendar days](https://www.law.cornell.edu/cfr/text/15/750.2) and to an advisory request in 30; real times may differ. For "is this military?", the State Department gives a [first response in 10 working days](https://www.law.cornell.edu/cfr/text/22/120.12), and you need not register to ask. If the work ever becomes military, registration alone is [$3,000 a year](https://www.law.cornell.edu/cfr/text/22/122.3).

## 5. Disney: name, look and a two-name plan
- **TALE SPIN** is a [live US registered trademark](https://tsdr.uspto.gov/statusview/sn74250545) of Disney Enterprises, renewed in November 2023, for a children's television programme. I could not search the register for "Sea Duck".
- The property is in use: a new comic with the Sea Duck in its story [was on sale in September 2026](https://bleedingcool.com/comics/talespin-2-preview-sea-duck-faces-a-midlife-crisis/).
- Copyright in company-made works lasts [95 years from publication](https://www.law.cornell.edu/uscode/text/17/302). For a 1990 series that means about 2085 (my arithmetic).

**The three cases that matter**

| Case | What happened | Lesson here |
|---|---|---|
| [DC Comics v. Towle](https://cdn.ca9.uscourts.gov/datastore/opinions/2015/09/23/13-55484.pdf) (2015) | He built and sold real, drivable Batmobile replicas and used the name to market them. He lost. A vehicle can be a protected character if it is consistent, recognizable and especially distinctive | **Closest precedent.** Being a working machine did not save him |
| [Carroll Shelby v. Halicki](https://cdn.ca9.uscourts.gov/datastore/opinions/2025/05/27/23-3731.pdf) (2025) | "Eleanor", a film Mustang, was **not** protected: a stock sports car with a common name | A plain, functional aircraft shape with a neutral name is much safer |
| [Paramount v. Axanar](https://www.copyright.gov/fair-use/summaries/paramount-pictures-axanar-productions-jan-3-2017.pdf) (2017) | A free Star Trek fan film used to raise over $1 million was not fair use. The case [then settled](https://www.thewrap.com/paramount-cbs-settle-star-trek-fan-film-lawsuit) | "Free to watch" did not help once it was used for fundraising |

**When fans are tolerated.** The R2-D2 Builders Club says it has an [understanding with Lucasfilm and Disney](https://makezine.com/projects/building-your-first-r2): no profit, no kits sold to the public. Flite Test has published [Sea Duck model plans](https://www.flitetest.com/articles/ft-sea-duck-build) for years; I saw no licence statement. Tolerance can end, and it is not something a funder can rely on. **Our view of the risk.** The Sea Duck has a stable look, name and personality, so it resembles the Batmobile more than Eleanor. A high wing, twin booms and a flying-boat hull come from real aircraft and serve a function. The name, paint, markings and cartoon proportions do not.

**The two-name plan**

| | Engineering programme | Fan and history page |
|---|---|---|
| Name | Neutral and original, cleared by a trademark search | "Sea Duck", as a reference only |
| Look | Own paint, logo and proportions set by engineering | Fan art and model history, credited to Disney, "not affiliated" |
| Money | All grants, donations, sponsors | **None.** No sales, rewards, ads or donate button |
| Files | All engineering repositories | Separate site or repository |

Good practice: record an engineering reason for every shape decision. Rename the repository before the first funding request. Do not write to Disney without a lawyer; a "no" is harder to live with than silence. If the real name matters most, the honest route is a licence, and I found no sign that one is available. A trademark filing for the new name costs [$350 per class](https://www.uspto.gov/trademarks/fees-payment-information/summary-2025-trademark-fee-changes), plus legal help.

## 6. Taking money from the public
- **Gift or income?** The IRS says money given from generosity, with nothing expected back, [may be a gift](https://irs.gov/newsroom/irs-reminds-taxpayers-of-important-tax-guidelines-involving-contributions-and-distributions-from-online-crowdfunding). Money raised for a business, or in return for rewards, can be taxable income. A platform tax form is required above [$20,000 and 200 transactions](https://www.irs.gov/businesses/understanding-your-form-1099-k); tax can be due below that.
- **Never say "tax-deductible"** unless a charity receives the money. Donors need a [written receipt for gifts of $250 or more](https://www.irs.gov/charities-non-profits/charitable-organizations/charitable-contributions-written-acknowledgments).
- **State registration.** About 40 states require charities to register [before asking](https://www.wolterskluwer.com/en/expert-insights/charitable-solicitation-registration-what-nonprofits-need-to-know-before-they-begin-fundraising) **[Not opened]**. Rules vary: Connecticut [exempts out-of-state groups](https://portal.ct.gov/dcp/knowledge-base/articles/charities/faqs/online-solicitations-for-in-state-vs-out-of-state) that only have a website button, until they contact a resident directly. Ask the fiscal sponsor whether its registrations cover you.
- **Selling shares online** ("Regulation Crowdfunding") allows [up to $5 million in 12 months](https://www.law.cornell.edu/cfr/text/17/227.100), only for a US company with a specific business plan, through a registered platform. Not now.
- **Never take deposits for an aircraft.** Promise a test and its data, never a flying aircraft or a delivery date. Say what happens to leftover money.

## 7. Safety and liability for publishing designs
- **Ideas are treated differently from tools.** In [Winter v. Putnam](https://law.resource.org/pub/us/case/reporter/F2/938/938.F2d.1033.89-16308.html) (1991), a publisher was not liable for a mushroom book that led to poisonings. But the court noted that **aeronautical charts have been treated as products**, and that software might be. *My reading:* a research report is like the book. A ready-to-build aircraft file or a load calculator is closer to the chart.
- **Designers can be sued.** An aviation lawyer's review says design-only sellers face exposure for [the design, instructions and missing warnings](https://avweb.com/features_old/liability-for-homebuilt-aircraft/). Van's Aircraft faced a $35 million claim over unclear instructions, although the builder made the error; it [was settled](https://avweb.com/?p=89976). Disclaimers help, but may not bind a passenger or bystander who never agreed to them (our view).
- **Two shields are weaker than they look.** The [aircraft liability time limit](https://www.govinfo.gov/content/pkg/COMPS-920/pdf/COMPS-920.pdf) starts after 18 years and excludes people on the ground. The [Volunteer Protection Act](https://www.govinfo.gov/content/pkg/PLAW-105publ19/html/PLAW-105publ19.htm) excludes harm from operating aircraft where a licence or insurance is required, and never protects the organization.
- **Insurance.** One broker reports an average of [$500 a year](https://www.insureon.com/nonprofit-insurance/cost) for basic nonprofit liability cover. Expect it to exclude aircraft and flight tests; ask in writing.

**Release levels (adopt now)**

| Level | What is published | Label |
|---|---|---|
| 0. Study | Reports, sizing numbers, sketches | "Concept. Not for construction." |
| 1. Model | Print files under a stated scale and weight | "Model use only. No people aboard." Follow local drone rules |
| 2. Test article | Joints, hull sections, results | "Test part. Not airworthy." State what was not tested |
| 3. Full-size parts | **Not published as build files** until reviewed by qualified engineers and counsel | Version, reviewer, limits |

Also: a named safety contact, a public list of known errors, a way to withdraw a bad file, and no claim that AI has "verified" anything.

## 8. The minimum set before asking anyone for money
| # | Do this | Typical cost | Typical time (our estimate unless linked above) |
|---|---|---|---|
| 1 | Neutral name; quick search of trademarks and web addresses; rename public pages | $0-$50 | 1-2 weeks |
| 2 | Licence files, contributor sign-off, "not for construction" notice, release levels | $0 | 1 day |
| 3 | Organization-owned repository with two administrators and named responsible people | $0 | 1 day |
| 4 | Source log for every imported drawing, model, data set and AI-made file | $0 | 1-2 weeks, then ongoing |
| 5 | One-page export note: civil purpose, six triggers, house rules | $0 | 1 day |
| 6 | One-page open/closed decision, including any idea to patent first | $0; $65-$325 per provisional filing | 1 week |
| 7 | Fiscal sponsor application, with the aircraft-risk question answered in writing | 7-10% of income | Days to weeks |
| 8 | **One paid session with a lawyer** on Disney, structure and export | No reliable price found; get two quotes, and ask law-school clinics | 2-6 weeks |

Items 1-6 take about a month part-time and very little money. Add later: general insurance before any public test day; flight insurance before any large model flies; your own entity (state filing is often [under $100](https://nonprofithub.org/the-cost-of-starting-a-nonprofit-in-every-state), on an older list) when a funder requires it. Can wait: own charity, own company, patents beyond one or two, a Disney licence, share sales.

## 9. How this changes the funding list
- **Move up (cleanest legal fit now):** Experiment.com; a fiscal sponsor such as HCB or Open Source Collective; university routes, because they bring the ITAR research protection; NSF open-source grants for September 2027. Bambu Lab also needs no entity, but read its ownership terms first; scout 3 could not open them. Astera fits openness well if its ownership rule is acceptable.
- **Move down or drop for now:** Kickstarter-style rewards under the Sea Duck name; share crowdfunding; investors, until the open/closed split is written; defence money, unless the contract states civil and military use; anything that gives a sponsor control over publication.

## 10. What I could not verify
- "Sea Duck" in the US trademark register, foreign registers, and any Disney licence held by Flite Test.
- Whether any fiscal sponsor accepts aircraft or flight-test risk, and the full text of HCB's agreement.
- Trustworthy lawyer prices, and whether the Supreme Court took up the "Eleanor" case after a 2025 petition.
- Pending rules: a [proposed ITAR rewrite](https://www.hklaw.com/en/insights/publications/2026/10/ddtc-publishes-itar-omnibus-amendments-proposed-rule) closed for comment on November 30, 2026. Its one reported aircraft change removes some radar altimeters. Recheck before stage 3.
- Export classification here is a lay reading; only the two agencies can give an official one. Rules outside the US were not checked. If the lead people or tests are elsewhere, sections 1, 4 and 6 change.
