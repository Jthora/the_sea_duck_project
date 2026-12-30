# Make or buy: hull, water equipment and wheels

*Research report. Started 2026-12-29 20:54 CST, finished 2026-12-29 21:02 CST. Written by an AI agent; no person has checked it. Later corrections are in [decisions](../../decisions.md).*

> **Corrected by the [skeptic](8-skeptic.md):** the wheel budget is about 645 kg, not 460 kg. A believable gain is 0 to 200 kg, and none may be counted yet. Keep the step unbroken, because [US 12,325,513](https://patents.google.com/patent/US12325513B1/en) claims a wheel leg that swings through a notch in it.

## Short answer

**We can draw almost everything here ourselves, except the wheels, tyres, brakes and rust protection.** A flying boat's hull, side floats and wheel legs are normally designed for one aircraft, so there is little to buy. The best openings are our own wheel legs, wheel wells without doors, and a watertight door that needs no compressed air.

The cargo gains are small and uncertain: about 10 to 25 kg from leaving out wheel doors, and somewhere between 0 and 130 kg if our wheel legs prove as light as they look on paper. The larger gain is independence from a very small float industry.

"Cargo" means the change over 300 nm. Every cargo figure is our estimate, using [AP-013's exchange rates](../../../analysis/AP-013_card-gains/README.md): 1 kg of empty weight is 1 kg of cargo, and 0.1 m² of drag area is 17 kg. A plus sign means more cargo.

## The items

| Item | What we avoid | Our open design | Cargo, kg | Verdict |
|---|---|---|---|---|
| Main wheel legs, shock absorber and locks | Bought amphibious floats and one maker's spare parts | Two arms a side ([AP-011](../../../analysis/AP-011_slim-aircraft/README.md)), a short air-and-oil shock absorber using standard O-rings, and a mechanical lock at each end | 0 to +130 | **Design now** |
| Wheel wells | Doors, hinges and seals in salt water | The wheel's own flat face fills the hole, as in Grumman's expired patent. The well drains | +10 to +25 | **Design now** |
| Inner cargo door | The compressed-air seal in card WAT-030 | A stiff door on the wet side of its frame, so water pushes it onto a plain rubber seal | -10 to +10 | **Design now** |
| Flooding proof | Waiting for a paid standard that does not cover it | A free calculator and worked example built on the older public rules | None | **Design now, then share** |
| Water steering | Water rudder, cables and lifting gear | Unequal and reversed propeller thrust. A rudder only if one-engine steering fails | 0 to +25 against adding one | **Design now** |
| Wheel-position warning | A product tied to one maker | One laser, a wheel sensor and a spoken message | -1 to -3 | **Design now** |
| Side floats | Folding gear | Two fixed floats, set nose-down to the airflow | -12 to +15 | **Design now** |
| Flood alarm and pumping | Special marine or aircraft units | Two float switches and one fixed suction pipe per space, led to one point for a hand pump | -2 to -6 | **Design now** |
| Loose loading ramps | Commercial ramps of the wrong length | Two bolted aluminium tracks, 4.4 m long | 0 to +15 if carried | **Design now** |
| Spray strips | Nothing for sale | Strips shaped from NACA tests | 0 to -15 | Design later |
| Rubber-block shock absorber | Gas, oil and sliding seals | Stacked polyurethane blocks, as a backup | -25 to -70 | Design later |
| Wheels, tyres, brakes | | | | **Buy** |
| Primer, sealant, rust-stopping oil | | We design drains, joints and access | | **Buy** |
| Anchor, rope, fenders | | We design the cleats | | **Buy** |

## How dependent are other builders?

- **Price.** In 1998, a pair of Twin Otter floats cost [$482,000](https://www.aviationpros.com/home/article/10389108/floating-more-than-an-idea). The same article says that one company, Wipaire, built over 70% of floats made then. We found no current price.
- **Weight.** On a Twin Otter, wheels in the floats add [287 kg](https://dehavilland.com/wp-content/uploads/2026/07/DHC_Twin_Otter_300-G_FLOATS_V2_Digital.pdf) (3,888 against 3,601 kg empty).
- **Approval.** Floats can be approved separately from the aircraft. [Europe's version](https://www.easa.europa.eu/download/etso/ETSO-C27_CS-ETSO_0.pdf) covers "twin seaplanes floats" only, so our hull would be approved with the whole aircraft.
- **Care.** The [Twin Otter float manual](https://www.wipaire.com/wp-content/uploads/2016/10/13000-SMAN-Rev-K.pdf) asks for a fresh-water wash every day after salt water, grease every 25 hours, and bolts removed yearly. It names ordinary greases, sealants and O-rings, so the chemistry is not a secret.

We used the manual to see how others depend on suppliers. It is a company document, so do not copy its drawings.

## Best three opportunities

**1. Our own wheel legs.** The aircraft's weight budget holds 460 kg for wheels. AP-011's sums give 273 kg for the main legs, wheels, doors and frames. Adding a nose leg in the PBY-5A's proportion (19% of the main legs) makes about 325 kg. Such sums usually come out light, so do not spend the difference yet.

*First free test:* [NACA TN 2755](https://ntrs.nasa.gov/citations/19930083518) gives the equations for an air-and-oil leg, and measured drops at 8.86 and 11.63 ft/s (2.70 and 3.54 m/s). Write our own model, save its answer, then open the measured curves. **Pass:** peak force and stroke within 10% at the lower speed, and 15% at the higher. *Second test:* add the leg's own weight to AP-011's geometry. **Pass:** gravity and a spring lower and lock it through the full 130° swing with half as much force again as needed. The rule asks for [a way to hold the wheels down, and another way to lower them](https://www.law.cornell.edu/cfr/text/14/23.2305). For comparison, the float manual's backup takes about 400 strokes of a hand pump.

**2. Wheel wells without doors.** [Grumman's 1932 patent](https://patents.google.com/patent/US1859624A/en), expired, folds each wheel on two arms into the side of the body, where the wheel closes the hole. AP-011 allows 28 kg for two doors and their seals (estimate). The exposed wheels might add 0.03 to 0.08 m² of drag, or 5 to 14 kg of cargo (estimate).

*First free test:* rerun the floating and flooding sums with both wells full of water, then trace the wheel through its whole swing. **Pass:** the rear edge stays at least 0.30 m above still water, every flooded pair still floats, and nothing comes closer than 20 mm. If the drag estimate passes 0.15 m², keep the doors. Hot-day climb needs its own check, because drag costs more there.

**3. A door that water closes.** With 1 m of water against it, a door 1.5 m wide carries about 7.4 kN, roughly the weight of 750 kg. If the door sits on the wet side of its frame, that force squeezes the seal. This is ordinary practice on ships (recalled). [Martin's expired seal](https://patents.google.com/patent/US2792599A/en) used two air tubes because its door had to turn in flight. Ours moves only when parked.

*First free test:* a beam and plate model of the door at 1.5 m of water. **Pass:** the edge opens less than 2 mm, stress stays under two-thirds of yield, and door, frame and latches weigh 45 kg or less. The door opens towards the water, so also check that a person can open it with 0.1 m outside, and that another exit stays clear.

## Notes on the others

- **Water steering.** [NACA TN 1387](https://ntrs.nasa.gov/citations/19930082023) (1947) gives a minimum rudder size. For us it is about 0.57 m² (0.49 to 0.67, for a rudder 5.5 to 4.0 m behind the balance point), which is large. It also says that reversing propellers make close-quarters accidents rare, though slightly awkward with two engines. *Test:* a turning model in calm water and a 15-knot side wind. **Pass:** it holds any heading with both engines. With one engine stopped it can still turn into wind. Otherwise fit a rudder.
- **Wheel warning: a correction.** Card AVI-023 suggests leaving out the ultrasound sensor to avoid US 9,586,694. **That does not work.** [Its claim 1](https://patents.google.com/patent/US9586694B2/en) needs two electromagnetic signals of different wavelength, such as two lasers or radio plus laser. It is shown active until 2035. The open route is one wavelength only, following [US 6,927,702](https://patents.google.com/patent/US6927702B2/en), shown expired in 2022. *Test:* all combinations of wheels, surface and failed sensor in software. **Pass:** no silent wrong answer.
- **Side floats.** [NACA TN 680](https://ntrs.nasa.gov/citations/19930081446) measured five shapes. For our 1.1 m³ floats it implies 0.06 to 0.13 m² for the pair, without struts, or 10 to 22 kg of cargo. The PBY-5A's folding gear was 18% of its float group, perhaps 15 to 25 kg for us. So fixing them is about even, and simpler. *Test:* keep 1.5 times the needed righting force with less than 0.12 m² including struts.
- **Flooding proof.** [The rule](https://www.law.cornell.edu/cfr/text/14/23.2310) asks for 80% spare buoyancy and no capsize after likely flooding. The [FAA's 2024 notice](https://www.govinfo.gov/content/pkg/FR-2024-05-29/html/2024-11596.htm) says the industry standard has no method for this, and lets applicants use three older public rules: 23.751, 23.755 and 23.757. A 2025 notice was not checked. *Test:* reproduce a published flooding case for a real hull within 5% on draught and 1° on angle.
- **Ramps.** A plain sum for a 600 kg axle gives about 17 kg a track before treads and hooks, so 40 to 60 kg a pair. The project now allows 50 to 75 kg.
- **Spray strips.** [NACA TN 482](https://ntrs.nasa.gov/citations/19930081381) found that the best of five sets helped, but not enough where the propellers were badly placed. Our tools cannot predict spray yet.
- **Rubber blocks.** A [2025 open-access paper](https://www.mdpi.com/2226-4310/12/5/367) tests them for a 7.5-tonne aircraft and says the Twin Otter uses the idea. They absorb 60 to 70% of the ideal, against 90% for air and oil. From its stiffness we get 35 to 46 kg of rubber a leg at a 10 ft/s landing, a simple sum that may read high.

## Keep buying

- **Wheels, tyres and brakes.** A brake must absorb a stop at full weight without bursting or burning, and proving that needs a brake test machine. A certified aircraft close to our weight, the Beechcraft 1900D, has listed Cleveland brakes (search result). Design the axle to accept two makers' wheels.
- **Primer, sealant and rust-stopping oil.** Their value is years of approved use.
- **Anchor and rope.** Cheap, standard, and better left ashore when the destination has a dock.

## What an authority would still need

Making a part ourselves skips the supplier, not the proof. Parts can be approved [with the aircraft](https://www.law.cornell.edu/cfr/text/14/21.8), but that still means approved drawings, material tests, strength tests, drop tests for the legs, water-landing loads, leak tests, controlled production and flight tests on water.

## Patents: every route needs a patent lawyer's check

- **Wheels:** stay clear of Robinson's shoes, deflectors and moving shells ([details](../open-alternatives.md)).
- **Nose wheel, new to our list:** [US 12,330,775](https://patents.google.com/patent/US12330775B1/en), filed 2024 and active. Claim 1 needs a float that mounts to an aircraft, a nose wheel at its bow, and an air-and-liquid leg whose angle to the steering axis changes. Keep our nose wheel in the hull, with its leg in line with that axis.
- **Rear door:** [a 1942 filing](https://patents.google.com/patent/US2425498A/en), expired, shows a rear cargo opening with a ramp door. We found no patent on a watertight rear door for a flying boat, but searched only briefly.

## What we could not check

- Current float prices, delivery times, and the weight of Wipaire's carbon floats. Several pages refused access.
- Brake energy, weight and price for our aircraft. Parker's and Boeing's pages refused access.
- Whether our aircraft can steer in wind with one engine stopped, and how much drag an exposed wheel adds to our hull.
- Whether old certified drawings could help. [US law](https://www.law.cornell.edu/uscode/text/49/44704) lets the FAA release data for abandoned aircraft types, but to people keeping those types flying or improving them, so we may not qualify.
- Any open-source project for aircraft wheel legs or flying-boat hulls. One search found none.
