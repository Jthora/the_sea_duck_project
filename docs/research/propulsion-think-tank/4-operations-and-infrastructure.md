# Operations and infrastructure: what changes if the aircraft does not carry everything?

*Research report. Last edited 2026-12-29 15:19 CST. Later corrections are in [decisions](../../decisions.md).*

Checked 2026-12-29. Screening research, not flight planning or design approval.

**Labels.** [measured] test or service data. [claim] company or press. [model] computer model. [target] goal. [est] our arithmetic. [N] seen only in a search excerpt. **nm** = nautical mile. **kWh** here means energy at the propeller shaft unless stated.

## 1. Short answer

1. **Reserves are the hidden load.** On our 695 nm stretch, 28% of the energy aboard is reserve and contingency. On a 100 nm hop with a 100 nm alternate it is about two-thirds [est]. New energy is heavy, so carrying *reserves* as hydrogen or batteries is what breaks most designs.
2. **Split the job: new energy for the trip, kerosene for the reserve.** For hydrogen, file 1 did not test this. At 300 nm it lifts payload from about 510 kg to about 1,090 kg using today's estimated 16% tank, not a future one [est].
3. **Edit the route before building anything.** Leaving from Salinas instead of Guayaquil, and landing at San Cristóbal before Floreana, cuts the hardest stretch from 695 to 524 nm. Takeoff weight for 1,000 kg of cargo falls from 8,247 to about 6,410 kg [est].
4. **A mid-ocean station on the Galápagos route is mostly shut by waves.** At mid-route, waves were at or below 1.0 m only 1% of the time in 2023-2025, and at or below 2.0 m 85% of the time [model]. Sheltered water beside the islands was at or below 1.0 m practically all the time.
5. **One mid-ocean station barely helps, two are best, three are worse.** The aircraft must still be able to reach land if a station closes.
6. **Start with sheltered island networks,** not mid-ocean refuelling. That is where batteries, hydrogen, water-making and solar can share one small grid.

## 2. The method

All payloads use one aircraft: 8,618 kg takeoff, 5,567 kg empty (calculator trend), 200 kg crew. That leaves 2,851 kg for cargo plus energy. Lift-to-drag is 10.7, propeller efficiency 0.82, 10 kt headwind, weight held constant.

