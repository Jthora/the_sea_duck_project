# Make or buy: what did the seven reports get wrong?

*Research report. Started 2026-12-29 21:10 CST, finished 2026-12-29 21:17 CST. Written by an AI agent; no person has checked it. Later corrections are in [decisions](../../decisions.md).*

## Short answer

**Most of the 20 claims we tested hold. The cargo gains are the weak part, because several of them recover the same kilograms.** On a 30 °C day the aircraft loses about 390 kg of cargo to slow climbing. A better propeller figure, stronger engines, a longer wing and a careful engine inlet each win back that same loss, so their gains cannot be added.

Four corrections matter most:

1. **Buy the cargo boards.** A plastic pallet of the same size [weighs 5.9 kg, carries 1,200 kg and costs £32.50 before tax](https://www.ajproducts.co.uk/p/plastic-pallet-90218-90216). Three of them give the full 57 kg gain with nothing to design. Check how they burn before flying with them.
2. **The wheel-leg gain is measured from the wrong weight.** The 6,200 kg aircraft holds about 645 kg for wheels and legs, not 460 kg.
3. **An active engine-inlet patent was missed.** [US 11,536,196](https://patents.google.com/patent/US11536196B2/en) has no size limits in its main claims, so changing proportions does not avoid it.
4. **Nobody studied the hull bottom,** though the hull is the heaviest structure group.

## The 20 claims

"Holds" means that we opened the source or repeated the sum and could not break it. It does not mean the part would work.

| # | Claim | Result | What we found |
|---|---|---|---|
| 1 | Propeller factor is 0.81 to 0.85, not 0.74 | **Needs a change** | We repeated it from [NASA's code](https://github.com/OpenMDAO/Aviary) at 2.69 m. Narrower or flatter blades give 0.74 to 0.78, and the 2.60 m propeller we could buy gives 0.75 to 0.84. The answer depends on a blade width that nobody has |
| 2 | 1% of inlet pressure costs 100 kg on a hot day | Holds, with a condition | Our rerun gives 100 kg at a factor of 0.74, and nothing at 0.82 or with PT6A-65B engines. The 1.9% power loss per 1% was not rechecked |
| 3 | A propeller is approved with the PT6A-65B | Holds | The [certificate](https://mt-propeller.com/userdata/STC/stc_download/FAASA04459NY.pdf) covers the Beech 1900. In our rerun at 2.60 m the aircraft climbs at 2.8% and keeps 46% spare thrust, if the factor is 0.74. It needs about 0.69, and NASA's method gives 0.69 to 0.82 at that power, so narrow blades leave little spare |
| 4 | Our wheel legs gain 0 to 130 kg | **Needs a change** | See below |
| 5 | The folded wheel can close its own opening | Holds | [Grumman's expired claims](https://patents.google.com/patent/US1859624A/en) 10, 11, 15 and 16 say so. The 10 to 25 kg is unverified |
| 6 | One wavelength avoids the wheel-warning patent | Holds | [Claims 1 and 11](https://patents.google.com/patent/US9586694B2/en) both need two. The [older patent](https://patents.google.com/patent/US6927702B2/en) shows as expired |
| 7 | The 1965 vane layout clears the inlet patent | **Needs a change** | It addresses US 11,066,996 only. See "Patents nobody mentioned" |
| 8 | Public carbon data supports our 0.40% stretch limit | Holds | The [report](https://www.wichita.edu/industry_and_defense/NIAR/Documents/NCAMP/Syensqo_EP2400_and_Teijin_NCF-NCP-RP-2024-009_Rev-10.21.25.pdf) gives 212 MPa hot and damp, where AP-008 assumes 260. Our rerun with the lower strength and stiffness adds only 37 kg, or 3%. Dents and joints remain open |
| 9 | Grooved webs without a base panel avoid Boeing's patent | Holds | Both [main claims](https://patents.google.com/patent/US11794422B2/en) need a base panel. NASA's 25 to 30% saving is real, but the 15 kg is unverified |
| 10 | Parts located by their own holes are free to use | Holds | The [1992 patent](https://patents.google.com/patent/US5560102A/en) shows as expired. We read the [newer one](https://patents.google.com/patent/US11858661B2/en): every main claim needs a scan, spare material and a cutter with a backing device. Leave those out |
| 11 | Design our own cargo boards | **Wrong verdict** | Buy them. The weight gain is real when cargo would otherwise fly on wooden pallets |
| 12 | A plain net avoids the active net patent | Holds | [Claims 1, 9 and 10](https://patents.google.com/patent/US8475097B2/en) all need tearing webbing. The report missed claim 9 |
| 13 | Ramps without stands avoid the ramp patent | Holds | [Claims 1, 8 and 15](https://patents.google.com/patent/US8448278) all need a stand |
| 14 | 1,190 kg at the rear edge tips the empty aircraft | **Needs a change** | We get 1,160 kg with one list of part positions and 990 kg with the other. So 1,000 kg could tip it. The tail prop is essential |
| 15 | Parts can be approved with the aircraft | Holds | [14 CFR 21.8](https://www.law.cornell.edu/cfr/text/14/21.8) lists this route |
| 16 | We must buy an approved engine and propeller | Holds | [23.2400(b)](https://www.law.cornell.edu/cfr/text/14/23.2400) excepts only slow aircraft with one passenger or none |
| 17 | Older detailed rules can show compliance | Holds | [AC 23.2010-1](https://www.faasafety.gov/files/events/SO/SO35/2021/SO35105695/AC_23_2010-1.pdf), paragraph 6.1, "where applicable" |
| 18 | Free older rules cover flotation | Holds for 2024 | The [2024 notice](https://www.govinfo.gov/content/pkg/FR-2024-05-29/html/2024-11596.htm) accepts them at amendment 23-63. The November 2026 notice refused automated access, so that part is unverified |
| 19 | The FAA accepts the free metal handbook's values | Unverified | The FAA page refused access. The circular is for large aircraft |
| 20 | Wiring savings are already counted | **Needs a change** | Only in the 2032 version. The 6,200 kg aircraft still holds 314 kg for electrics and 145 kg for avionics, not 191 and 100 |

**More on wheel legs (4).** The [weight code](../../../analysis/AP-010_light-airframe/members.py) starts from 639 kg. The earlier skeptic took off 94 kg and added 100 kg for wide legs. Our legs come to about 325 kg by calculation, so the gap is 320 kg on paper. Real aircraft are heavier: at our weight, the Metro II's share gives 430 kg, so about 200 kg is a more believable upper limit. The [equipment report](../airframe-think-tank/5-equipment-diet.md) warned that such savings may reappear in the hull or wing. **Count zero until a real leg has been predicted correctly.**

## The same kilograms, counted twice

Cargo over 300 nm on a 30 °C day, from our rerun of [AP-013](../../../analysis/AP-013_card-gains/README.md):

| Propeller factor | PT6A-60A | Same, 3% inlet loss | PT6A-65B | 27 m wing |
|---|---|---|---|---|
| 0.74 | 728 kg | 428 kg | 1,033 kg | 1,065 kg |
| 0.78 | 1,006 kg | 696 kg | 1,033 kg | 1,065 kg |
| 0.82 | 1,115 kg | 960 kg | 1,033 kg | 1,065 kg |

**If the factor is 0.80 or more, the stronger engines carry less cargo than today's.** They would still give more margin. Other overlaps:

- **Wheel doors** are 28 kg of the 325 kg leg sum. Their gain comes on top of that sum, but not on top of a figure taken from real aircraft.
- **Loose ramps** appear in two reports, at 0 to 15 kg and 0 to 50 kg. Count one.
- **Wiring** appears in two, at 5 to 20 kg and 5 to 30 kg. Count one. The warning unit's 3 kg appears in three.
- **Lighter structure** (260 kg) already includes ideas such as grooved webs. The 438 kg for carbon is inside the 6,200 kg.
- **Exhaust and cooling** losses may partly sit inside the drag figure already.

## Custom parts that may cost more approval than they save

| Part | Suggestion | Test |
|---|---|---|
| Wheel warning with a laser | Start with wired switches and a pilot's land-or-water selector. Add the laser later | Every switch failure is shown to the pilot |
| Floor-track rings | Buy rated rings; design only the track layout | Two makers' rings fit one drawing |
| 9 g net | Keep strong straps until a net is shown to weigh 15 kg or less | The cable model in the cargo report |
| Exhaust stubs | Keep plain ones unless the gain passes 20 kg | The engine model in the engine report |

## What was missed

**Patents nobody mentioned**, all shown as active and all needing a patent lawyer's check:

- [US 11,536,196](https://patents.google.com/patent/US11536196B2/en), Pratt & Whitney Canada, to about 2038. It claims a duct that bends at an elbow and splits into two side-by-side inlet ducts with the bypass between them. **Open route:** one undivided duct into the engine, as in the 1965 patent. **Test:** compare the drawing with each main claim, line by line. Google also lists an active European relative of US 11,066,996, EP 3,561,265, which we did not open.
- [US 12,325,513](https://patents.google.com/patent/US12325513B1/en), to about 2044. It claims a float whose wheel leg swings through a notch in the step. **Open route:** our wheels leave through the hull sides, so keep the step unbroken. **Test:** trace the wheel's path in the 3D model. Whether a hull counts as a "float" is a lawyer's question.

**Parts nobody covered:** the hull bottom, the lifting stern cover and its hinges, the foam or gas bags that stop the aircraft resting 23° tail-down when flooded, the kneeling wheels, and the windscreen.

## The ten best things to design openly

Cargo comes first, then whether other work depends on it.

| | Item | Why | First free test |
|---|---|---|---|
| 1 | Propeller table | Decides whether 390 kg is really lost, and which engine to choose | Predict [NACA TR 640](https://ntrs.nasa.gov/citations/19930091715) thrust within 5% on average |
| 2 | Hull bottom panels and frames | Heaviest group. AP-008 says thinner sheet might save about 90 kg on the wider hull | Predict lasting bulges in [NACA's 56 clamped plates](https://ntrs.nasa.gov/citations/19930091826) (public, 1942). Pass: average miss of 15% or less |
| 3 | Wheel legs, wells without doors | Perhaps 0 to 200 kg, and nobody sells them | Predict the [NACA TN 2755](https://ntrs.nasa.gov/citations/19930083518) drop tests within 10% |
| 4 | Carbon wing, boom and tail panels | Protects 438 kg already promised | Resize with the public data, including joints. Pass: within 5% |
| 5 | Engine inlet and salt separator | Up to 100 kg per 1% of pressure, and engine life | Predict one [NACA inlet's](https://ntrs.nasa.gov/citations/19810068632) pressure loss within 20% |
| 6 | Nacelle, mount and firewall | 307 kg known only from formulas | Draw and weigh every part. Pass: within 10% |
| 7 | Rear end: inner door, stern cover, ramps, tail prop | Makes rear loading possible | Door, frame and latches at 45 kg or less; no tipping with 1,000 kg at the edge |
| 8 | Water loads and flooding calculator | Sizes items 2 and 7, and other builders lack one | Match a published flooding case within 5% on depth |
| 9 | Grooved webs and hole-located metal kit | About 15 kg, and no large jigs | Match three NASA panel tests within 10% |
| 10 | Load planner | Prevents overloads and tail tipping; a good first task | Repeat AP-011's 24 loadings within 5 kg |

## Limits of this check

Patent claims were read through machine summaries, and their status comes from Google Patents. We did not open NACA TR 640 or TN 2755, which the reports propose as tests, or check the exhaust, cooling, oil cooler, side float, battery and foreign-rule claims. The reruns use the project's own untested models, and the 27 m wing is a simplified version of AP-014's. The scripts were temporary; to repeat them, change `climb_propeller_quality`, `propeller_m` and engine power in AP-013's `gains.py`, and the carbon strength and stiffness in AP-008's `sizing.py`.
