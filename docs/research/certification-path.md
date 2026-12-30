# From prototype to certified aircraft: the certification path

*Research report. Last edited 2026-12-29 14:54 CST. Later corrections are in [decisions](../decisions.md).*

Checked 2026-12-29 against eCFR text current to 2026-12-11. This is orientation for a small team new to aircraft engineering, not legal advice.

**How to read this.** "Rule" means what the regulation says. "Our reading" means our interpretation for this design: a US-designed twin-engine, twin-boom amphibious cargo flying boat. Section numbers link to the current rule.

**Source limit.** When this report was written, faa.gov refused automated access, so no FAA web page, order or advisory circular (AC) was opened directly. The rules come from eCFR and the Federal Register, which are official. Where an AC is named, the name comes from another document we did open. **Update, later on 2026-12-29:** faa.gov now opens. The ACs, orders and AI pages named below still need to be read and this report updated.

## Short answer

> **Updated on 2026-12-29.** The main design is now [15 to 17 tonnes under Part 25](../decisions.md). Points 1 and 2 describe the smaller reference aircraft. The [operating rules report](operating-rules.md) adds that 6,000 and 7,500 lb are US lines. In Ecuador, any paid flight above 5,700 kg takeoff weight uses the airline rules, which includes the smaller aircraft.

1. **Fly prototypes as experimental (research and development), then certify under Part 23 normal category at or below 19,000 lb.** Buy already-certified engines and propellers.
2. **Stay under 6,000 lb payload capacity if possible, and never exceed 7,500 lb by accident.** Payload, not only takeoff weight, decides which operating rules apply (section 2).
3. **A Part 23 airplane can reach the Galápagos with stops, but the nonstop flight probably pushes the design into Part 25.** Our [sizing tool](../../tools/sizing/sea_duck_sizing.py) puts its typical case, 1,000 kg of cargo via Guayaquil, at 8,249 kg (about 18,200 lb). Even its best nonstop case is 26,979 kg. (Updated after a reference weight in the tool was corrected.)
4. **The 2025-26 MOSAIC rule does not provide a shortcut for this mission.** It removed the light-sport weight limit but does not allow cargo for hire.
5. **Printing the airframe is legally possible today, but printed primary structure has almost no civil precedent.** It is the largest certification risk in the plan after new engines.

## 1. The realistic pathways