- Energy per nm: 8,618 × 9.81 × 1,852 ÷ (10.7 × 0.82) ÷ 3.6 million = **4.97 kWh/nm**. Add 54 kWh per takeoff and climb.
- Default reserve: 10% extra distance, a stated alternate, 45 minutes at 160 kt.
- Per shaft kWh: 0.353 kg kerosene, or 0.128 kg hydrogen in a turbine (file 1, section 6).
- Hydrogen system weight = hydrogen ÷ tank fraction. 16% is an *estimate* for a lab tank whose inner shell leaked. 25% is file 1's "likely 2032" value.
- Battery: 260 Wh/kg pack (file 2's likely 2032 value) × 0.72 usable × 0.90 electrical = 0.168 kWh per kg.
- **Not included:** tank drag, a second fuel system (allow 100-150 kg), tank volume limits, engine-out takeoff.

## 3. Break the route, or move its ends?

Open-water distances [est, great circle]: Guayaquil-San Cristóbal 589 nm. Manta-San Cristóbal 537. **Salinas-San Cristóbal 524.** San Cristóbal to Baltra is 48 nm, so a real alternate airport is close.

"Hydrogen + kerosene" means hydrogen for the trip and kerosene for all reserves.

| Choice (reserve and alternate included) | Energy aboard, kWh | Share that is reserve | Takeoff kg for 1,000 kg cargo, kerosene | Payload kg: kerosene | Payload kg: hydrogen + kerosene, 16% tank | Same, 25% tank |
|---|---|---|---|---|---|---|
| Today's stretch: Guayaquil-Floreana-San Cristóbal, 695 nm | 5,283 | 28% | 8,247 | 987 | none | 388 |
| Guayaquil-San Cristóbal direct | 4,347 | 26% | 6,807 | 1,317 | none | 815 |
| **Salinas-San Cristóbal direct** | **3,968** | 28% | **6,410** | 1,451 | 190 | 1,004 |
| Salinas route, one mid-ocean station | 3,564 | 59% | 6,028 | 1,593 | 951 | 1,365 |
| Salinas route, two stations | 2,597 | 62% | 5,241 | 1,935 | 1,498 | 1,780 |
| Salinas route, three stations | 2,801 | 73% | 5,395 | 1,863 | 1,530 | 1,744 |

**Why one station fails.** At the midpoint the nearest land is 262 nm away. You fly 262 nm and must still hold 262 nm of energy in case the station is closed. That is almost the direct flight. With two stations, each is only 175 nm from a coast. With three, the middle one is again 262 nm from land. The same swell can close all of them together, so another station is not a trustworthy alternate.

**The strongest combination found.** Salinas start + report 3's 31% energy cut + hydrogen for the trip + kerosene for reserves:

- Trip 1,969 kWh = 252 kg hydrogen ÷ 0.16 = 1,572 kg system. Reserve 785 kWh = 277 kg kerosene.
- 2,851 − 1,572 − 277 = **about 1,000 kg of cargo to the Galápagos on today's estimated tank fraction** [est]. All-hydrogen gives about 650 kg.
- Subtract 100-150 kg for the second fuel system. The tank is about 6.3 m³, and its drag is not counted. The 31% cut is itself an unproven estimate.
- So the leg moves from "needs a tank breakthrough" to "needs a sound tank, a better hull shape and a dual-fuel engine". That is a real change, not a finished answer.

**A waypoint only a flying boat could use.** Quepos, Costa Rica to Cocos Island is 291 nm, then 417 nm to San Cristóbal [est]. Cocos has [no runway and is said to be too far for helicopters](https://www.teletica.com/nacional/por-que-no-se-pueden-realizar-vuelos-ambulancia-a-la-isla-del-coco_394228), so injured rangers leave by boat [claim]. It could be a medical-evacuation mission. It is a national park and World Heritage site, so do not assume fuel storage or landings would be allowed.

## 4. When do waves close a water station?

We computed this from the public [Open-Meteo marine model](https://open-meteo.com/en/docs/marine-weather-api), hourly, 2023-2025, 26,304 hours per point. "Wave height" is significant wave height, roughly the average of the highest third. **[model], not buoy data.** Its grid is about 5-9 km wide, so it cannot judge a small bay.

| Place | Middle value, m | ≤ 1.0 m | ≤ 1.5 m | ≤ 2.0 m |
|---|---|---|---|---|
| Mid-route, 1.6°S 85°W | 1.64 | 1% | 34% | 85% |
| Cocos Island, north side | 1.40 | 6% | 65% | 97% |
| Santa Cruz-Isabela channel | 1.36 | 12% | 67% | 95% |
| San Cristóbal-Santa Cruz channel | 1.18 | 25% | 88% | 99% |
| Santa Cruz-Floreana channel | 0.90 | 70% | 99% | 100% |
| North of San Cristóbal | 0.68 | 98% | 100% | 100% |
| **North (sheltered) side of Santa Cruz** | 0.42 | 100% | 100% | 100% |
| Bahamas bank | 0.32 | 99% | 100% | 100% |
| The Minch, Scotland | 1.10 | 45% | 69% | 85% |

- **Season matters.** At mid-route, waves were ≤ 1.5 m for 57% of January but 6% of May. They stayed above 1.5 m for 40 days in a row once.
- **It is long swell, not chop.** The typical period was 11 seconds; local wind waves were ≤ 0.6 m for 92% of the time. Long swell is gentler on a hull that lands *along* the crests. FAA guidance favours [landing parallel to the main swell](https://www.faraim.org/faa/aim/515/aim-515.html) [N]. That is ditching advice, not permission for routine use.
- **What aircraft can take.** The 47.7-tonne US-2 was [designed for 3 m](https://en.wikipedia.org/wiki/ShinMaywa_US-2) [claim]; the DHC-515 lists [2 m](https://dehavilland.com/dhc-515-firefighter/) [claim]. Both are much heavier than us. We have no tested limit for the Sea Duck; 1.0 m is a cautious working value [est].
- **Transfer gear has limits too.** Offshore vessel-charging trials connected in [up to 1 m waves, within 3 minutes](https://www.offshore-mag.com/vessels/article/55362422/charge-offshore-what-offshore-trials-reveal-about-charging-electric-ctvs-and-sovs) [claim]. That was simply the roughest sea they met.
- **Floating breakwaters will not fix mid-ocean.** They suit [periods of about 4 s or less, and need a width near half a wavelength](https://marinespecies.org/traits/wiki/Floating_breakwaters). An 11 s swell is about 190 m long, so the wall would be about 95 m wide [est].

**Release on live data.** If a station limit were 2.0 m and we departed only when it read ≤ 1.8 m, it would close within three hours in 0.03% of cases [model]. It would then be available 70% of the time. This supports a later case to a regulator. It does not cover wind, fog, breakdown or a blocked mooring.

## 5. The rules, honestly

| Rule | What it says | Effect on us |
|---|---|---|
| [91.151](https://www.ecfr.gov/current/title-14/section-91.151), [135.209](https://www.ecfr.gov/current/title-14/section-135.209) | Good-weather flight: reach the destination, then 30 minutes by day or 45 by night | No alternate required, but over open sea carrying none would be reckless |
| [91.167](https://www.ecfr.gov/current/title-14/section-91.167), [135.223](https://www.ecfr.gov/current/title-14/section-135.223) | Instrument flight: destination, alternate, then 45 minutes. The alternate may be dropped only with a published instrument approach and a good forecast | *Our reading:* a buoy or barge has no published approach, so an alternate is always needed |
| [135.364](https://www.ecfr.gov/current/title-14/section-135.364), [certification path, section 8](../certification-path.md) | Over 180 minutes from an adequate airport needs an approval that a Part 23 twin cannot get | These routes stay inside it. **Being able to land on water does not remove the airport requirement** |
| Isolated airports | UK and European commercial rules used [two hours of fuel over the destination, plus a point-of-no-return check](https://legislation.gov.uk/eur/2012/965/annex/IV/division/subpart+b/2015-02-19) [N] | Two hours is 1,590 kWh for us: worse than an alternate |
| [194.302(l)](https://www.ecfr.gov/current/title-14/section-194.302) | A powered-lift aircraft able to land vertically **along the entire route** may use the 20-minute helicopter reserve | **A useful precedent.** It does not cover flying boats |
| Uncrewed | We found no smaller reserve for an uncrewed airplane. Each country must give permission. The FAA's new drone rule [cleared White House review on 22 December](https://avweb.com/aviation-news/part-108-clears-white-house-review/) [N]; the text was not seen, and the proposal stopped near 600 kg [N] | Do not count on lower reserves |

**Proposal: a "land-anywhere" reserve.** The powered-lift rule gives credit for being able to land all along the route. A flying boat in sheltered water has a similar argument, if live wave data prove it. Ten minutes less reserve saves 27 nm, or 132 kWh: **about 790 kg of 2032 battery** [est]. Ask the regulator early. Assume the answer is no until it is written down.

## 6. Precedents: this has been done before

| Precedent | Facts | Lesson |
|---|---|---|
| **German ocean ships, from 1933-34** | Flying boats landed beside a ship, [taxied onto a towed canvas, were craned aboard, refuelled and catapulted](https://en.wikipedia.org/wiki/Dornier_Do_J). *Schwabenland*'s catapult took [15 tons to 94 mph](https://en.wikipedia.org/wiki/MS_Schwabenland_(1925)) | It ran as a mail service. But **ocean swell damaged hulls**, and longer-range aircraft ended the need |
| **Ship moves the start point** | The same ships carried the aircraft [out to sea overnight before launch](https://en.wikipedia.org/wiki/Dornier_Do_J) | A 12-hour trip at 12 kt trims 144 nm |
| **Short Mayo, 1938** | A carrier aircraft raised the seaplane's launch weight from [15,500 to 20,800 lb](https://en.wikipedia.org/wiki/Short_Mayo_Composite), once 26,800 lb | The first "assist module left behind". Two aircraft for one payload |
| **Refuelled flying boats, 1939** | Boats [took off light and filled up in the air to 53,000 lb](https://en.wikipedia.org/wiki/Short_Empire) for Atlantic mail | Fixes takeoff, not energy use |
| **Swapped ship batteries, China** | A 700-container ship with [36 swappable battery boxes, about 50,000 kWh](https://maritime-executive.com/article/china-launches-first-700-teu-electric-containership-for-yangtze-service) [claim]. We read this as the total: 1.4 MWh a box | Standard boxes work on calm water |
| **Largest electric ferry, October 2026** | About 40 MWh, [Buenos Aires-Colonia](https://www.electrive.com/2026/10/26/worlds-largest-electric-ship-enters-commercial-operation/) [N] | Big marine charging is now commercial |
| **Liquid hydrogen ferry, Norway** | In service since March 2023; [over 70 kg a minute, about one hour per fill](https://blog.ballard.com/marine/norled-hydra-operational-milestones-ballard-fcwave) [claim] | Marine liquid-hydrogen filling is real, at a quay |
| **Orkney hydrogen** | Trailers of [up to 250 kg of gas](https://www.transportengineer.org.uk/content/news/hydrogen-transport-a-big-hit-in-orkney) crossed by ferry | Island-to-island delivery works on ordinary ferries |
| **Off-grid seaglider charging, May 2026** | REGENT charged from [portable battery units](https://www.regentcraft.com/news/regent-schneider-electric-world4solar-partner-to-demonstrate-remote-seaglider-charging-capabilities) [claim]; no kW or kWh given | Closest match to what we need |
| **Uncrewed boats refuelling, August 2026** | About [100 connection cycles, 400 gallons moved](https://www.navalnews.com/naval-news/2026/09/u-s-navy-demonstrates-usv-refueling-at-sea-using-robotic-towed-connector/) [claim] | Robotic connection at sea is maturing fast |
| **Uncrewed cargo ship, 15 December 2026** | *Marauder* began a 90-day US Army trial to the Caribbean and Central America: [up to 150 t, eight 20-foot boxes, 4,100 nm](https://gcaptain.com/u-s-army-puts-autonomous-shipping-to-the-test-with-real-cargo/) [claim] | **The fourth-industrial-revolution piece that matters most here** |

We found no floating charger built for an aircraft and no hydrogen refuelling of a flying boat. Renton's seaplane base has an [electric workboat with a fast-charge port](https://www.workboat.com/electric-workboat-delivered-for-washington-state-seaplane-base), but that charges the boat.

## 7. Ways to deliver the energy

| Method | Numbers | Problem | Solution and cheap test |
|---|---|---|---|
| **Charge at a sheltered mooring** | A 100 nm hop uses 585 kWh, or 650 kWh from the battery. In 30 minutes that is 1.3 MW [est]. A [2 MW marine unit](https://www.offshore-mag.com/vessels/article/55362422/charge-offshore-what-offshore-trials-reveal-about-charging-electric-ctvs-and-sovs) has been workshop-tested [claim] | High voltage in salt spray; hull and barge collide | Swinging arm, breakaway plug, power off until sealed. *Test:* dummy hull and unpowered plug at a harbour mooring, 100 connections, log waves |
| **Swap packs on water** | 650 kWh needs about 3,470 kg of pack [est] | Heavy lifts over a moving hull | Haul out on a ramp, then swap on wheels. *Test:* a timed swap with dummy weights |
| **Swap a hydrogen pod** | 184 kg hydrogen is a 736 kg pod at 25%, or 1,150 kg at 16% [est] | Crane work above the wing; crash loads | Floating gantry in shelter; pod empty when lifted. *Test:* water-filled pod on a scale model |
| **Uncrewed boat brings boxes** | Eight 1.4 MWh boxes hold about 11 MWh: roughly 15 of the hops above [est, weight unchecked] | Slow; needs port handling | Send it days ahead. *Test:* follow the Army trial's published results |
| **Uncrewed tanker seaplane** | Over 300 nm and back, an uncrewed Sea Duck burns about 0.8 kg of fuel per kg delivered [est] | Wasteful | Emergency use only; boats for routine supply |
| **Refuel in flight** | The US Navy's uncrewed MQ-25 is [not due in service until 2029](https://www.defenseone.com/defense-systems/2026/04/navys-drone-refueler-notches-first-flight-it-wont-be-aircraft-carriers-until-2029/413170/) | No civil rules found for our class; no liquid-hydrogen case found | Watch. Never let the reserve depend on it |

## 8. Help with takeoff from outside

Takeoff and climb use about 54 kWh, only 1-2% of the energy aboard on the long leg but 25% of the trip energy on an efficient 50 nm hop. **Outside help removes installed weight. It hardly cuts long-range energy.**

| Aid | What it gives [est] | Verdict |
|---|---|---|
| **Fast electric tow boat** | The water drag peak comes near 25-30 kt. A 5 kN line pull there needs only 77 kW at the line, and roughly equals the extra static thrust of our 300 kW boost. It leaves 210-400 kg of boost kit (file 7, section 6) ashore | **Test cheaply.** Risks: snapped line, yaw, boat in the way. Use a weak link, both-end release and a drop-off speed of 35 kt |
| **Aerial tow in the climb** | Removes about 54 kWh, or 320 kg of battery, from every hop. [Magpie joined two aircraft in flight in 2023](https://www.ainonline.com/news-article/2023-04-25/magpie-aviation-demonstrates-first-autonomous-tow-electric-airplanes) [claim]; [bought by Ampaire in 2024](https://airlinegeeks.com/?p=70828) | Watch. No later flight results found |
| **Towed cargo glider** | Doubles volume. [Up to 65% less fuel](https://www.ttnews.com/articles/aerolane-gliders-airfreight) is a claim | Drop for water: two hulls, one line |
| **Catapult or winch** | Reaching 70 kt takes just 1.5 kWh of motion energy | Drop. The airframe must be strengthened, and a certified weight limit still applies |
| **Power cable on the water run** | Supplies 300 kW for two minutes with no battery | Drop. A live cable beside propellers and salt water; the tow boat does the same job |

Aircraft one should still use the slightly larger turboprop that file 7 recommends (80-110 kg). It needs nobody else's boat. The tow boat matters for electric versions.

## 9. Fly differently

**Slower.** File 3 already names this the cheapest gain. In our drag estimate, 130 kt instead of 160 cuts energy per ground mile by about 17%. Shaft power falls by about a third. The calculator then gives 7,007 kg instead of 8,247 for the 695 nm stretch [est]. The missed point is *who benefits*: small turbines lose efficiency at low power, while motors and fuel cells do not. Slow flight therefore favours new energy twice.

**Close to the water.** The wing sits about 2.4 m above the keel. With the hull 2.2 m clear, drag falls by about 2% at 160 kt and 5% at 110 kt [est]. Thicker air at sea level costs more than that at 160 kt. With mid-route waves of 1.6 m it is not worth the risk. *Useful exception:* an uncrewed supply craft. REGENT's small one flew in ground effect in [April 2026](https://www.navalnews.com/naval-news/2026/04/regents-squire-seaglider-drone-performs-ground-effect-flight/), but carries 50 lb [claim].

**Two small aircraft or one?** For 1,000 kg of cargo over the 695 nm stretch, using the calculator:

| Fleet | Takeoff weight | Fuel loaded | Comment |
|---|---|---|---|
| One, crewed | 8,247 kg | 1,707 kg | Baseline |
| Two, crewed, 500 kg each | 2 × 5,359 kg | 2,218 kg | 30% more fuel, four pilots |
| One, uncrewed | 7,121 kg | 1,474 kg | 14% less fuel |
| **Two, uncrewed, 500 kg each** | 2 × 4,116 kg | 1,704 kg | Same fuel as one crewed aircraft; losing one saves half the cargo |

The benefit of going uncrewed is the missing crew weight, not smaller reserves. We removed 200 kg per aircraft and added nothing for remote-control equipment. A half-size uncrewed aircraft also fits the README's stage 3 demonstrator.

## 10. The sheltered island network

Galápagos hops are short: San Cristóbal-Puerto Ayora 43 nm, Puerto Ayora-Villamil 42, Puerto Ayora-Floreana 33 [est]. Assume 40% less energy per nm, from better shape and 130 kt [est]. **For a 50 nm hop:**

| Energy plan | Cargo at 8,618 kg |
|---|---|
| All battery, 2032 pack, day visual, 30-minute reserve | about 420 kg |
| Same, with a 20-minute reserve (not legal today) | about 810 kg |
| Battery trip + kerosene reserve, full instrument rules, 50 nm alternate | **about 1,160 kg** |
| Same, with today's 176 Wh/kg flown pack | about 550 kg |
| Battery trip + kerosene reserve, but a 100 nm hop | about 190 kg |

File 2 found no legal all-electric range with 1,000 kg on the ordinary airframe. That stands for its assumptions. It does not hold for 50 nm hops with less cargo and an efficient airframe. The kerosene plan includes 250 kg for a generator.

**What the island grid must supply [est]:**
- One such hop: 215 kWh at the shaft, about 265 kWh from the grid. Ten a day is 2.7 MWh, or roughly 800 kW of solar panels.
- San Cristóbal's 2.4 MW wind plant delivered [2,543 MWh in its first year](https://www.powermag.com/top-plants-san-cristobal-wind-project-galapagos-islands-ecuador) [claim], about 7 MWh a day. Ten hops would take 38% of that.
- One 300 nm hydrogen trip needs 210 kg. At Denham's measured 70 kWh/kg plus about 20 to liquefy, that is 19 MWh: nearly three days of the wind plant. **Batteries suit the hops. Hydrogen needs surplus power or imports.**
- Baltra's planned [14.8 MW solar and 40.9 MWh battery](https://www.idbinvest.org/en/projects/conolophus-renewable-energy-microgrid-photovoltaic-farm-battery-storage-galapagos-ecuador) is still listed as "proposed", with a lender decision projected for February 2027.

**Why share.** Aircraft batteries idle at night can steady the grid. Old packs become ground storage. Desalination can run whenever there is spare power. Oxygen from hydrogen-making can serve a clinic after purity checks. The aircraft becomes one customer of a grid the island wants anyway.

## 11. Problems and fixes

| Problem | Fix | Test that proves or kills it |
|---|---|---|
| Kerosene reserve means two fuels | One turbine that burns either (lab burners only so far); separate sealed systems | A combustor or small-turbine rig switches fuels 100 times without flame-out. If it cannot, use a separate small generator |
| Reserve kerosene still emits carbon | It is rarely burned; fill with certified sustainable fuel | Log actual reserve use on 50 real trips |
| Station closes after departure | Always hold enough to reach land; live buoy limit with margin | Compare one year of buoy data with the model |
| Hull hits barge or buoy | Aircraft moors to a soft buoy; the charger comes to it | Scale model in a wave tank |
| Fuel spill in a reserve | No bulk liquid fuel afloat; double-wall transfer; shore storage | Permit review before any hardware |
| Station idle most days | Share with ferries, fishing boats and the clinic | Count paying users first. Kill it if aircraft are the only one |

## 12. What to do, in order

1. **Edit the route table.** Add Salinas and Manta, land at San Cristóbal first, use Baltra as alternate. Cost: one hour.
2. **Add "trip fuel" and "reserve fuel" as separate inputs** in the sizing tool. Rerun files 1 and 2.
3. **Check the wave table** against real buoy or satellite data at three points.
4. **Tank-test the hull in long swell**, heading along the crests, at 1.0, 1.5 and 2.0 m full scale. This sets where the aircraft can work.
5. **Tow-boat trial** with an uncrewed scale model: line load, yaw and release.
6. **Dual-fuel turbine rig**, then an uncrewed aircraft.
7. **Ask the regulator** about split-energy reserves and the land-anywhere reserve.

## 13. Not verified

- Wave results are model data. No buoy record was opened. Small harbours and local wind are not resolved.
- Salinas: a runway of about 2,437 m and Jet A-1 are listed [N]. Civil access, cargo handling and permission were not confirmed. Moving cargo there by road is extra work.
- Galápagos and Cocos rules on water landings, moorings and energy storage. Ecuador's own reserve rules were not opened.
- The current UK and European isolated-airport text, the FAA swell guidance and the final FAA drone rule were not opened.
- Dual-fuel turbines: one search found only laboratory burners and simulations, such as the European [HOPE test rig](https://repository.tudelft.nl/record/uuid:542b4b1d-b73c-4501-b402-3b3990b8601f) [N]. DLR reports full-scale tests of [hydrogen burners in a chamber designed for kerosene](https://www.dlr.de/en/at/latest/news/engineering-the-path-towards-hydrogen-combustion-for-aviation) [claim], on hydrogen alone. We found no aircraft engine that switched between the two fuels. The 100-150 kg weight allowance is a guess.
- The tow-boat force uses a simple static-thrust estimate, not a measured drag curve.
- Capacity per Chinese battery box is our reading of an unclear press figure.
- Searched and not found: a floating aircraft charger, a hydrogen flying-boat refuelling, a tonne-class uncrewed cargo seaplane in service, and swap times for ship batteries.
