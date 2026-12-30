# Approval and open licences: what do the rules let us make ourselves?

*Research report. Started 2026-12-29 21:03 CST, finished 2026-12-29 21:09 CST. One AI agent; no person has checked it. Later corrections are in [decisions](../../decisions.md).*

This is research, not legal advice. Every licence and patent point below **needs a patent lawyer's check**.

## Short answer

**We may design almost the whole airframe ourselves, and publish it.** US rules let a part be approved [together with the aircraft](https://www.law.cornell.edu/cfr/text/14/21.8), with no separate parts approval. Europe [says the same](https://www.legislation.gov.uk/eur/2012/748/pdfs/eur_20120748_2020-03-24_en.pdf) (rule 21.A.303, 2020 text). We save the supplier and the licence, but not the proof: the tests and calculations are still ours to do.

**Buy what another rule names,** such as the radio transponder, emergency beacon, life rafts, engines and propellers.

**Openness helps most after the aircraft is flying.** Owners may make their own replacement parts, but makers rarely release the drawings. Ours would be public.

**Someone must still answer for safety.** An open design needs one named holder, one locked version and a way to warn everyone who copied it. We found no openly licensed, crewed aircraft with a type certificate, so we would be the first we know of.

This area adds no cargo directly. It decides whether the savings in the other reports can be used on a real aircraft.

A **type certificate** is the authority's approval of an aircraft design. A **TSO** is an FAA minimum standard for one kind of equipment, and Europe's version is the **ETSO**. A **PMA** is FAA permission to make and sell replacement parts.

## Five routes for a part

| Route | What goes here | Can it be custom and open? |
|---|---|---|
| **1. Not part of the aircraft** | Loose ramps, dock gear, cargo boards, planning programs | Yes, easiest. *Our reading:* no part approval, but loads must stay inside the aircraft's approved limits |
| **2. Approved with the aircraft** | Hull, wing, booms, floor, doors, wheel legs, controls, wiring | **Yes. This is normal for an aircraft maker** |
| **3. Own approval (TSO, ETSO)** | [Transponder](https://www.law.cornell.edu/cfr/text/14/91.215), [position broadcast](https://www.law.cornell.edu/cfr/text/14/91.225), [beacon](https://www.law.cornell.edu/cfr/text/14/91.207), [rafts and life jackets](https://www.law.cornell.edu/cfr/text/14/135.167), [belts](https://www.law.cornell.edu/cfr/text/14/91.205) | Allowed, but poor value. Some of these rules name a TSO; others only say "approved" |
| **4. Own type certificate** | [Engines and propellers](https://www.law.cornell.edu/cfr/text/14/23.2400) | Not for the first aircraft. One exception is below |
| **5. Replacement parts** | Anything that wears out or breaks | [Yes, for your own aircraft](https://www.law.cornell.edu/cfr/text/14/21.9). To sell it as suitable, a maker needs a PMA or other production approval |

## The items

| Item | What we bypass | Our open version | Verdict | Cargo |
|---|---|---|---|---|
| **Airframe parts under route 2** | Separate part approvals, supplier licences | Drawings, material and process sheets, loads and test plans, published together | **Design it now** | None by itself |
| **Route list for every part** | Finding out late that a part needs its own approval | One table: part, route, rule, evidence, who signs | **Design it now** | None |
| **Locked release and change notices** | Unsafe look-alike copies | Numbered releases, a fingerprint for each file, a public fault list | **Design it now** | None |
| **Licence and name pack** | Legal doubt for every contributor | CERN-OHL-W for hardware, a separate name rule, a notice on each drawing | **Design it now**; a maintainer decides | None |
| **Spares that owners can make** | Waiting for one supplier; makers who [will not release drawings](https://www.aopa.org/news-and-media/all-news/2024/january/09/aircraft-maintenance-owner-produced-parts) | A repair sheet for each simple part, plus a list of ordinary shop parts | **Design it now** for low-risk parts | None |
| **Water rules from public text** | Part of a paid standard | A checklist from the free 2016 rules | **Share the work** with the [rule checklist](6-design-tools-data-standards.md) | Unknown; fixes hull volume |
| **Add-on equipment, such as the [warning unit](4-avionics-controls-software.md)** | A full TSO | Get it approved with the aircraft first; sell to others later | Design it later | About -3 kg, from that report |
| **Dated public disclosures** | Others patenting our ideas later | Reviewed drawings in a free archive | Design it later; needs a lawyer and a maintainer | None |
| **Our own propeller, approved with the aircraft** | A certified propeller maker | Only if the aircraft counts as Level 1 and low-speed | Design it later | Unknown |
| **Small sister aircraft under MOSAIC** | A type certificate | A light amphibian with up to four seats | Design it later | None for this aircraft; it may not carry cargo for hire |
| **Certified engines and propellers** | Nothing worth bypassing | Only mounts and cowls are ours | **Buy it** | None |
| **Transponder, beacon, rafts, belts** | Nothing worth bypassing | Only brackets and stowage are ours | **Buy it** | None |

**The propeller exception.** On a [Level 1, low-speed aircraft](https://www.law.cornell.edu/cfr/text/14/23.2400), engines and propellers may be approved with the aircraft, under a standard the FAA accepts. Level 1 means [one passenger or none](https://www.law.cornell.edu/cfr/text/14/23.2005). A pure freighter might fit. Our [certification report](../certification-path.md) advises Level 4 instead, so that people can be carried later. Buy the first propellers, and ask this question once contact is approved.

## Latest status of the rules

- **Part 23, for normal aircraft:** the government's version list shows [no change to the rule text since 9 December 2022](https://www.ecfr.gov/api/versioner/v1/versions/title-14.json?part=23). The accepted ways to comply were renewed on [18 November 2026](https://www.federalregister.gov/documents/2026/11/18/2026-23525/accepted-means-of-compliance-airworthiness-standards-normal-category-airplanes).
- **Seaplanes:** that notice says the main systems standard does **not** cover flotation. It accepts the older rules 23.751, 23.755 and 23.757, which are [free to read](https://www.govinfo.gov/content/pkg/CFR-2016-title14-vol1/xml/CFR-2016-title14-vol1-part23.xml). The notice names amendment 23-63, so confirm that the free copy matches it.
- **MOSAIC, for light-sport aircraft:** its aircraft rules took effect on [24 July 2026](https://www.govinfo.gov/content/pkg/FR-2025-07-24/html/2025-13972.htm). They allow [four seats, a 61-knot stall and 250 knots](https://www.law.cornell.edu/cfr/text/14/22.100), and set no weight limit. A standard for water operation is [on the accepted list](https://www.federalregister.gov/documents/2026/07/16/2026-14298/accepted-consensus-standards-for-light-sport-category-aircraft-airplane-glider-powered-lift-and). Paid cargo stays reserved for normal aircraft.
- **Europe:** Amendment 6 of its small-aircraft rules was listed in April 2026 (search result only). We could not open it.

## What happened to others

| Project | What happened | Lesson |
|---|---|---|
| **Tidepool Loop**, an insulin-dosing app | Grew from freely shared volunteer work. A nonprofit submitted it, and the US [cleared it in January 2023](https://www.tidepool.org/blog/tidepool-loop-has-received-fda-clearance). That post said it was not yet available for use | Open work can pass a safety regulator when one organisation takes responsibility |
| **Zodiac CH 601 XL**, sold ready-made and as a kit (not open source) | Wings failed in flight: [seven accidents, 11 deaths](https://www.aviationpros.com/home/press-release/10396968/airplane-type-ntsb-recommended-to-be-grounded-involved-in-another-fatal-accident) by November 2009. Changes were compulsory for factory aircraft, but only requested for home-built ones | A warning must reach every copy. **This is the strongest reason for change control** |
| **Rutan home-built plans** | A builder's group reports [more than 15,000 plan sets](https://eaa.org/airventure/eaa-airventure-news-and-multimedia/eaa-airventure-news/eaa-airventure-oshkosh/07-26-2017-want-to-fly-a-rutan-homebuilt-rafe-says-now-you-can) for one design, then sales stopped, partly over [liability](https://www.aopa.org/news-and-media/all-news/1994/december/pilot/ez-does-it) | Success brings legal exposure |
| **MakerPlane**, an open two-seat aircraft | A [scale model flew in 2014](https://en.wikipedia.org/wiki/MakerPlane). We found no full-size flight. The [cockpit display software](https://makerplane.org/) continues | Small useful modules outlast a whole-aircraft plan |
| **Dynon D-10**, a cockpit display without a TSO | The FAA approved fitting it [in 2016](https://www.aopa.org/news-and-media/all-news/2017/march/30/faa-ready-for-next-step-in-simplifying-certification) | Lower-risk equipment has a lighter route |

## Who is responsible when many people copy it

- **For certified aircraft:** nobody may build new ones without [holding the certificate or a licence from its holder](https://www.law.cornell.edu/cfr/text/14/21.6), plus production approval. That agreement must be [written and acceptable to the FAA](https://www.law.cornell.edu/cfr/text/14/21.55). So an open file licence alone does not let anyone build a certified copy.
- **The holder's duties:** report listed failures [within 24 hours](https://www.law.cornell.edu/cfr/text/14/21.3) of confirming them, [design fixes](https://www.law.cornell.edu/cfr/text/14/21.99), and keep [only current, approved drawings](https://www.law.cornell.edu/cfr/text/14/21.137) in the factory.
- **If the holder disappears:** the FAA [declined to store drawings](https://www.govinfo.gov/content/pkg/FR-2025-07-24/html/2025-13972.htm) from light-sport makers that close. A public archive would keep ours available, though somebody must still take over the duties.
- **New in Europe:** a [product liability law](https://cms.law/en/int/publication/the-new-eu-product-liability-directive-eu-2024-2853) applies from December 2026. It treats files that drive a 3D printer or cutting machine as products. Free **software** made outside business is exempt. We could not tell whether free **hardware files** are. *Solution:* publish drawings and studies now, and hold back full-size machine files until a lawyer answers.

## Licences, names and export

Our [legal report](../funding/7-legal-and-open-source.md) covers these at length. Reading the licence text adds four points:

- [CERN-OHL-W](https://raw.githubusercontent.com/spdx/license-list-data/main/text/CERN-OHL-W-2.0.txt) makes anyone who shares a changed design add the date and a short description (3.3b). That is a free start on change control.
- It licenses the contributors' own patents (7.1), and ends for anyone who sues over the design (7.2). It gives **no protection from other people's patents** (6.1).
- It cannot require a safety review. The [open hardware definition](https://oshwa.org/resources/open-source-hardware-definition/) does let us demand a different name or version number on changed copies. Keep the project name and a "reviewed release" mark outside the open licence.
- **Export:** posting civil design files openly takes them [outside the main US rules](https://www.law.cornell.edu/cfr/text/15/734.7). Military-list items differ, and that list names [folding tail booms and some folding wings](https://www.law.cornell.edu/cfr/text/22/121.1). Ask before drawing either.

## Best three opportunities

1. **The route list.** Sort all 16 groups in the [weight list](../../../data/airframe/equipment-diet.csv) into the five routes. *Free test:* two people sort them separately. Pass: they agree on at least 15 of 16, and every row links to a rule that was opened. This shows which custom parts are worth drawing.
2. **A locked release for one part.** Use the cargo board from the [cargo report](5-cargo-and-ground-gear.md): drawing, material, limits, checks, file fingerprints and a fault notice. *Free test:* change one number in each of 10 copies and leave 10 alone. Pass: a script finds all 10 changed copies and flags none of the others. It does not prove the part is strong.
3. **The licence and name pack.** Draft it for the maintainers to decide. *Free test:* assign every tracked file (599 today) to one licence or to "not ours". Pass: none left over, none with two answers, and every outside file is in the [source log](../../../data/source-log.csv).

## Making spares: the limits

An [FAA legal memo from 1993](https://vb.taylorcraft.org/filedata/fetch?id=148529) (a copy on an owners' forum) says an owner "produces" a part by helping control its design, manufacture or quality. Supplying the drawings counts; merely ordering the part does not. The part must match the approved design, and this covers your own aircraft only. Start with covers, brackets and seals. Leave out wing joints, control parts and anything with a fixed service life.

## What to keep buying

Engines, propellers, transponder, position broadcast, beacon, rafts, life jackets, belts and standard bolts. The proof for these is already paid for. One new turboprop needed [23 engines and 8,000 test hours](../certification-path.md).

## What we could not check

- The FAA and EASA sites refused automated access, so FAA circulars and orders, Europe's newest text and its Amendment 6 are unread. We did not work around this.
- The official text of the European liability law came back empty. We used a law firm's summary.
- Real prices and waiting times for a TSO, a PMA or a type certificate. We found no source good enough to quote.
- Whether the FAA would accept an open licence as the "licensing agreement" in its [PMA rule](https://www.law.cornell.edu/cfr/text/14/21.303). *Next step:* write the question now, and send it only if a maintainer approves.
- Rules outside the US and Europe, and court cases on open hardware.
