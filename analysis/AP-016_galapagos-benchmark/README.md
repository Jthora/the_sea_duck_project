# AP-016: to the Galápagos with cargo, and back

**Class:** A explore &nbsp; **Status:** draft, not checked by a person
**Date:** 2026-12-29, 21:36 to 21:55 CST &nbsp; **Prepared by:** AI agent (see [ai-use.md](ai-use.md)) &nbsp; **Checked by:** nobody yet

**The benchmark:** fly cargo from mainland Ecuador to the Galápagos, about 1,200 km (650 nautical miles, nm), unload it, and fly back.

| Version | Today's slim aircraft, on paper |
|---|---|
| **Must:** fly there with cargo, refuel on the islands, fly back | **Works, with about 400 kg of cargo** |
| **Ideal:** fly there, unload, and fly back on the fuel already aboard | **Fails by a wide margin.** It cannot do the round trip even with no cargo |

The ideal version needs either a heavier aircraft of about 12 to 15 tonnes, or almost every improvement we have studied arriving at once.

## Today's aircraft

Every figure keeps full reserves: 10% extra on each leg, 100 nm to a backup airfield, and 45 minutes of waiting. It assumes a 10-knot headwind both ways.

| Route | Distance | Cargo, refuel there | Cargo, no refuelling |
|---|---|---|---|
| Salinas to San Cristóbal (not authorised for cargo, see below) | 524 nm, 970 km | 656 kg | None. 505 kg short |
| Guayaquil to San Cristóbal | 589 nm, 1,090 km | 523 kg | None. 781 kg short |
| **Benchmark** | **650 nm, 1,200 km** | **398 kg** | **None. 1,039 kg short** |

With no wind, the benchmark cargo rises to 524 kg. With a backup airfield 50 nm away, it is 491 kg. Baltra is 48 nm from San Cristóbal.

**Why the round trip is so hard.** Going there takes about 1,800 kg of fuel with reserves. Going there and back takes about 3,250 kg. After its own weight and crew, the aircraft can lift only 2,218 kg.

## Way 1: improve this aircraft

Each row adds to the rows above it. The aircraft stays under 19,000 lb (8,618 kg), the limit for simpler small-aircraft rules.

| Added | Cargo, refuel there | Cargo, no refuelling | No refuelling, from Salinas |
|---|---|---|---|
| Today | 398 kg | -1,039 kg | -505 kg |
| Backup airfield 50 nm away | 491 kg | -941 kg | -407 kg |
| Smoother skin | 503 kg | -896 kg | -375 kg |
| Wing 4 m longer | 428 kg | -924 kg | -424 kg |
| One engine rests in cruise | 752 kg | -302 kg | 90 kg |
| GE Catalyst engines | 788 kg | -168 kg | 185 kg |
| Lighter structure, likely value | **1,048 kg** | **111 kg** | 462 kg |
| Everything at its most hopeful value | 1,432 kg | 627 kg | 929 kg |

- **With refuelling, about 1,000 kg looks reachable.**
- **Without refuelling, it stays marginal.** With today's fuel use and drag, 500 kg of cargo needs an empty weight of about 4,860 kg. We are at 6,200 kg.
- Resting an engine gives the largest gain. Doing it over open ocean is a real safety question, because the resting engine must restart if the other one stops.

## Way 2: build it bigger

A bigger aircraft spends a smaller share of its weight on hull, cockpit and wheels. These are the takeoff weights needed for the round trip without refuelling:

| Cargo carried out | 650 nm each way | 524 nm each way |
|---|---|---|
| 500 kg | 11.2 to 13.3 tonnes | 10.0 to 11.2 tonnes |
| 1,000 kg | **12.2 to 14.8 tonnes** | 11.0 to 12.6 tonnes |

The low end uses our own weight sums with better engines and skin. The high end uses today's engines and a more cautious weight rule.

It has been done. With the published weights of a 1940s [PBY-5A Catalina](../../data/comparable-aircraft.csv) at 16 tonnes and modern turboprops, our sums give about 800 kg out and back. An Albatross at 17 tonnes gives about 540 kg.

**The price:** above 19,000 lb, US rules treat it as a transport aircraft. That means stricter rules, more testing and much higher cost. It would also need engines of about 1,100 to 1,350 kW each.

## Rules and conditions on the route

