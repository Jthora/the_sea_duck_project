# Could we design our own open engine?

*Research note. Started 2026-12-29 20:58 CST, finished 2026-12-29 21:08 CST. Plan and first test added at 21:40 CST. Not legal advice.*

**An open engine is possible, but the first Sea Duck should not wait for it.** We can start on the design for free. Proving that it is safe and long-lasting takes real engines and thousands of running hours, and AI cannot replace that.

## A useful gap in the rules

US rules normally require every engine and propeller to have its own certificate. [Section 23.2400(b)](https://www.law.cornell.edu/cfr/text/14/23.2400) makes one exception: "level 1 low-speed airplanes". Their engines "may be approved under the airplane type certificate", to a standard the FAA accepts.

[Section 23.2005](https://www.law.cornell.edu/cfr/text/14/23.2005) defines level 1 as 0 to 1 passengers, at up to 19,000 lb. Low speed means limits of 250 knots or less. **A Sea Duck that carries only crew and cargo appears to fit.**

This is our reading of the words. The FAA may still ask for tests close to the full engine rules, and nobody has asked it. Adding two or more passengers would end the exception.

## How hard is it?

| Fact | Meaning for us |
|---|---|
| GE's Catalyst needed [more than 23 test engines, 190 component tests and 8,000 running hours](https://www.geaerospace.com/news/press-releases/catalyst-turboprop-engine-achieves-faa-certification) | Most of the work is testing. It cannot be done for $0 |
| The normal rules include an endurance test of [at least 150 hours](https://www.law.cornell.edu/cfr/text/14/33.87) | It is one test among many |
| Beehive ran a small printed jet engine [about four months](https://3dprintingindustry.com/news/beehives-100-lbf-frenzy-6-turbojet-completes-first-engine-test-256184/) after starting work | Design and first run can now be fast. Those engines have short lives and no crew aboard |
| LEAP 71's software-designed rocket engine [fired for 11 seconds](https://www.metal-am.com/leap-71-successfully-tests-innovative-ai-designed-aerospike-engine/) | Good evidence for fast design, and none for long life |
| Air leaks past blade tips. One study found [1.6% of compressor efficiency lost for each 1% of extra gap](https://dspace.mit.edu/handle/1721.1/77107), measured against blade height | Small turbines are harder to make efficient, however clever the design |

We found open engine controllers and free design programs, but no complete open aircraft turboprop. Our search was short.

## Where a custom engine could be better

| Route | Why it could win | Main problem | First free test |
|---|---|---|---|
| **1. Electric motor and controller** | One main moving part, simple to repair, and expired patents to build on | Batteries are too heavy for the whole trip. Use it for takeoff boost or as a generator | Predict NASA's published Halbach motor before reading its results |
| **2. Open parts around a bought engine** | Air inlet, salt separator, covers, mounts and health monitoring suit our aircraft exactly | Changes that affect the engine need its maker or the authority to agree | Pressure loss and water separation in a flow model |
| **3. Small open turbine for ground generators and pumps** | It earns running hours where no life depends on it | Hot parts, making blades, and paying for tests | Predict a published NASA compressor test |
| **4. Open turboprop of about 800 kW** | Made for salt air, hot days, easy repair and several fuels | Everything in the table above | Reproduce a PT6A's published power and fuel use, then see which changes beat it |

A 10% cut in fuel use is worth about 100 kg of cargo over 300 nautical miles ([AP-013](../../analysis/AP-013_card-gains/README.md)). That is a real gain, but a lighter airframe can give the same gain sooner.

## What an open design would change

Publishing drawings would not replace today's engine makers. Buyers also pay for approval, spare parts, repairs and someone who answers for failures. Open designs could still break the lock-in: several workshops could make the same part, and any maker could start from a tested design.

## The plan: an open engine programme beside the aircraft

The aircraft keeps bought turboprops, on a standard mounting that another engine could use later. The engine programme runs beside it and never holds it up. Each step opens the next.

| Step | Work | Move on when | State |
|---|---|---|---|
| 1. Predict a real motor | Our own field solver, compared with a 2010 Prius motor | Voltage, torque and efficiency all pass | [**Missed once**](../../validation/V-12_electric-motor/README.md). Finding the cause is next |
| 2. Predict a second motor | A different motor from the same laboratory, blind | All marks pass | Waiting for step 1 |
| 3. Predict a real propeller | NASA's method against NACA TR 640 | Thrust within 5% on average | To do. **The aircraft needs this first** |
| 4. Design our first motor | About [60 kW, a motor and generator](../../analysis/AP-015_motor-boost/README.md), with battery, cooling and controller | It beats a certified motor on complete weight at the same power, time and temperature | Waiting for step 2 |
| 5. Predict a real turboprop | PT6A power and fuel use in pyCycle | Within 3% at three published points | To do |
| 6. Design an open turboprop on paper | About 800 kW, for salt air, hot days and easy repair | A gain larger than our own error | Long term |

**Count the complete weight.** Headline figures often leave parts out:

| Machine | Headline | What we found |
|---|---|---|
| magniX magni650, 700 kW | About 4.9 kW per kg, for a bare motor of 144 kg | [206 kg with cables and inverters](https://www.emobility-engineering.com/magnix-magni350-650-magnidrive-100/), or 3.4 kW per kg |
| Safran ENGINeUS 100, certified | 5 kW per kg, from the maker | [51.6 kg for 125 kW](https://www.easa.europa.eu/sites/default/files/dfu/tcds_e.251_-_engineus100_series_0.pdf), or 2.4 kW per kg |
| NASA HEMM, 1.4 MW | 16 kW per kg | A target for [electromagnetic weight only](https://ntrs.nasa.gov/citations/20190029589). We found no test of the complete machine |

**A motor moves energy but does not store it.** For whole trips the battery or fuel cell decides the range, so a lighter motor alone does not make an electric Sea Duck.

**Where the work lives.** General solvers belong in [PhysForge](https://github.com/Jthora/PhysForge). Motor tests and designs stay here for now. A separate engine repository makes sense once step 2 passes and there is a design worth sharing.

## Not checked

- How the FAA applies the level 1 exception to an 8.6-tonne turboprop, and what Europe requires.
- What the Catalyst cost to develop. We found no figure.
- Export rules. **Check them before publishing details of hot turbine parts.**
- Patents on modern motors, blade cooling and coatings. Each route needs a patent lawyer's check.
- We read the rule text directly. The engine news, the magni650 weights, the HEMM paper and the MIT study were read as search summaries or passed on to us.
