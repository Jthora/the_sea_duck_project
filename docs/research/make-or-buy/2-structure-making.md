# Make or buy: the airframe and how it is made

*Research report. Started 2026-12-29 20:54 CST, finished 2026-12-29 21:03 CST. Later corrections are in [decisions](../../decisions.md).*

**We can design most of the airframe's parts, joints and tooling ourselves, but we should buy the raw materials.** What pays is avoiding factories: large jigs, pressure ovens and private material-test programmes. Few of these ideas remove weight. Our 6,200 kg empty weight already counts on about [438 kg saved by carbon parts](../airframe-think-tank/7-integration.md), so the most useful job is making that saving believable.

Two findings change our plans:

- **Free design data now exists for vacuum-infused carbon.** Dry cloth is laid in a mould and a vacuum pulls the resin through, so no pressure oven is needed. A [public report from October 2025](https://www.wichita.edu/industry_and_defense/NIAR/Documents/NCAMP/Syensqo_EP2400_and_Teijin_NCF-NCP-RP-2024-009_Rev-10.21.25.pdf) gives strengths that support the 0.40% stretch limit we had only assumed.
- **That carbon must be cured at 180 °C.** Common plastics from small printers soften well below that (our judgement, to be checked for each plastic), so our plan to lay carbon straight on printed tiles does not suit this material. Print the master shape, then make the hot mould from it.

> **Corrected by the [skeptic](8-skeptic.md):** the public carbon strength is 212 MPa hot and damp, where AP-008 assumed 260. That adds about 37 kg. The main claims of US 11,858,661 have now been read, and leaving out the scan, spare material and backed cutter avoids them.

## What to do with each item

Cargo effects are our estimates, compared with today's 6,200 kg design. "Now" means useful design work can start today with free tools. Every patent route **needs a patent lawyer's check**.

| Item | What we avoid | Our open design | Verdict | Cargo effect | What an authority still needs |
|---|---|---|---|---|---|
| **Sheet-metal kit located by its own holes** | Large jigs; Boeing's method, now expired | Parts drilled from one shared model, so that lining up the holes sets the shape | Design it now | About 0 kg | Hole and shape inspection, joint tests |
| **Vacuum-infused carbon parts** | Pressure ovens; our own basic material tests | Wing, boom and tail panels in the published cloth and resin | Design it now, buy the material | 0 kg new; protects about 438 kg | Proof that our shop matches the data, then joint, damage, salt and full-part tests |
| **Pressed-groove webs and bulkheads** | Dozens of riveted stiffeners | One sheet with rounded grooves, bent on an ordinary press brake | Design it now | +15 kg (5 to 30) | Buckling, fatigue and corrosion tests |
| **Moulds from printed masters** | Nickel-steel moulds; one large printer | Small printers make a master in tiles; a heat-resistant mould is cast from it | Design it now | 0 kg | Records of mould shape and temperature |
| **Workshop pack** | One factory making everything | Part file, inspection sheet, test strip and identity number for every part | Design it now | 0 kg | An approved quality system that controls every supplier |
| **Open joint book** | Brand-name fasteners where plain ones work | Standard solid rivets and bolts, with tested spacing rules | Design it now | 0 kg, or a small loss | Approved joint strengths and our own joint tests |
| **Folded stringers and frames** | Private extrusion shapes and die charges | Z, hat and channel shapes folded from sheet, with printed press blocks | Design it now | Unknown | Proof that bends do not crack, and heat-treatment records |
| **Wing struts and end fittings** | Special streamlined tube | Standard tube with a light fairing and a mid-length brace | Design it now | Unknown | Buckling, fatigue and one-strut-failed checks |
| **Jig measurement by camera** | Laser tracker and licensed software | Printed targets, a camera and [MicMac](https://github.com/micmacIGN) | Share the work | 0 kg | Calibration traceable to a standard |
| **Panel strength software** | Paid sizing programs | Add our test cases to [panels](https://github.com/saullocastro/panels), TACS and CalculiX | Share the work | Finds savings; makes none itself | Checked results for each use |
| **Aluminium and glass laminate** | The GLARE product; its basic patent has expired | Thin aluminium and glass layers where cracks grow | Design it later | Unknown | A full material programme |
| **Cargo floor panels** | Nothing worth avoiding | Use plain edges and bolts, so that any approved panel fits | Buy it | Making 2 mm plate instead costs about 32 to 36 kg | The maker's data, plus our load and fire tests |
| **Fibre, resin, film glue, primer and sealant** | Nothing worth avoiding | Specify by published standard and allow two suppliers | Buy it | 0 kg | Certificates, storage and process records |
| **Current metal strength handbook** | Its price, for early work only | Use free MIL-HDBK-5J now and buy MMPDS later | Buy it later | 0 kg | Current approved design values |

## The best three

### 1. A sheet-metal kit that needs no large jig

Computer-controlled machines drill matching holes in every part. When the holes line up, the assembly has the right shape. Boeing patented this for [fuselages in 1992](https://patents.google.com/patent/US5560102A/en) and [wings in 1997](https://patents.google.com/patent/US6314630B1/en). Google Patents lists both as expired, along with [two](https://patents.google.com/patent/US6808143B2/en) [later ones](https://patents.google.com/patent/US8695219B2/en). A newer [Boeing patent](https://patents.google.com/patent/US11858661B2/en) on scanning a panel and machining extra material to fit is active, so we leave that step out.

Small aircraft kits already work this way. Van's estimates [2,000 to 2,200 hours](https://www.vansaircraft.com/time-to-build/) for its older kits and 1,000 to 1,300 for its most modern matched-hole kit. They are different aircraft, so only part of the difference comes from the holes.

It suits many small workshops, with one trap. A 3 m aluminium part drilled at 30 °C and another drilled at 15 °C will differ by about 1.0 mm (our sum, using a textbook 23 millionths per °C). Every drilling file must therefore be corrected for part temperature.

- **Free test:** model a 3 m boom section made by three workshops, with random hole errors of 0.1 mm and temperatures from 10 to 35 °C.
- **Pass mark:** in 99% of 1,000 trials, holes meet within 0.25 mm after temperature correction and the outside shape is within 1.5 mm. If it fails, drill small pilot holes and finish them at assembly.

### 2. Infused carbon with published strengths

NCAMP, a shared materials programme at Wichita State University, [publishes data that the FAA and EASA accept](https://www.wichita.edu/industry_and_defense/NIAR/research/ncamp.php). A builder repeats a smaller set of tests instead of starting from nothing.

We divided the published strength of an equal-direction laminate with an open hole, squeezed, by its stiffness. These "B-basis" strengths are ones that 90% of samples should beat, with 95% confidence.

| Condition | Strength | Stiffness (average) | Stretch at failure |
|---|---|---|---|
| Room temperature | 300 MPa | 55.0 GPa | 0.55% |
| 82 °C, dry | 230 MPa | 53.9 GPa | 0.43% |
| 82 °C, damp | 212 MPa | 52.1 GPa | **0.41%** |

Our assumed limit was 0.40%, which leaves almost nothing spare when hot and damp. Dents, thick parts, bolted joints and sea water are separate questions. The data also fixes the process: the [published instructions](https://www.wichita.edu/industry_and_defense/NIAR/Documents/NCAMP/NPS_82401_Rev-EP2400_VARTM_10.20.25.pdf) infuse at 121 °C and cure at 180 °C for two to three hours. A cooler cure would lose the claim to these numbers.

The basic infusion patents, [Seemann's](https://patents.google.com/patent/US4902215A/en) and [Boeing's low-pressure version](https://patents.google.com/patent/US7334782B2/en), are listed as expired. Newer ones may cover details.

- **Free test:** resize the wing, booms and tail in AP-008 with these values and a 1.5 safety factor.
- **Pass mark:** the four structure groups stay within 5% of the weight used for the 6,200 kg design. If not, publish the lost cargo and compare an all-metal wing.

### 3. Pressed grooves instead of riveted stiffeners

A NASA programme found that [grooved and tubular aluminium panels](https://ntrs.nasa.gov/citations/19750022530) weighed 25 to 30% less than the best stiffened sheet. That figure belongs to double-sheet tubes under light loads. Single grooved sheets were "highly efficient" at very low loads but bent out of shape at their ends. The parts were formed on a standard press brake. NACA also found that [beams with corrugated webs](https://ntrs.nasa.gov/citations/19930084553) could beat ordinary ones over a wide range of loads.

We would use single sheets inside the hull, where grooves add no air drag. Our 15 kg assumes about 20% off bulkheads and similar webs. If the wing also had to be metal, the saving might reach 50 kg (15 to 85).

Three Boeing and Textron patents limit the shapes:

- [US 11,794,422](https://patents.google.com/patent/US11794422B2/en), active, claims a grooved sheet with a closed groove end joined to a base panel. Use **one sheet with no base panel**.
- [US 10,994,823](https://patents.google.com/patent/US10994823B2/en) claims flared and bow-tie grooves. It lapsed in 2025 but might be revived. Use straight grooves of constant width.
- [US 12,214,857](https://patents.google.com/patent/US12214857B2/en), active, covers carbon damage-containment boxes with grooved sides. We use metal webs.

- **Free test:** first repeat three of NASA's published panel tests in CalculiX. Then compare one hull bulkhead, grooved against riveted.
- **Pass mark:** failure loads within 10% on average, then at least 10% less weight at equal strength.

## What to keep buying

- **Floor panels.** The maker lists one freighter panel at [3.45 to 3.69 kg/m²](https://www.thegillcorp.com/product/gillfab-5065/) (search summary). Plain 2 mm aluminium is 5.56 kg/m², and our hold floor is about 17 m². Aluminium honeycomb corrodes if salt water gets in, so ask for a non-metal core.
- **Glue, primer and sealant.** Their value is in batch control and years of exposure tests. Older US rules allowed a critical glued joint only with [extra features that stop it opening, a load test of every part, or an inspection that proves its strength](https://www.govinfo.gov/content/pkg/CFR-2014-title14-vol1/xml/CFR-2014-title14-vol1-sec23-573.xml). Keep bolts in the main joints.
- **Metal sheet, rivets and bolts.** Buy certified stock. We design where they go.

## Many workshops, one responsible builder

Current rules require [approved process instructions and statistically tested strengths](https://www.law.cornell.edu/cfr/text/14/23.2260). The company holding production approval must also [control every supplier](https://www.law.cornell.edu/cfr/text/14/21.137). Volunteers can make masters, press blocks and practice parts now. Flying parts would need workshops inside that system. People, not software, should choose where sections split, because of the [Divergent patents](../../decisions.md).

## Not checked

- FAA web pages refused automated access, so its circulars on materials, composites and glued joints are unread. EverySpec refused a download, so we have not checked rivet values in MIL-HDBK-5J.
- Whether today's authority would accept MIL-HDBK-5J values for a new aircraft. Plan on buying MMPDS.
- NCAMP's equivalence test list and its price, and salt-water ageing of this carbon.
- MicMac matched commercial software at [finding targets in simulated images](https://isprs-archives.copernicus.org/articles/XLVIII-2-W7-2024/89/2024/isprs-archives-XLVIII-2-W7-2024-89-2024.pdf). We found no test on an aircraft jig.
- Heat limits and wear of printed press blocks. The sources we found were a maker's guide and papers we could not open.
- Official patent office records, foreign patents, and newer patents on hole-located assembly and infusion.
- No strength model was run for this report.
