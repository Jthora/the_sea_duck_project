# Avionics, controls and software: what can we make ourselves?

*Research report. Started 2026-12-29 20:54 CST, finished 2026-12-29 21:02 CST. Later corrections are in [decisions](../../decisions.md).*

> **Corrected by the [skeptic](8-skeptic.md):** wiring savings are counted only in the hoped-for 2032 version. The 6,200 kg aircraft still carries 314 kg of electrics and 145 kg of avionics.

## Short answer

**Buy the boxes that fly, navigate and talk. Design the parts that only a flying boat needs.** Nobody sells a warning unit for wheels, hull and ramp together, as far as we have found. That unit, plain mechanical controls with helper tabs, a loading and water-landing planner, and the wiring drawings are all useful open work today.

**This area gives little cargo.** The avionics are now estimated at 100 kg, wiring at 191 kg and controls at 165 kg ([weight list](../../../data/airframe/equipment-diet.csv)). The savings we can point to, 10 to 45 kg for controls and 5 to 30 kg for wiring, are already in that list as E10 and E24. Do not count them twice. The gains here are independence, price and safety on water.

**A freighter needs fewer boxes by law.** US operating rules tie several of them to passenger seats, so an aircraft with none falls outside these:

| Equipment | Required from | Rule |
|---|---|---|
| Terrain warning | 6 passenger seats | [91.223](https://www.law.cornell.edu/cfr/text/14/91.223), [135.154](https://www.law.cornell.edu/cfr/text/14/135.154) |
| Traffic collision warning | 10 seats | [135.180](https://www.law.cornell.edu/cfr/text/14/135.180) |
| Weather radar or storm detector | 10 seats, carrying passengers | [135.173](https://www.law.cornell.edu/cfr/text/14/135.173) |
| Cockpit voice recorder | 6 seats and two required pilots | [135.151](https://www.law.cornell.edu/cfr/text/14/135.151) |
| Flight data recorder | 10 seats | [135.152](https://www.law.cornell.edu/cfr/text/14/135.152) |

Leaving one out is a safety choice as well as a legal one. We would keep terrain and traffic warnings, which usually come inside the bought displays and transponder. We would offer radar and recorders as fit-later kits, with space and power reserved.

## How flight software and electronics get approved

- **The danger of a failure sets the work.** Software is graded from A (most evidence) to D. The FAA's [AC 23.1309-1E](https://www.faa.gov/documentLibrary/media/Advisory_Circular/AC_23_1309-1E.pdf), Figure 2, gives these grades for a main system:

| Worst result of a failure | Aircraft over 2,722 kg (6,000 lb) | Commuter category |
|---|---|---|
| Minor | D | D |
| Major | C | C |
| Hazardous | C | B |
| Catastrophic | B | A |

- **Which column is ours is an open question.** The [2016 rules](https://www.govinfo.gov/content/pkg/CFR-2016-title14-vol1/pdf/CFR-2016-title14-vol1-part23.pdf) (23.3) put aircraft between 5,670 and 8,618 kg in the commuter category. [Today's rule](https://www.law.cornell.edu/cfr/text/14/23.2005) grades by passengers, and a freighter with none or one is Level 1. *Solution:* plan for the right-hand column. *Test:* a written answer from the authority, once a maintainer approves contact.
- **Optional equipment has a lighter rule.** Equipment that is not needed for safe operation must do no harm ([23.2500(b)](https://www.law.cornell.edu/cfr/text/14/23.2500)). The FAA's [NORSEE policy](https://avweb.com/flight-safety/faa-eases-safety-gear-approvals/) for extra safety equipment is a quicker way to make such a device eligible. Fitting it still needs its own approval.
- **Tablet programs avoid most of this.** A portable device is allowed once the operator has shown it does not interfere ([91.21](https://www.law.cornell.edu/cfr/text/14/91.21), [135.144](https://www.law.cornell.edu/cfr/text/14/135.144)). FAA circulars AC 120-76E and AC 91-78A cover tablets used as flight bags, but we could not open either.
- **Open code brings no approval with it.** NASA says its open flight system ["should not be flown as is"](https://github.com/nasa/cFS). We found no open cockpit software with a completed approval.

## The items

"Cargo" is the change against today's 6,200 kg empty aircraft. Entries under "What we bypass" without a link are our judgement, and we did not look up their prices.

| Item | What we bypass | Open design or project | Verdict | Cargo |
|---|---|---|---|---|
| **Wheels, hull and ramp warning unit** | [$4,995 wheel-warning kit](https://generalaviationnews.com/2017/07/21/wipaires-laser-gear-advisory-system-now-standard-and-available-for-retrofit/) (2017 price, search text) and an [active two-wavelength patent](https://patents.google.com/patent/US9586694B2/en) | One small box with simple sensors, no complex chips and a full set of open evidence | **Design now** | About -3 kg (-5 to -1), estimate |
| **Mechanical controls with helper tabs** | Powered boost, hydraulics, high-grade control software | Cables and rods. Small tabs on the control surfaces let the air do part of the work | **Design now** | +10 to 45 kg, already in E10 |
| **Loading and water-landing planner** | Yearly app subscriptions; on-board weighing systems | Tablet program: weight, balance, takeoff run, one-engine climb, wave limits | **Design now** | 0 kg on the aircraft |
| **Wiring drawings and box-to-box list** | Harness design software and lock-in to one maker | [WireViz](https://github.com/wireviz/WireViz) (GPL-3.0) drawings, with a table of every signal | **Design now** | +5 to 30 kg, already in E24 |
| **Wave and landing-area advice** | [Thales radar patent](https://patents.google.com/patent/US11668813B2/en), active to 2040 | Forecast first, then a laser height profile, a [method flown around 1970](https://ntrs.nasa.gov/citations/19720004664) | **Design now**, as advice only | Unknown |
| **Approval evidence and test tools** | Costly tool licences and closed templates | Extend open examples listed below | **Share** | 0 |
| **Salt, rinse and repair records** | Record-keeping subscriptions | Open record format. [43.9](https://www.law.cornell.edu/cfr/text/14/43.9) says what an entry must contain and names no software | **Design now** | 0 |
| **Wing-angle (stall margin) advice** | Closed indicators | [OnSpeed](https://github.com/flyonspeed/OnSpeed-Gen2) (MIT) and [NASA's method without a probe](https://ntrs.nasa.gov/citations/20260003488) | **Share** | About -1 kg, estimate |
| **Autopilot for the uncrewed test model** | Commercial drone autopilots | [ArduPilot](https://github.com/ArduPilot/ardupilot) (GPL-3.0) or [PX4](https://github.com/PX4/PX4-Autopilot) (BSD-3) | **Share** | None |
| **Electric flap and trim drives** | Maker's drive units | Start from NASA's [1972 flap drive](https://ntrs.nasa.gov/citations/19720020377) and [F-18 flight tests](https://ntrs.nasa.gov/citations/20010056304) | **Design later** | Unknown |
| **Cockpit displays, attitude and air data** | Would bypass one supplier | [pyEfis](https://github.com/makerplane/pyEfis) (GPL-2.0) in the simulator only | **Buy** | None |
| **Autopilot for the crewed aircraft** | Nothing worth the risk | We design only the brackets, cables and force limits | **Buy** | None |
| **Transponder, radios, GPS, distress beacon** | Nothing | [Rule 91.225](https://www.law.cornell.edu/cfr/text/14/91.225) names the exact standards | **Buy** | None |
| **Traffic, terrain, weather radar, recorders** | Boxes a freighter need not carry | Reserve space and power; fit by kit | **Buy**, few | Radar left ashore: +4.6 kg plus fittings |

The radar figure is a [maker's weight through a dealer](https://www.seaerospace.com/sales/product/Garmin/GWX-75), 4.52 to 4.59 kg. That page also lists at most 2.5 A at 28 V, or 70 W, where our [load table](../../../models/systems/electrical_loads.csv) assumes 120 W. A transponder that also receives other aircraft weighs [1.41 to 1.45 kg](https://www8.garmin.com/aviation/brochures/adsb.pdf).

## Best three opportunities

**1. The water warning unit, with its evidence published.** Our [prototype logic](../../../models/systems/warning_logic.py) asks the pilot "land or water?" and compares the answer with the wheels. A second check is now available: [US 6,927,702](https://patents.google.com/patent/US6927702B2/en), a surface sensor compared with the wheel position, is shown as expired in June 2022. One sensor on one wavelength also leaves out the two wavelengths that the active patent's apparatus and method claims require. For slow leaks, count how long each bilge pump runs, as an [expired 1979 boat patent](https://patents.google.com/patent/US4341178A/en) describes. Needs a patent lawyer's check.
   *First free test:* rewrite the logic in under 500 lines of C and run every mix of wheel position, surface, height and one failed sensor. **Pass:** no dangerous mix stays silent, no safe mix gives a red warning, every branch is exercised, and every line traces to a requirement.

**2. Controls that a pilot can move without power.** The Cessna SkyCourier weighs the same 8,618 kg and is certified with [manual flight controls](https://aopa.org/news-and-media/all-news/2022/march/14/cessna-skycourier--certified), which suggests that we need no powered boost. [NACA Report 797](https://ntrs.nasa.gov/citations/19930091874) (1944) found that spring tabs give satisfactory elevator forces from about 7,300 to 136,000 kg, so we are near its lower end. It names the balance weight needed to prevent flutter as a main objection, and that matters on twin booms.
   *First free test:* reproduce the report's 7,300 kg example within 10%, then calculate our own forces. **Pass:** reaching the structural limit in a pull-up takes 222 to 334 N (50 to 75 lbf), the range given by 2016 rules 23.155 and 23.143. If a plain elevator already passes, leave the tabs out.

**3. The loading and water-landing planner.** It would turn our own models into something a pilot can use: enter pallets, fuel, temperature and waves, and see whether the trip is safe. [Avare](https://github.com/apps4av/avare) (BSD-style) and [Enroute](https://github.com/Akaflieg-Freiburg/enroute) (GPL-3.0) already provide free maps. Boeing's on-board weighing patent, [US 7,967,244](https://patents.google.com/patent/US7967244B2/en), is shown as lapsed in June 2023 for unpaid fees. Our technology card AVI-039 says it could run to March 2028 if fees were paid, so that card needs an update.
   *First free test:* 1,000 random loadings through the planner and through a separately written hand method. **Pass:** weight within 1 kg, balance within 0.1% of wing chord, and every out-of-limit loading refused by both.

## More detail on two items

**Waves.** NASA measured [wave profiles with an aircraft laser](https://secwww.jhuapl.edu/techdigest/Content/techdigest/pdf/V08-N01/08-01-Walsh.pdf) and removed the aircraft's own motion with an accelerometer. The Thales claim needs a radar pointed along the swell and two named Doppler sums, so a laser height record leaves those out. Needs a patent lawyer's check. NOAA's [wave model](https://github.com/NOAA-EMC/WW3) is open (LGPL-3.0), but sheltered bays are smaller than its grid. *First free test:* simulated seas from 0.2 to 1.5 m, 20-second passes at 60 m/s, with realistic sensor errors. **Pass:** wave height within 0.15 m or 20%, whichever is larger, in 90% of passes.

**Approval evidence.** Open starting points are the [RACK turnstile example](https://github.com/ge-high-assurance/RACK/wiki/Turnstile-Example) and a [DO-178 case study](https://github.com/wfpotter/DO178_Case_Study), both BSD-3, plus a Montreal [landing-gear software specification](https://etsmtl.ca/en/news/creation-logiciels-avionique), whose licence we did not find. NASA's [Copilot](https://github.com/Copilot-Language/copilot) (BSD-3) writes small monitors in C. A free tool whose output replaces a human check may itself need approval.

## Keep buying

- **Displays, autopilot and air data.** A wrong attitude or a runaway servo can kill, so the evidence would reach grade A or B. Later, ask for a supplier whose data connections are documented, so that we can change makers.
- **Radios, transponder, GPS and beacon.** They must work with everyone else's equipment, and radio approval comes on top. Our version would weigh and cost more.
- **Emergency automatic landing.** Garmin's [US 10,620,641](https://patents.google.com/patent/US10620641B2/en) is active to 2037. Its claims cover choosing a destination, flying there, telling the user what is happening and landing without a pilot. Other family members were not read. Keep water-landing automation on the uncrewed model for now.

## What we could not check

- **faa.gov refused automated reading**, so AC 120-76E, AC 91-78A and the NORSEE policy itself were not read. AC 23.1309-1E came from the project's library copy. A person can open them in a browser.
- RTCA and ASTM standards were not opened. The accepted industry method for today's Level 1 aircraft may give different software grades.
- Weights of installed autopilots, recorders, traffic units and wheel-warning kits. Our unit weights are estimates.
- Transport Canada's tablet circular and a [San Diego wave-laser data set](https://library.ucsd.edu/dc/object/bb3148999x) refused access. The data set would be a real-world check for the wave method.
- OnSpeed's newest version: its manual is reported to say GPL-3.0, but the repository was not found at the address given.
- Patent status comes from Google Patents. No full patent search was done on tabs, planners or hull sensors, and non-US rules were not checked.
