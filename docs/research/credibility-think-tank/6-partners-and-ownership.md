# Partners and ownership: is there something better than an organization?

*Research report. Started 2026-12-29 16:33 CST, finished 2026-12-29 16:44 CST. Later corrections are in [decisions](../../decisions.md).*

This is not legal advice. Nobody was contacted.

## Short answer

Yes. Keep the design in an **open commons** that belongs to no single company, and let accountable bodies attach to it when a task needs one. If a company fails or is sold, another can pick up the same files.

Each part already works somewhere. We found no crewed aircraft project that combines them.

| What works | Example |
|---|---|
| One open design, many responsible makers | [OpenFlexure](https://openflexure.org/about/medical-devices) microscope. Its page names no approved manufacturer (corrected 2026-12-29) |
| A non-profit holding an aircraft certificate | [Swift Museum Foundation](https://swiftmuseumfoundation.org/about/) bought the one for its 1940s aircraft |
| A two-country body holding one | [ATR](https://www.easa.europa.eu/en/downloads/7358/en), owned by Airbus and Leonardo |
| Open aircraft work governed by worldwide votes | [Arrow Air](https://arrowair.com/docs/governance/legal-structure), with a Wyoming non-profit as its legal body |

A **type certificate** approves an aircraft design. Swift bought an existing one and Arrow is not seeking one yet, so neither shows that such a group can certify a new aircraft.

[partner-options.csv](partner-options.csv) opens in any spreadsheet. It compares 14 arrangements in full, with fit scores that are our judgement, and lists 40 possible partners, ten per stage.

## What each arrangement is good for

| Arrangement | Use it for | How it fails |
|---|---|---|
| Informal community | Starting | Nobody can sign or insure |
| Fiscal sponsor | First money | The host closes, as [one did in 2024](https://opencollective.com/foundation/updates/an-update-from-open-collective-foundations-board-of-directors) |
| Non-profit | Name and archive | Slow fundraising |
| Cooperative | Print workshop | Too little capital |
| Steward-owned company, whose control cannot be sold | Certification | [Early funding is hard](https://www.triodos.com/en/articles/2026/alternative-ownership-structures-steward-take-the-wheel) |
| Foundation plus company | Uncrewed aircraft | Company closes the commons |
| University group | Testing | Students leave |
| Agency agreement | Data and test help | Priorities change |
| Certification consultancy | Finding gaps | Money runs out |
| Joint venture | Factory and certificate | Partner locks up the design |
| Transnational body | Work across borders | Slow votes. In ATR's legal form, [members answer for its debts](https://kohenavocats.fr/2026/08/09/groupement-interet-economique-contrat-groupement-responsabilite-membres/) |
| Standards consortium | Shared test data | Large members dominate |
| Token-voting group (DAO) | Open budgets | Too slow for a safety stop |
| **Phased mixture** | **Whole project** | Duties become unclear |

Copy Arrow's public budgets and monthly reports, but leave out the token. It adds financial and legal risk without helping the aircraft.

## Transnational and post-patent: how far it can go

The design, community and testing can all be transnational. RISC-V, an open computer-chip standard, [moved to Switzerland in 2020](https://riscv.org/about/faq/). A Swiss association needs [two founders and no starting capital](https://www.kmu.admin.ch/en/associations-another-type-of-business-structure). Moving there would not free US members from US export law (our reading).

Our open approach needs five layers:

1. **Open licences.** Today there are none, so nobody may legally reuse our work. Suggestions are in [decisions](../../decisions.md).
2. **Dated publication.** [Technical Disclosure Commons](https://www.tdcommons.org/faq.html) is free and date-stamps each entry. European examiners [normally accept a stated internet date](https://epo.org/en/legal/guidelines-epc/2025/g_iv_7_5_2.html). This can block later patents on the same idea, but not existing ones.
3. **A binding patent promise.** Tesla's 2014 pledge had conditions, and [Tesla later sued a company](https://electrek.co/2023/07/17/tesla-sues-supercapacitor-company-over-patent-infringement-despite-open-patent-pledge/) it said had broken them. Use an irrevocable licence and invite others into a shared pool like [Open Invention Network](https://openinventionnetwork.com/about-us/why-oin/).
4. **Different designs.** Our alternative leaves out at least one feature from each independent claim of a blocking patent. A lawyer then checks for close equivalents.
5. **A protected name.** Anyone may use the files. Only versions that pass our tests carry the name.

## What the law still requires

| Duty | Rule |
|---|---|
| Someone applies | In the US, ["any interested person"](https://www.law.cornell.edu/cfr/text/14/21.13) may. The European system expects an approved [design organization](https://www.legislation.gov.uk/eur/2012/748/annex/I) (UK copy of the rule read) |
| One country leads | A certificate moves between countries only [under an agreement between them](https://www.law.cornell.edu/cfr/text/14/21.47). We found no route for a body outside every country |
| Someone answers for years | Holders must report certain dangerous failures [within 24 hours](https://www.law.cornell.edu/cfr/text/14/21.3) |
| Export review | Needed before work on a large uncrewed version, folding wings, advanced flight control or Chinese-owned partners. See the [legal study](../funding/7-legal-and-open-source.md) |
| Liability | No licence or foreign address removes it. Whoever builds, flies or sells needs insurance |

## Recommended sequence

| Stage | Structure | Who is responsible | Move on when |
|---|---|---|---|
| **Now** | Open commons, named lead, fiscal sponsor | The lead, for what is published | Licences are chosen and a stranger repeats one result |
| **Threshold** | Add universities and a paid independent reviewer | Each laboratory for its tests | The whole aircraft closes, and the reviewer's gap list is public |
| **Uncrewed aircraft** | Add a non-profit or Swiss association for the commons, and a small operating company | The company, with flight insurance | It has flown safely and an operator confirms a need in writing |
| **Certification** | Add one certificate applicant: a steward-owned company or a joint venture with an experienced maker | The applicant and its named engineers | The certificate is issued and support is funded |

The commons gives each company a non-exclusive licence. A handover agreement keeps the design open if that company closes.

The first stage should take two to six weeks of part-time work (estimate). Later dates depend on results and funding.

## Who to approach

| Stage | Examples | What they would want first |
|---|---|---|
| Now | Open Source Collective, Arrow Air, Swift Museum Foundation, Seaplane Pilots Association | A licence, a named lead and one clear question |
| Threshold | Stevens and Virginia Tech tanks, NIAR materials laboratory, Samaritan Aviation | A repeatable package and a prediction written before the test |
| Uncrewed | Dronecode, Alaska's drone test centre, NASA, DNW wind tunnels | Safety case, insurance and a flown small model |
| Certification | FAA, Pratt & Whitney Canada, De Havilland Canada, AeroTEC consultancy | A frozen design, money and one accountable applicant |

Two findings for other members:

- Tanks at the [US Naval Academy](https://www.usna.edu/Hydromechanics/Facilities/380-FT-Towing-Tank.php) and Southampton run at about 10 m/s. We estimate takeoff at 35 m/s (69 knots), using a lift coefficient of 1.8. A model tested up to that scaled speed could be only about 1.6 m long.
- Pratt & Whitney Canada's new [PT9 engine](https://avweb.com/air-shows-events/pratt-whitney-canada-pt9-turboprop/) had no announced aircraft in October 2026. At 1,700 to 2,300 shaft horsepower it may be too large for us.

## Challenge to the proposed threshold

The proposed test covers engineering only. Add this: **a stranger may legally reuse the files and can find who is responsible for them.** We fail both parts today.

## Problems, fixes and tests

| Problem | Fix | Test |
|---|---|---|
| The lead leaves | Two administrators and a copy elsewhere | The second restores everything without help |
| A company captures the design | Non-exclusive licence and handover agreement | Pretend the company closed; another team rebuilds the release |
| A partner blocks publication | Agree open publication before technical work | The partner signs a one-page statement |

## Not verified

- No partner's interest, price or availability.
- Set-up costs marked as estimates, and the veto-share fee.
- EASA's own copy of the eligibility rule, which would not load.
- Table rows marked "excerpt" (seen only in search results) or "project report" (not rechecked).
- Any insurer or fiscal sponsor willing to accept flight-test risk.