| Topic | What we found | What it means for us |
|---|---|---|
| Fuel on the islands | Ecuador's official airport pages list jet fuel at [San Cristóbal](https://www.ais.aviacioncivil.gob.ec/ifis3/aip/AD%202%20SEST) and none at [Baltra](https://www.ais.aviacioncivil.gob.ec/ifis3/aip/AD%202%20SEGS). A [2023 pilot article](https://www.aopa.org/news-and-media/all-news/2023/march/pilot/destination-galapagos-ecuador) says no aviation fuel is stored on the islands | Treat island fuel as a bonus, not a plan. This favours the version that needs no refuelling |
| Mainland airport | The islands' biosecurity agency says cargo may leave only from [Guayaquil and Quito](https://www.gob.ec/abg/tramites/inspeccion-carga-ingresa-islas-galapagos-aeropuertos-quito-guayaquil). A June 2026 resolution (11-DE-ABG-2026) also names Cuenca | **Salinas is not authorised.** Plan on Guayaquil, 589 nm from San Cristóbal |
| Flying two engines over the ocean | US on-demand rules, [14 CFR 135.364](https://www.law.cornell.edu/cfr/text/14/135.364), keep a twin within 180 minutes of a suitable airport on one engine. Cargo twins are included | At 650 nm the halfway point needs about 108 knots on one engine. Airlines, and all paid flights in Ecuador, get [only 60 minutes](../../docs/research/operating-rules.md) without special approval |
| Survival gear | Life jackets, rafts and a locator beacon, [14 CFR 135.167](https://www.law.cornell.edu/cfr/text/14/135.167) | Include the weight in the design |
| Wind near 3,000 m | On average from the east at about 8 knots over San Cristóbal, and 17 knots or more one day in ten. We calculated this from [NOAA balloon records](https://www.ncei.noaa.gov/data/integrated-global-radiosonde-archive/access/data-por/ECM00084008-data.txt.zip), 1967 to 2018 | A tailwind going out and a headwind coming home |

We have not checked Ecuador's own rules on ocean flights, or whether visitors can buy fuel at San Cristóbal.

## What we suggest

**Design for the round trip without refuelling, which means a larger aircraft.** [AP-017](../AP-017_what-limits-us/README.md) puts a price on every limit that stops today's aircraft and suggests about 15 tonnes. The refuelling version stays as the fallback, with a pass mark of 500 kg.

| Problem | Solution | Free test |
|---|---|---|
| Our weight sums have missed real aircraft by up to 8% of takeoff weight | Predict the Albatross and Catalina part by part before trusting a larger design | Empty weight within 5% for both, predicted blind |
| An engine stops halfway, 325 nm from land | One engine should hold height: at 3,000 m it needs about 480 to 530 kW at 100 to 110 knots, even at full weight (first estimate) | Repeat with a tested propeller and the engine maker's power at height |
| The tanks hold 1,700 kg | Enlarge the wing tanks to about 1,900 kg for this trip | Tank volume from the 3D model |

## The package

1. **Claim.** The slim aircraft can do the benchmark with about 400 kg of cargo if it refuels on the islands, and cannot do it without refuelling. **Supported by calculation only.**
2. **Decision.** The size of the first aircraft. If this is wrong, the whole design is the wrong size.
3. **Requirement.** GOAL-4.
4. **Design.** Slim aircraft of [AP-011](../AP-011_slim-aircraft/README.md): 6,200 kg empty, 2.6 m² of drag area.
5. **Method.** AP-013's fuel sums, worked backwards from the end of the trip, at the best cruise speed between 95 and 150 knots. [mission.py](mission.py).
6. **Inputs.** Improvements use AP-013's likely and hopeful values. A resting engine costs 5% of propeller efficiency (our estimate).
7. **Assumptions.** Cruise at about 3,000 m. The larger aircraft keeps today's hull, with wing and power in step. The cautious rule adds 0.45 kg of aircraft for each extra kilogram of takeoff weight.
8. **Verification.** One-way cargo at 600 nm in AP-013 is 492 kg, in line with 523 kg at 589 nm and 398 kg at 650 nm here.
9. **Validation.** None. The Catalina and Albatross rows use their real weights but our estimated drag.
10. **Result.** [mission.json](results/mission.json).
11. **Sensitivity.** Every 100 kg of empty weight changes cargo by 100 kg. Our likely range for empty weight is 5,550 to 6,850 kg, so the 398 kg could be anywhere from about 1,050 kg to nothing.
12. **Limits.** No checks of takeoff, balance, tank space, strength or one-engine cruise for the larger aircraft. Not for flight planning, building or flying.

**Run it again**

```bash
source tools/setup/activate.sh
python analysis/AP-016_galapagos-benchmark/mission.py    # 6 s
```
