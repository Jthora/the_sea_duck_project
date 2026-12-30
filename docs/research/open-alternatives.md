# Open alternatives to four patents

*Research report. Started 2026-12-29 16:27 CST, finished 2026-12-29 16:35 CST. Later corrections are in [decisions](../decisions.md).*

This is research, not legal advice. **Every route below needs a patent lawyer's check.**

## Short answer

| Patent | Status shown by Google Patents | Recommended open route |
|---|---|---|
| Textron tail | Active; 8th-year fee paid 2023 | Fins on booms that grow from the wing |
| Wave hulls | Active; 4th-year fee paid late, 2023 | One stepped hull with small floats under the wing |
| Leader float | **Lapsed 19 Aug 2018, fees unpaid** | V-shaped bottom with a pointed step |
| Robinson wheels | Active; granted 2025, first fee not yet due | Wheels that fold into closed wells in the hull sides |

Our concept already follows the first three, except that its step is straight. It has no wheels yet, and they need the most care: Robinson owns two related US patents that also reach retractable wheels.

A claim lists required features. A design normally infringes only if it has them all, though a [close substitute can count](https://www.law.cornell.edu/wex/doctrine_of_equivalents), so we try to leave out several. Unsourced benefits and drawbacks are our estimates. "Ours" means the [concept script](../../models/concept/concept.py).

## 1. Textron: fins beside a rear cargo door

[US 9,162,748](https://patents.google.com/patent/US9162748B2/en), independent claims 1 and 4.

| Required | Ours |
|---|---|
| Fuselage with a rear opening and cargo door | Planned, not drawn |
| Two fins "attached to the fuselage" | No. They stand on booms, 3.5 m either side of centre |
| Tailplane joining both fins | Yes |
| A member each side of the door that "extends into" the fin and runs down to near the fuselage bottom | No |
| Claim 4 adds wings, and members fixed to a frame | Wings only |

Uncertain: whether fins joined through booms and wing count as equivalent. Blending booms into the hull would bring us closer.

| Alternative | Left out | Why it could be better | Drawback | Older work |
|---|---|---|---|---|
| **A. Boom tail** | Fins on the fuselage; shared members | Tail loads bypass the ramp opening | Booms may flutter | [Lockheed, filed 1940](https://patents.google.com/patent/US2367538A/en); [Nord, 1956](https://patents.google.com/patent/US2752114A/en) |
| B. H-tail: tailplane on the fuselage, fins at its tips | Fins on the fuselage | No booms, less wetted surface | Propeller wake can shake the fins | The patent itself says the V-22 has one |

*Digital test:* weight and flutter in a beam model. *Physical test:* shake a flexible model.

*Family:* the [European patent](https://patents.google.com/patent/EP2709902B1/en) shows as lapsed in Germany, Britain and Italy; a French fee was paid in July 2025. Its claim is broader, but still needs fuselage-mounted fins.

## 2. Wave: three or more hulls

[US 10,532,812](https://patents.google.com/patent/US10532812B2/en), independent claim 1.

| Required | Ours |
|---|---|
| Fuselage, wing, controls and engine | Yes |
| "At least three hulls", all "directly attached to the fuselage" | No. One hull; two floats hang from the wing |
| Each hull gives either separate front or separate rear support | No. One hull does both |
| A front planing hull ending "just aft and adjacent" of the balance point | Partly. Our step is there, but the hull continues |
| Rear hull shallower than the front | Partly. Our rear body is higher |
| No front surface in line with a rear one | No. Ours are in line |

Uncertain: whether wing floats count as hulls. Side hulls would bring us closer.

| Alternative | Left out | Why it could be better | Drawback | Older work |
|---|---|---|---|---|
| **A. One stepped hull, wing floats** | Three attached hulls; separate, offset supports | Fewest joints; simple to print | Step spray can hit the rear body and cause pitching | [NACA TN 504](https://ntrs.nasa.gov/citations/19930081263), 1934, with a 15,000 lb example |
| B. Same hull, retractable flap as the step | Same | Steady landings in NACA's model tests; estimated landing run cut from 2,100 to 1,100 ft | Moving part in salt water | [NACA RB 4B08](https://ntrs.nasa.gov/citations/19930093021), 1944 |
| C. Front hull with floating booms | Booms join the wing, not the fuselage | Booms resist rolling | Closest to the claim, and [too narrow for our ramp](../decisions.md) | [NACA RM L9B04](https://ntrs.nasa.gov/citations/19930085938), 1949 |

*Digital test:* flotation, roll stability and spray clearance. *Physical test:* tow A and B at one scale and weight.

*Family:* no foreign member is listed. The [next fee](https://www.law.cornell.edu/uscode/text/35/41) is due in July 2027, with six months' grace.

## 3. Leader: flat-bottomed float

[US 8,807,478](https://patents.google.com/patent/US8807478B2/en), independent claims 1 and 13.

| Required | Ours |
|---|---|
| Aircraft with fuselage, wing and a float | Yes, if a hull counts as a "float" |
| Front bottom "planar in a left-to-right" direction | No. Ours is a V of about 19° |
| Rear bottom with a rudder | None drawn |
| Step at or ahead of a line sloping back under 10° from the rearmost balance point | Unknown until the balance range is set |
| Claim 13 adds a narrowing flat surface beside two hollow-curved ones | No |

*Family:* three related US patents also show as lapsed; no foreign member is listed. Owners can ask to [pay late](https://www.law.cornell.edu/uscode/text/35/41) after an unintentional delay, so a lawyer should confirm nothing is pending.

| Alternative | Left out | Why it could be better | Drawback | Older work |
|---|---|---|---|---|
| **A. V-bottom, pointed step** | Flat front surface | Softer impacts; less high-speed resistance than conventional hulls in NACA tests | Going from 15° to 25° of V raised planing resistance | [NACA TN 551](https://ntrs.nasa.gov/citations/19930081350), 1936 |
| B. Steer by unequal propeller thrust | Rudder in the float bottom | One less part to foul | Weak with one engine stopped; add a small thruster | Not searched |

*Digital test:* impact pressure and resistance at 15°, 20° and 25°. *Physical test:* drop printed panels, then tow models.

## 4. Robinson: fixed wheels with a deflector

[US 12,187,415](https://patents.google.com/patent/US12187415B2/en), independent claims 1, 2 and 9.

| Required | Ours |
|---|---|
| Flying boat with wheels | Planned, not drawn |
| **Fixed** wheels ("single position" in claim 2) | No. Our working choice is retractable |
| A water-riding deflector ahead of the wheel | None drawn |
| Deflector and wheel **move together** | None drawn |
| Claim 2 adds side sponsons (stub hulls) carrying the wheels | None drawn |

**Related patents, both shown active:**
- [US 10,214,283](https://patents.google.com/patent/US10214283B2/en): a wheel poking through a hinged water-riding shell that moves with it, retractable or not.
- [US 10,730,612](https://patents.google.com/patent/US10730612B2/en): claim 1 covers main wheels mounted in "water-riding shoes" on both sides of the hull, with a deflector ahead. It needs neither fixed wheels nor a moving shell.

So retraction is not enough. We should also avoid wheels in side shoes or floats, and wheels that poke through a shell.

| Alternative | Left out | Why it could be better | Drawback | Older work |
|---|---|---|---|---|
| **A. Wheels fold into closed hull-side wells** | Fixed gear; deflector; shoes | Clean in air and water | Weight, seals, and water landings with wheels down; fit a warning | [Loening, 1930](https://patents.google.com/patent/US1759652A/en) shows wheels beside a central float and allows a boat body |
| B. Fixed wheel in a central hull pocket, behind a rigid housing | Moving deflector; side shoes | No retraction to fail; cheap | Drag, and heavy load on one point | [Loening, 1927](https://patents.google.com/patent/US1617816A/en) |
| C. Bolt-on beaching wheels | Wheels in flight | Lightest; suits a water-only prototype | No runway landings | [Catalina](https://en.wikipedia.org/wiki/Consolidated_PBY_Catalina) |
| D. Wheels fold into the top of side sponsons, behind a flush closed door | Deflector; fixed gear | Sponsons replace the wing-tip floats and hold sealed cells. [Studied here](../../analysis/AP-012_hydrogen-flotation/README.md) | About 0.36 m² of drag. Calling the sponson a "shoe" is a real risk | [Expired 1987 patent](https://patents.google.com/patent/US4691881A/en): sponsons that hold wheels and fuel |

*Digital test:* weight, drag and well flooding. *Physical test:* cycle a printed quarter-scale well in salt water.

*Family:* a [Canadian patent](https://patents.google.com/patent/CA3014242C/en) is shown active, with a fee paid in February 2026. The related pair also has one, CA 2,924,133.

## Could older work limit these claims?

Possibly. Leads:
- **Robinson:** Loening 1927 has a fixed wheel in a hull with a housing partly ahead of it, and is not on the reference lists we saw. [Boeing, 1932](https://patents.google.com/patent/US1874570A/en) puts wheels in side float stubs. Neither shows a deflector that moves with the wheel.
- **Wave:** NACA RM L9B04 is close but joins its booms to the nacelles.
- **Textron:** Lockheed and Nord support our route but lack fuselage-mounted fins.

## Where a patent applies

Patents are national. In the US, [making, using, offering, selling or importing](https://www.law.cornell.edu/uscode/text/35/271) a patented thing without permission infringes. Ocean flying changes nothing where the aircraft is built, sold or based.

Visiting aircraft get an exception. [Paris Convention Article 5ter](https://www.wipo.int/wipolex/en/text/288514) covers aircraft of other member countries that enter "temporarily or accidentally". The [US version](https://www.law.cornell.edu/uscode/text/35/272) requires equal treatment from the aircraft's home country, and use only for the aircraft's own needs. [Chicago Convention Article 27](https://www.mcgill.ca/iasl/files/iasl/chicago1944a.pdf) also limits patent seizures and claims. None covers building or selling there. How long "temporary" lasts is a lawyer's question.

**Publishing files has its own risk.** The same US law reaches anyone who "actively induces" infringement, and some suppliers of parts. This requires [knowledge that the acts infringe](https://www.law.cornell.edu/supct/html/10-6.ZO.html), but deliberately looking away can count, and we have now read these patents. So publish build files only for the chosen alternatives, name patented arrangements by number, and have a lawyer review any kit or build guide.

## What to draw and publish

1. Boom tail and ramp: three views, and a section showing ramp frame and fins kept separate.
2. Hull lines: three V angles, straight and pointed steps, the flap, and wing-float mounts.
3. Wheel wells: folding path, doors, drains and seals, plus the central wheel.
4. Ramp seal and inner door, with variations.
5. Test results, including failures.

Put each in a dated, tagged repository release and in [Technical Disclosure Commons](https://www.tdcommons.org/).

**Decide first:**
- *Do we want any patent ourselves?* Publishing starts a [one-year US clock](https://www.law.cornell.edu/uscode/text/35/102). [Europe](https://www.epo.org/en/legal/epc/2020/a54.html) counts our own publication against us, with narrow exceptions. [WIPO's table](https://www.wipo.int/export/sites/www/scp/en/national_laws/grace_period.pdf) shows one year in Japan but only narrow exceptions in China and India. We suggest publishing, unless there is something we would pay to defend.
- *Which licence, and who are the authors?*
- *Where will the first aircraft be built?* That decides whose patents matter.
- *Has a lawyer read the drawings?*

## Not checked

- USPTO's own fee records. Google's are second-hand. A person can look up applications 13/699,998, 14/273,480, 13/667,874 and 15/556,590.
- Espacenet, court cases, and arguments made during examination, which can narrow a claim.
- Other patents that might cover the alternatives.
- Full NACA texts. We read abstracts of TN 504 and TN 551; RM L9B04 comes from our [earlier report](me-1a/3-patents-certification-market.md).
- Performance: no alternative has been modelled or tested.