| Path | What the rule allows | Cargo and humanitarian use | Fit |
|---|---|---|---|
| Experimental: R&D ([21.191](https://www.ecfr.gov/current/title-14/section-21.191)(a)) | Testing new design concepts and equipment | Only for its stated purpose; no carriage for hire that needs an operator certificate ([91.319](https://www.ecfr.gov/current/title-14/section-91.319)(a)) | **Prototype stage** |
| Experimental: showing compliance ([21.191](https://www.ecfr.gov/current/title-14/section-21.191)(b)) | Flights to prove compliance for a type certificate | Same limits | **Certification test stage** |
| Experimental: exhibition ([21.191](https://www.ecfr.gov/current/title-14/section-21.191)(d)) | Air shows, film, and flights to and from them | Aid flights are not exhibition | Publicity only |
| Experimental: amateur-built ([21.191](https://www.ecfr.gov/current/title-14/section-21.191)(g)) | The major portion must be built by people doing it solely for their own education or recreation | Same limits | Poor: a factory-printed or company-built aircraft does not match that wording |
| Primary category ([21.24](https://www.ecfr.gov/current/title-14/section-21.24)) | One naturally aspirated engine, up to 2,700 lb (3,375 lb for seaplanes), four seats | n/a | **Excluded**: we have two engines |
| Light-sport after MOSAIC ([22.100](https://www.ecfr.gov/current/title-14/section-22.100), [21.190](https://www.ecfr.gov/current/title-14/section-21.190)) | Up to four seats, 61-knot stall, 250-knot maximum level speed, unpressurized; no weight or engine-number limit | For hire: only towing, flight training and listed aerial work ([91.327](https://www.ecfr.gov/current/title-14/section-91.327)) | Not a cargo path; possible for a small sibling aircraft |
| Special class ([21.17](https://www.ecfr.gov/current/title-14/section-21.17)(b)) | For nonconventional aircraft with no existing standards; FAA picks suitable criteria | Depends on the criteria | Unlikely: a crewed twin flying boat already fits Part 23 or 25 |
| Restricted category ([21.25](https://www.ecfr.gov/current/title-14/section-21.25)) | Special purposes, including firefighting, oil spill response, search and rescue, and "carriage of cargo incidental to the owner's or operator's business" | No persons or property for hire ([91.313](https://www.ecfr.gov/current/title-14/section-91.313)(c)); only essential people aboard | Interesting niche, see below |
| **Part 23 normal** ([23.2005](https://www.ecfr.gov/current/title-14/section-23.2005)) | 19 passengers or fewer **and** 19,000 lb or less | Standard airworthiness certificate; can be used for hire by a certificated operator | **Recommended** |
| Part 25 transport ([25.1](https://www.ecfr.gov/current/title-14/section-25.1)) | Transport category airplanes | Full airline-type use | Second-generation aircraft |

**MOSAIC, in detail.** The [final rule](https://www.federalregister.gov/documents/2025/07/24/2025-13972/modernization-of-special-airworthiness-certification) says it sets no maximum weight for any light-sport class and does not prohibit any number of engines. But the FAA also says it interprets "aerial work" as work with the same departure and destination points and no property of another aboard. *Our reading:* that rules out delivering someone else's aid supplies for pay. The aircraft certification parts took effect July 24, 2026, and [accepted standards](https://www.federalregister.gov/documents/2026/07/16/2026-14298/accepted-consensus-standards-for-light-sport-category-aircraft-airplane-glider-powered-lift-and) followed.

**Restricted category, in detail.** *Our reading:* an aid group moving its own goods might fit "incidental" cargo. It would still be barred from hire, limited over densely populated US areas ([91.313](https://www.ecfr.gov/current/title-14/section-91.313)(e)), and in need of foreign permission. Treat it as a fallback, or as a firefighting variant.

**Humanitarian customers expect more than an airworthiness certificate.**
- The World Food Programme [aviation policy](https://executiveboard.wfp.org/document_download/WFP-0000141100) commits to ICAO standards and the UN aviation standards (AVSTADS), and keeps a list of pre-approved air operators. The AVSTADS document itself refused access.
- *Our reading:* plan for a standard certificate, a certificated operator, and a full safety file. An experimental aircraft will not be a routine aid aircraft.

**Pending changes.** We found no proposal to change the 19,000 lb limit. A [June 2026 proposal](https://www.federalregister.gov/documents/2026/06/26/2026-12922/transport-airplane-and-propulsion-certification-modernization) would modernize Part 25, including rules for people carried on all-cargo airplanes. We found no final version.

## 2. What the weight and payload lines change

| Line | Rule | Effect on us |
|---|---|---|
| 12,500 lb takeoff weight | "Large aircraft" means more than 12,500 lb ([1.1](https://www.ecfr.gov/current/title-14/section-1.1)) | Pilot in command needs a type rating ([61.31](https://www.ecfr.gov/current/title-14/section-61.31)(a)). Part 91 Subpart F applies outside common carriage ([91.501](https://www.ecfr.gov/current/title-14/section-91.501)), including overwater survival and radio gear |
| 19,000 lb takeoff weight | Upper limit of Part 23 ([23.2005](https://www.ecfr.gov/current/title-14/section-23.2005)) | One pound more means Part 25, or restricted category |
| 6,000 lb payload capacity | Without common carriage, 6,000 lb or more falls under Part 125 ([119.23](https://www.ecfr.gov/current/title-14/section-119.23), [125.1](https://www.ecfr.gov/current/title-14/section-125.1)) | An aid group flying its own standard-certificated aircraft could need an operating certificate, even without charging |
| 7,500 lb payload capacity | On-demand all-cargo flights are limited to 7,500 lb or less ([110.2](https://www.ecfr.gov/current/title-14/section-110.2)) | Above it, common-carriage cargo becomes a "supplemental" operation under Part 121 ([119.21](https://www.ecfr.gov/current/title-14/section-119.21)) |
| Part 121 | A new type must be certificated under Part 25 ([121.157](https://www.ecfr.gov/current/title-14/section-121.157)(h)) | A Part 23 airplane with more than 7,500 lb payload capacity cannot do that work |

**"Payload capacity" is not the cargo you load.** Without a certified maximum zero fuel weight, [110.2](https://www.ecfr.gov/current/title-14/section-110.2) calculates it from takeoff weight minus empty weight, fixed equipment, required crew, oil and a minimum fuel load. Room we would normally use for fuel therefore counts as payload. *Our estimate, from the sizing tool's empty-weight trend:* a 17,500 lb Sea Duck has about 6,100 lb left for crew, fuel and cargo, and a 19,000 lb one about 6,700 lb. That is close enough to the 6,000 lb line to cross it even when carrying only 1,000 kg (2,205 lb) of cargo. **Set a maximum zero fuel weight** (the heaviest the aircraft may be before fuel is added) that keeps payload capacity below 6,000 lb.

**Surprise: 12,500 lb is no longer a design line in Part 23.** Airplanes are now sorted by passenger seats and speed ([23.2005](https://www.ecfr.gov/current/title-14/section-23.2005)): Level 1 (0-1 passengers), Level 2 (2-6), Level 3 (7-9), Level 4 (10-19). "Low speed" means 250 knots or less calibrated airspeed and Mach 0.6 or less.

*Our reading:* an all-cargo version could qualify as Level 1 or 2, with much lighter requirements. That would be a trap if the aircraft must later carry evacuees or a medical team. **Design to Level 4 from the start** and ask the FAA early how it would count loadmasters and medics.

## 3. Part 23 requirements that will shape this design

Part 23 states goals. How you meet a goal is a "means of compliance", which the FAA must accept ([23.2010](https://www.ecfr.gov/current/title-14/section-23.2010)). The current list is the FAA's [November 18, 2026 notice](https://www.federalregister.gov/documents/2026/11/18/2026-23525/accepted-means-of-compliance-airworthiness-standards-normal-category-airplanes) accepting ASTM F3264-25, with changes. It says the list suits traditional airplanes and that novel designs may need something different. ASTM standards are paid documents; we did not read their text.

| Topic | Rule text, shortened | Accepted means | Our reading |
|---|---|---|---|
| Water loads | Find loads from taxi, takeoff, landing and handling in normal and adverse attitudes ([23.2220](https://www.ecfr.gov/current/title-14/section-23.2220), [23.2210](https://www.ecfr.gov/current/title-14/section-23.2210)) | F3116/F3116M-24 and F3331-18(2023), Aircraft Water Loads | Sizes the hull bottom, wing joint and boom roots. Lower stall speed and a sharper hull V help |
| Buoyancy | 80% more buoyancy than needed to float maximum weight in fresh water; must stay afloat without capsizing after likely flooding ([23.2310](https://www.ecfr.gov/current/title-14/section-23.2310)) | **Not covered by F3061.** The FAA says to use former 23.751, 23.755 and 23.757, or propose your own | Fixes hull volume and bulkheads on day one |
| Spray and handling | Controllable during taxi, takeoff and landing on water ([23.2155](https://www.ecfr.gov/current/title-14/section-23.2155)); powerplant must account for foreign objects and operating conditions ([23.2400](https://www.ecfr.gov/current/title-14/section-23.2400)(c)) | F3173/F3173M-24 | The word "spray" is gone from Part 23. The former 23.239 is still a good target: no blocked pilot view, no damaged propellers |
| Engine-out climb | Level 4: 2% gradient at 400 ft, gear up, approach flaps ([23.2120](https://www.ecfr.gov/current/title-14/section-23.2120)(b)). Level 3 low-speed: 1%. Level 1-2 low-speed not meeting crashworthiness rules: 1.5% at 5,000 ft in cruise setup | F3179/F3179M-24a | Usually sizes the engines, so use 2%. Part 25 asks 2.4% for twins ([25.121](https://www.ecfr.gov/current/title-14/section-25.121)(b)) |
| Flutter | No flutter, control reversal or divergence at any speed in or sufficiently beyond the design envelope, including after critical failures ([23.2245](https://www.ecfr.gov/current/title-14/section-23.2245)) | F3093/F3093M-24e1 | Twin booms and a joined tail add flexible modes. Budget a ground vibration test and a flutter flight test |
| Fatigue | Inspections or procedures to prevent structural failure; Level 4 must detect damage before failure ([23.2240](https://www.ecfr.gov/current/title-14/section-23.2240)) | F3115/F3115M-23e1, with FAA changes, plus others | Salt water plus water impact is a harsh cycle. Leave access to every hull bay |
| Corrosion | Protect every part, provide drainage and ventilation ([23.2255](https://www.ecfr.gov/current/title-14/section-23.2255)) | See the notice | Drives material choice and drain layout |
| Cargo restraint | Contents must not shift or hit occupants; compartment built for maximum load ([23.2270](https://www.ecfr.gov/current/title-14/section-23.2270)(e)) | F3083/F3083M-25, F3061/F3061M-25 | A small vehicle is one concentrated mass. Design floor, tie-downs and a barrier around it |
| Emergency exit and ditching | Rapid evacuation; ditching is excluded only for Levels 1-2 and single-engine Level 3 ([23.2315](https://www.ecfr.gov/current/title-14/section-23.2315)) | F3083/F3083M-25, F3061/F3061M-25 | Put usable exits above the flooded waterline. A rear ramp may be under water |
| Bird strike | Level 4 windshield must resist a 2 lb bird at maximum approach flap speed ([23.2320](https://www.ecfr.gov/current/title-14/section-23.2320)(b)) | F3061/F3061M-25 | Part 25 is much harder: 4 lb bird on the airplane ([25.571](https://www.ecfr.gov/current/title-14/section-25.571)(e)) and 8 lb on the tail ([25.631](https://www.ecfr.gov/current/title-14/section-25.631)) |
| Icing | Only if you ask for icing approval: safe operation, matching stall warning, and a way to detect and exit worse icing ([23.2540](https://www.ecfr.gov/current/title-14/section-23.2540), [23.2165](https://www.ecfr.gov/current/title-14/section-23.2165)) | F3061/F3061M-25, F3120/F3120M-24 | Can be postponed, but leave space and power for it |
| System failures | Catastrophic failures must be extremely improbable ([23.2510](https://www.ecfr.gov/current/title-14/section-23.2510)) | F3230-25 | Covers gear position, flaps, trim and any automation |

**The old seaplane rules are the best free design guide.** The [2016 edition of Part 23](https://www.govinfo.gov/content/pkg/CFR-2016-title14-vol1/xml/CFR-2016-title14-vol1-part23.xml) contains former 23.521-23.537 (water loads) and these buoyancy rules:
- 23.755: a hull airplane of 5,000 lb or more must stay afloat with **any two adjacent compartments flooded**.
- 23.757: a fully submerged auxiliary float must give a righting moment of at least 1.5 times the upsetting moment.
- 23.527: the step landing load factor may not be less than 2.33.

Part 25 has similar seaplane rules ([25.521](https://www.ecfr.gov/current/title-14/section-25.521), [25.755](https://www.ecfr.gov/current/title-14/section-25.755), [25.239](https://www.ecfr.gov/current/title-14/section-25.239)). They add engine failure on the water and a five-minute engines-off drift.

**Advisory circulars to obtain by hand:** AC 23-8C (flight test; it covers water operations), AC 23.1309-1E (system safety), AC 23.1419-2D (icing) and AC 23.2010-1 (proposing a means of compliance). The first three are named in the [2016 Part 23 rule](https://www.federalregister.gov/documents/2016/12/30/2016-30246/revision-of-airworthiness-standards-for-normal-utility-acrobatic-and-commuter-category-airplanes), which cites the last as AC 23.2010. We did not verify which AC revisions are current for flutter, fatigue or composites.

## 4. The process, step by step

The [FAA and Industry Guide to Product Certification](https://gama.aero/wp-content/uploads/The-FAA-and-Industy-Guide-to-Product-Certification-Third-Edition.pdf) (2017) lists five phases: conceptual design, requirements definition, compliance planning, implementation and post-certification.

| Step | What happens | Who must act |
|---|---|---|
| Early meetings | Explain the concept, novel features and team | Applicant and FAA |
| Application ([21.15](https://www.ecfr.gov/current/title-14/section-21.15)) | Form, three-view drawing, basic data. Lasts 3 years for Part 23, 5 for transport, unless a longer period is approved ([21.17](https://www.ecfr.gov/current/title-14/section-21.17)(c)) | Applicant |
| Certification basis ([21.17](https://www.ecfr.gov/current/title-14/section-21.17)) | The exact list of rules, at the application date, plus special conditions ([21.16](https://www.ecfr.gov/current/title-14/section-21.16)) | **FAA decides** |
| Issue papers | Formal record of open issues. The G-1 paper records the certification basis | FAA and applicant |
| Project-specific certification plan (PSCP) | Who proves what, how, and when | Both agree |
| Conformity inspection ([21.33](https://www.ecfr.gov/current/title-14/section-21.33), [21.53](https://www.ecfr.gov/current/title-14/section-21.53)) | Proof that the test article matches the drawings. Applicant signs a statement of conformity | Applicant inspects and signs; FAA or designee checks |
| Compliance data ([21.20](https://www.ecfr.gov/current/title-14/section-21.20)) | Analysis and test reports, plus a signed statement of compliance | Applicant shows; **FAA or designee finds** |
| Flight test ([21.35](https://www.ecfr.gov/current/title-14/section-21.35)) | Certification flights, then reliability flights: 150 hours, or **300 hours with a turbine engine type not previously used in a certificated aircraft**. Low-speed Levels 1-2 are exempt from the reliability flights | Qualified pilot supplied by applicant ([21.37](https://www.ecfr.gov/current/title-14/section-21.37)); FAA |
| Type certificate ([21.21](https://www.ecfr.gov/current/title-14/section-21.21)) | Approves the design | **FAA** |
| Production certificate ([21.135](https://www.ecfr.gov/current/title-14/section-21.135)-[21.150](https://www.ecfr.gov/current/title-14/section-21.150)) | Approves the factory's quality system | **FAA**; named accountable manager; safety management system (Part 5) |
| Airworthiness certificate ([21.183](https://www.ecfr.gov/current/title-14/section-21.183)) | Approves each individual aircraft | FAA or designee |

**G-2 papers.** We could not open the FAA order that defines them. From general knowledge, the G series covers project-wide topics such as compliance. Confirm this with the FAA.

**Designees.** Designated engineering representatives (DERs) may approve engineering data within set limits ([183.29](https://www.ecfr.gov/current/title-14/section-183.29)). Other designees handle inspections and certificates ([183.31](https://www.ecfr.gov/current/title-14/section-183.31), [183.33](https://www.ecfr.gov/current/title-14/section-183.33)). An organization designation authorization (ODA) gives a company unit delegated functions ([183.41](https://www.ecfr.gov/current/title-14/section-183.41)). *Our reading:* a small new team should hire consultant DERs and not plan on getting an ODA.

**What software or AI cannot do.**
- *By rule:* act as a designee, make the FAA's compliance finding, issue a certificate, serve as the flight test pilot, or be the accountable manager. These roles belong to people, organizations or the FAA.
- *In practice (our reading):* sign for conformity, judge test safety, accept residual risk, or be the only check on a safety calculation.
- *AI can help with:* requirement tracking, drafting, design studies, test planning and finding errors. A qualified person must check anything used as compliance evidence, and analysis tools need validation against tests.

## 5. Software and autonomy

**Conventional software and electronics**
- **DO-178C** (software) is recognized through AC 20-115D, and **DO-254** (electronic hardware) through AC 20-152A, according to [RTCA](https://www.rtca.org/do-178/).
- **ARP4754B** (aircraft and system development) and **ARP4761A** (safety assessment) are the matching SAE documents. The FAA referred to them in its [2024 system safety rule](https://www.federalregister.gov/documents/2024/08/27/2024-18511/system-safety-assessments) for Part 25. For Part 23, the accepted list uses ASTM F3230-25.
- *Our reading:* the more dangerous a failure, the more evidence is required. Full-authority autopilot in takeoff or landing would be near the top.

**Machine learning in flight-critical functions**
- **FAA:** we found no final FAA rule or accepted means of compliance for machine learning in flight-critical functions. FAA-sponsored [research from July 2026](https://rosap.ntl.bts.gov/view/dot/92476/dot_92476_DS1.pdf) studied an AI runway-alignment system. It covers only networks trained by supervised learning and says "much work remains". It is a contractor report, not policy. The FAA's own AI pages were blocked, so check them.
- **EASA:** its [September 2026 paper](https://www.icao.int/sites/default/files/APAC/Meetings/2026/2026%20DGCA61/Agenda%20Item03-Aviation%20Safety/61-DP-03-06_EASA_EASA-APPROACH-TO-ARTIFICIAL-INTELLIGENCE-IN-AVIATION.pdf) describes levels from 0 (no decision link) to 3 (little or no real-time human intervention). [NPA 2025-07](https://www.easa.europa.eu/document-library/notices-of-proposed-amendment/npa-2025-07) is a proposal; comments closed March 10, 2026. A draft [Concept Paper Issue 03](https://www.easa.europa.eu/newsroom-and-events/news/easa-releases-latest-issue-its-concept-paper-artificial-intelligence) followed in June 2026. We found no final decision.

**Automatic landing: approved, with limits.** [Garmin Autoland](https://www.garmin.com/en-US/blog/aviation/garmin-autoland-achieves-faa-certification-for-general-aviation-aircraft/) was FAA certified in May 2020 on the Piper M600. It is an emergency system. When choosing a runway it requires a GPS approach with sideways and vertical guidance. Garmin reports [more than 2,500 equipped aircraft](https://www.garmin.com/en-US/blog/aviation/garmin-autoland-offers-added-confidence-to-pilots-and-passengers-in-more-than-2500-aircraft/). Its [first real emergency use](https://theregister.com/2025/12/24/autocomms/) was on December 20, 2025.

**Automatic takeoff: still being approved.** Embraer applied in December 2021 for a system that rotates the airplane automatically. The FAA [proposed special conditions](https://www.federalregister.gov/documents/2026/10/27/2026-21907/special-conditions-embraer-sa-model-erj-190-400-airplane-embraer-enhanced-takeoff-system) only in October 2026. Pilots still steer on the runway.

**Automatic water landing: we found no approved precedent.** *Our reading:* open water has no published approach, and waves, boats and debris change constantly. Start with pilot advice (wave height, landing direction, obstacle warnings). Add automatic control later, with a simple independent monitor and a pilot who can always take over. Reserve wiring, sensor locations and actuator space now.

## 6. New propulsion

- **Rule:** in Part 23, each engine and propeller must be type certificated. The exception is Level 1 low-speed airplanes, where they may be approved with the airplane ([23.2400](https://www.ecfr.gov/current/title-14/section-23.2400)(b)). Engines use Part 33 ([33.1](https://www.ecfr.gov/current/title-14/section-33.1)); propellers use Part 35 ([35.1](https://www.ecfr.gov/current/title-14/section-35.1)).
- **Rule:** when existing rules do not fit a novel feature, the FAA writes special conditions ([21.16](https://www.ecfr.gov/current/title-14/section-21.16)).
- **Example:** ZeroAvia applied for its electric engine in May 2024. [Final special conditions](https://www.federalregister.gov/documents/2026/03/18/2026-05281/special-conditions-zeroavia-inc-model-za601-electric-engines) came in March 2026. That is 22 months to settle the extra rules, not to finish certification.
- **Example:** the new GE Catalyst turboprop needed [23 engines, 190 component tests and 8,000 hours](https://www.geaerospace.com/news/press-releases/catalyst-turboprop-engine-achieves-faa-certification) before approval in February 2025. The [Beechcraft Denali](https://en.wikipedia.org/wiki/Beechcraft_Denali), designed around it, was first aimed at certification in 2019. Service entry is now [expected in 2027](https://www.ainonline.com/aviation-news/business-aviation/2026-07-21/beechcraft-denali-entry-service-slips-2027).

**Why a new engine in a new airframe is riskier (our reading).** Each program waits for the other. An engine problem changes weight, balance, cooling, vibration and performance, so airframe tests must be repeated. You also cannot easily tell which one caused a fault. Test new propulsion on an already-proven aircraft, and make the first Sea Duck fly on certified turboprops.

## 7. Certifying a largely 3D-printed airframe

**"Additive manufacturing" (AM) is not a separate category.** No Part 23 or Part 25 section is written specifically for it. The normal rules apply, and the applicant must prove the printed material is consistent.

**The same applies to resized designs.** *Our reading:* taking an existing aircraft's shape and scaling it creates a new type design. Loads, stiffness, flutter speeds and skin buckling do not scale together, and the old approval does not carry over. The original data may also be proprietary. Use old aircraft for comparison and starting geometry, then prove the new one from the beginning.

### Rules that apply

| Rule | What it says |
|---|---|
| [23.2260](https://www.ecfr.gov/current/title-14/section-23.2260) | Processes must produce consistently sound structure. A process needing close control must follow an **approved process specification**. Design values must be **statistical** and reflect how critical the part is |
| [23.2265](https://www.ecfr.gov/current/title-14/section-23.2265) | Extra safety factors where strength is uncertain or varies because of manufacturing or inspection |
| [23.2240](https://www.ecfr.gov/current/title-14/section-23.2240) | Prevent failures from foreseeable strength loss; Level 4 must detect damage in time |
| [25.603](https://www.ecfr.gov/current/title-14/section-25.603), [25.605](https://www.ecfr.gov/current/title-14/section-25.605) | Materials proven by experience or test and made to approved specifications. **Each new fabrication method must be substantiated by a test program** |
| [25.613](https://www.ecfr.gov/current/title-14/section-25.613) | Single load path: 99% of material must beat the design value, with 95% confidence. Redundant structure: 90%, with 95% confidence |
| [25.571](https://www.ecfr.gov/current/title-14/section-25.571) | Damage tolerance, including manufacturing defects |
| [25.621](https://www.ecfr.gov/current/title-14/section-25.621) | Casting factors. This is written for castings, not prints, but shows how the FAA treats a variable process: extra factors, full surface inspection and X-ray |
| [21.31](https://www.ecfr.gov/current/title-14/section-21.31)(b) | Materials and processes are part of the approved type design |
| [33.15](https://www.ecfr.gov/current/title-14/section-33.15), [35.17](https://www.ecfr.gov/current/title-14/section-35.17) | Material rules for engines and propellers |

### Current guidance

- **EASA** [CM-S-008 Issue 04](https://www.easa.europa.eu/sites/default/files/dfu/cm-s-008_issue-04_final_0.pdf) (September 2025) is the clearest regulator document. Its formal policy covers only early engagement and **parts of no or low criticality**. It expects a step-by-step move toward critical parts and says it is not a final position. Its table puts parts that directly affect safe flight in Class A, the highest.
- **FAA:** AC 33.15-3 (2023) covers powder-bed printing of **engine parts**. We found no equivalent AC for airframe structure. EASA's memo also cites a 2021 FAA memo for transport airplane parts, given to individual applicants.
- **Industry:** the [AIA guidance, 2025 revision](https://www.aia-aerospace.org/wp-content/uploads/2025-Recommended-Guidance-for-Certification-of-AM-Components.pdf), is the most practical document. It names 23.2260, 25.603-type rules and [21.137](https://www.ecfr.gov/current/title-14/section-21.137), and adds fatigue data for critical parts. It is not FAA policy.

### How a strength number is earned

1. **Freeze the recipe:** feedstock, machine model, settings, build direction, heat treatment and surface finish.
2. **Qualify the machines,** each tied to its serial number.
3. **Print and break many test pieces** from multiple builds. Calculate a statistical "allowable" for the bulk material.
4. **Convert it to a "design value"** for real features such as thin walls, holes, rough surfaces and joints. AIA says simple test pieces may not represent the part.
5. **Test upward:** coupons, details, joints, sub-assemblies, then a full airframe.

The metals handbook MMPDS has a separate volume for process-dependent metals. EASA says its AM values need "further showing" before use, meaning you must prove they apply to your factory.

### Fatigue, damage and inspection

- **Expect fatigue to govern.** EASA's [supplement](https://www.easa.europa.eu/en/downloads/142439/en) warns that parts normally limited by static strength could become fatigue-critical. Causes include trapped pores, incomplete fusion, rough surfaces and direction-dependent strength.
- **Test the effects of defects.** Print parts with known flaws and show how they grow. Assume some flaws are missed.
- **Inspection must be proven.** AIA lists X-ray, CT, ultrasonic and penetrant methods. It warns that lack of fusion and micro-cracks can be hard to detect, and rough surfaces can give false signals.
- **If it cannot be inspected, do not make it a single load path (our reading).** Avoid sealed lattices in critical parts. Give printed structure crack-stopping joints and alternate load paths. One continuous printed hull has nowhere for a crack to stop.
- **Test in salt water.** Fatigue data from dry, polished samples will not represent the hull.

### Flying precedent

- **Boeing 787:** printed titanium structural components by Norsk Titanium, with [FAA certification work completed in February 2017](https://www.aerospacetestinginternational.com/news/industry-news/norsk-titanium-to-deliver-worlds-first-faa-approved-3d-printed-structural-titanium-components-to-boeing.html), according to the companies.
- **Airbus A350:** larger printed titanium parts [in the cargo door surround](https://www.airbus.com/en/newsroom/stories/2026-01-how-airbus-is-pioneering-aircraft-manufacturing-with-titanium-3d-printing) (January 2026). Airbus calls this phase exploratory, with wings and landing gear a longer-term aim.
- **We found no type-certificated airplane whose wing, hull or tail is mainly printed.**

### How production approval treats a printing factory

**Rule:** there is no special "printing factory" approval. The factory works under a production certificate, either its own or as a controlled supplier ([21.137](https://www.ecfr.gov/current/title-14/section-21.137)(c)). The FAA may inspect supplier facilities ([21.140](https://www.ecfr.gov/current/title-14/section-21.140)). The holder must immediately report changes that may affect conformity ([21.150](https://www.ecfr.gov/current/title-14/section-21.150)). In Europe, EASA says adopting printing is typically a significant change to a production approval.

**What the factory would have to demonstrate (our reading, using [21.137](https://www.ecfr.gov/current/title-14/section-21.137) and the AIA guidance):**

1. Every machine is qualified on delivery, on installation, for the material, and for the part.
2. Every machine, **and every factory site**, makes statistically equivalent material. The same file on another machine is not automatically the same part.
3. Powder, wire or resin is traceable, clean, and controlled when reused.
4. Build files, software versions and settings are locked. Any change triggers review and perhaps new tests.
5. Test specimens are printed with production builds and tracked for drift.
6. Inspection reliably finds the smallest flaw that matters.
7. Interrupted builds and repairs have approved rules. Rejected parts are made unusable.
8. Operators are trained, records are kept, and one accountable manager has authority.
9. A full-size airframe from the **production** process passes static and fatigue tests.

**Practical approach.** Print tooling, models, ducts and brackets first. Then print secondary structure, then redundant primary fittings. Keep a conventional metal or composite option for the wing spar, boom roots and hull bottom until the data exist. Changing the process after certification is a design change, so choose what will be printed before the certification basis is set.

## 8. Overwater and international flight

**ETOPS (extended operations, meaning long flights far from an airport with one engine out)**

| Operating rule | Limit for a twin | Consequence |
|---|---|---|
| Part 91 | We found no ETOPS limit in Part 91 | Good planning is still essential |
| Part 135 | More than 180 minutes from an adequate airport, at one-engine speed, needs approval ([135.364](https://www.ecfr.gov/current/title-14/section-135.364)). Appendix G requires a **transport category** airplane and compliance with [25.1535](https://www.ecfr.gov/current/title-14/section-25.1535) | **A Part 23 twin cannot get this approval, even for cargo.** The all-cargo exception is only for more than two engines |
| Part 121 | 60 minutes without approval ([121.161](https://www.ecfr.gov/current/title-14/section-121.161)) | Part 25 airplane needed anyway |

*Our reading:* 180 minutes at an assumed 150 knots is 450 nautical miles from an adequate airport. The Guayaquil-Galápagos leg (about 640 nautical miles) would stay within that. The nonstop flight needs a route-by-route check. Being able to land on water does not remove the airport requirement.

**Survival equipment**
- **Large airplanes under Part 91** ([91.509](https://www.ecfr.gov/current/title-14/section-91.509)): beyond 50 nautical miles from shore, a life preserver or flotation device for each person. Beyond 30 minutes or 100 nautical miles, whichever is less: lighted life preservers, enough rafts, flares, a survival radio, a lifeline and survival kits. [91.511](https://www.ecfr.gov/current/title-14/section-91.511) adds duplicate radios and navigation.
- **Part 135** ([135.167](https://www.ecfr.gov/current/title-14/section-135.167)): beyond 50 nautical miles from shore ([1.1](https://www.ecfr.gov/current/title-14/section-1.1)), lighted life preservers, equipped rafts and a survival-type emergency locator transmitter.
- *Our reading:* meet all of this on every version, even where not required.

**Foreign permission**
- **Treaty text:** the [Chicago Convention](https://en.wikisource.org/wiki/Convention_on_International_Civil_Aviation) requires a certificate of airworthiness for international flight (Article 31). Other countries must recognize it only if it meets international minimum standards (Article 33). Aircraft whose certificates list shortfalls need permission from each country entered (Article 40).
- **US rule:** follow local rules when in another country ([91.703](https://www.ecfr.gov/current/title-14/section-91.703)).
- *Our reading:* get written permission from **every** country before flying an experimental or restricted aircraft there. This includes planned diversion countries.
- **Ecuador:** the [overflight application](https://www.gob.ec/dgac/tramites/emision-permisos-sobrevuelo) asks for registration, airworthiness certificate, insurance and maximum takeoff weight. We found no published route for foreign experimental aircraft and did not verify Galápagos water-landing or national park permits.
- **Uncrewed flight:** needs special permission from each country (Article 8).

## 9. Published cost and time

Reliable figures are scarce. Companies rarely publish certification cost separately from design, factory and marketing cost. Dates below run from public launch, so real work began earlier.

| Program | Similarity | Time | Published cost |
|---|---|---|---|
| Cessna SkyCourier | Twin turboprop freighter, existing engine family | [November 2017](https://aopa.org/news-and-media/all-news/2020/may/18/first-flight-cessna-skycourier) to [March 2022](https://media.txtav.com/211907-the-next-big-thing-in-flight-has-arrived-cessna-skycourier-twin-utility-turboprop-earns-faa-type-certification); over 2,100 test hours, three aircraft | None found |
| Dornier Seastar, original | **Closest match:** 10,141 lb twin-turboprop composite flying boat, [certificated to FAR 23 commuter rules](https://www.easa.europa.eu/de/downloads/22412/en) | [First flew 1984](https://www.flightglobal.com/business-aviation/dornier-seawings-confident-of-seastar-certification-this-year/161964.article); none delivered | [$150 million invested by 2008, another $150 million needed for full production](https://ainonline.com/aviation-news/business-aviation/2008-10-07/dornier-amphib-splashes-down-nbaa) |
| Dornier Seastar, new version | Same | Relaunched 2016, flew 2020, certification still "this year" in [February 2025](https://www.flightglobal.com/business-aviation/dornier-seawings-confident-of-seastar-certification-this-year/161964.article); completion not confirmed | [€150 million investment](https://www.flightglobal.com/business-jets/2018/11/dornier-seawings-speeds-seastar-cd2-with-e150-million-investment/) |
| AVIC AG600 | Large amphibian; airframe and engines developed in China | [2009 to 2025](https://english.www.gov.cn/news/202504/20/content_WS68046629c6d0868f4e8f1e74.html) | None found |
| Kestrel turboprop | Single engine; the source reports a delayed program | n/a | [$175 million estimate](https://aopa.org/news-and-media/all-news/2013/july/31/kestrel-delayed) to certify and reach positive cash flow |

A magazine commentary put even a light Part 23 design at [about $100 million](https://www.flyingmag.com/pilots-places-pilots-adventures-more-part-23-time-change/).

**Our reading:** think in hundreds of millions of dollars and roughly 5 years for an experienced company with proven engines. Ten or more years is realistic for a new team with a flying boat, printed structure or new engines. This is judgment, not a quotation.

The Seastar data sheet is a useful warning list. Its special conditions covered fatigue and damage tolerance, lightning, propeller ice, **hull water detectors**, emergency flotation and bird strike.

## 10. The ladder

| Stage | Purpose | Evidence needed to leave |
|---|---|---|
| **1. Small uncrewed model** (under 55 lb, flown under [107.1](https://www.ecfr.gov/current/title-14/section-107.1) within sight, [107.31](https://www.ecfr.gov/current/title-14/section-107.31)) | Water handling, spray, stability | Repeatable takeoffs and landings in scaled waves; no uncontrolled porpoising; measurements match predictions; written list of scaling limits |
| **2. Ground and material proof** | Reduce risk before anyone flies | Tank or towing tests; wind tunnel or validated simulation; first material allowables; tested boom, wing and hull joints; early FAA meeting; requirements frozen |
| **3. Crewed demonstrator** (experimental R&D; possibly reduced size; certified engines) | Prove flying and water handling | Static test to agreed loads; ground vibration test; independent safety review; flutter clearance; engine-out and water envelope explored over open or thinly populated areas ([91.305](https://www.ecfr.gov/current/title-14/section-91.305)) |
| **4. Conforming prototypes** (experimental, showing compliance) | Earn formal credit | Agreed certification basis and PSCP; frozen processes; conformity records; full static and fatigue articles; flooding tests; FAA permission to begin its tests |
| **5. Type and production approval** | Legal product | All compliance findings closed; flight and reliability tests done; manuals accepted; type and production certificates issued |
| **6. Humanitarian service, then growth** | Safe use, then the wider aircraft family | Certificated operator; trained crews; route and foreign approvals; reliability data. Only then add automatic water landing, new engines or a Part 25 version |

Do not carry aid cargo in stages 1-4. Those flights exist to find faults.

## 11. Ten rules for the design requirements on day one

1. **Weight:** maximum takeoff weight 19,000 lb or less, with a target of 17,500 lb at first design freeze. Weight will grow.
2. **Payload:** use a certified maximum zero fuel weight to keep payload capacity below 6,000 lb unless the team deliberately accepts Part 125.
3. **Level:** design to Part 23 Level 4, even if the first version carries only cargo.
4. **Engine failure:** at least 2% climb at maximum weight, hot day included, plus control if an engine fails on the water.
5. **Flotation:** 80% reserve buoyancy, and afloat and upright with any two adjacent hull compartments flooded. Fit water detectors.
6. **Water loads:** design for a stated wave height, landing speed and hull angle. Keep spray away from propellers, inlets and windshield.
7. **Structure:** no single hidden crack or failed joint may cause loss of the aircraft. Every critical part must be inspectable, including printed ones.
8. **Flutter:** treat booms, tail and wing as one flexible system, with failures and full or empty fuel and cargo.
9. **Powerplant and automation:** certified engines and propellers first. The pilot can always override automation, and no safety case may depend on machine learning.
10. **Evidence:** every requirement has a number, a rule reference, a test method and a named responsible person. Every material and print setting is traceable.

Survival gear for the longest route, salt-water drainage and exits above the flooded waterline should be written in as fixed equipment, not options.

## Still open

- FAA advisory circulars, orders, AI pages and the MOSAIC page need checking by hand.
- Ask the FAA: how all-cargo crew count toward certification level, what means of compliance it accepts for hull flooding, and what it expects for printed primary structure.
- Obtain the ASTM F44 standards, especially F3331 (water loads), F3115 (durability) and F3093 (flutter).
- Confirm Part 36 noise requirements ([36.1](https://www.ecfr.gov/current/title-14/section-36.1)) once weight and engine type are fixed.
- Confirm with an aviation attorney which operator certificate an aid group would need.
