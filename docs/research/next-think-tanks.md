# Plans for the next two think tanks

*Written 2026-12-29 16:05 CST. Approved by the project owner. The credibility group started 2026-12-29 16:33 CST. The solar group ran from 16:40 to 17:12 CST the same day. Its [results](solar-think-tank/README.md) replace the first estimates below.*

A think tank here is a group of AI agents that work on one question from different sides. One member then tries to break the result, and another combines what survives into a plan.

The earlier groups wrote about 148,000 words. These two have different instructions: each member produces a working file that someone can run or open, plus a report of 1,200 words or fewer. The final summary fits on two pages.

## Think tank A: how do we stop this being a pipe dream?

**Main question:** what must exist digitally before a serious partner would work with us?

**Proposed test of success:** an independent engineer can download the project, repeat the main results, and find that the aircraft closes. "Closes" means that weight, range, balance, flotation, stability and takeoff power all work in the same design. Known errors must be stated.

### What exists on 29 December 2026

| Item | State |
|---|---|
| 3D model in Blender | A concept shape exists and resizes from one number. It is empty inside |
| Drawings | One three-view drawing. No structural, wiring or system drawings |
| Requirements | 6 goals and 14 aircraft requirements |
| Simulation tools | 13 tools installed and passing a basic check. None validated for design yet |
| Real-data check | A 1934 hull rebuilt in 3D floats within about 3% of the published draft. One copy of the table, not yet double-checked |
| Avionics | Research only. No architecture, load list or wiring diagram |

### Members

| Member | Question | Working file |
|---|---|---|
| 1. Shape and drawings | What does the model need inside, and which drawings are needed at each stage? | Model with hold, ramp, doors, engines, gear and people; a drawing list with status |
| 2. Weight and balance | Does the aircraft close at 8,618 kg? | Part-by-part weights, tested on three real aircraft without looking first |
| 3. Simulation | How much effort do useful simulations take? | The smallest useful version of each simulation, run and timed, with memory use |
| 4. Avionics and electrics | What do we buy, design or write ourselves? | System diagram, failure list, electrical load table, and a simulated cockpit connected to a flight model |
| 5. Credibility | What did comparable projects have in hand when serious partners joined? | A dated evidence table and a proposed threshold |
| 6. Partners and ownership | Is there something better than a company? | Comparison of a university group, non-profit, cooperative, steward-owned company, design consultancy and joint venture |
| 7. Integrator | Do all these results fit in one aircraft? | One table of sizes, weights, balance, floating, stability, takeoff and range, with every gap shown |
| 8. Outside skeptic | Can a stranger repeat this, and where does it fail? | A fresh-copy test log and a ranked list of faults |
| 9. Planner | What is the shortest path to the threshold? | A staged plan with effort, evidence and decision points |

Members 1 to 6 work at the same time. Member 7 joins their results, member 8 tries to break them, and member 9 writes the plan.

**Avionics starting point.** The first crewed aircraft would normally buy certified displays, radios and autopilot. We can still produce the system design, wiring diagrams, load tables, failure study and simulator digitally. Our own flight software would fly first on an uncrewed model. Certified hardware, laboratory tests and approval signatures cannot be produced digitally.

## Think tank B: solar skin and the electrical system

**Main question:** if solar cells are built into the upper surfaces, what are they worth in range, electrical independence, emergencies and power on the ground?

### First estimates

These come from the [solar report](future-energy/5-solar-surfaces.md) and a fresh calculation at 8,618 kg, with 2.25 m² of drag area, 115 knots and an electric drive of about 74% overall efficiency. They are estimates for the group to challenge.

| Question | First estimate |
|---|---|
| Power needed to cruise on electricity | About 560 kW |
| Solar power in flight, 34 m² of today's panels | 3 to 7 kW, or about 1% |
| One tropical day parked, 23 kWh | About 9 km of electric cruise |
| One day with better cells over more area, 60 kWh | About 23 km |
| Two weeks parked, if all of it could be stored | About 120 km, but the battery would need to hold 320 kWh |
| Glide from 3,000 m with no power | About 36 km and 12 minutes |
| Effect of 7 kW on the glide | Sinks about 1.5% more slowly |
| Energy for two minutes at 300 kW, for a powered landing | 10 kWh |

So sunlight gives kilometres of range per day of parking. Hundreds of kilometres would need weeks of storage. Solar power alone cannot hold the aircraft up or power a landing.

A small separate battery changes the emergency case. Around 10 kWh could give two minutes of useful thrust, and solar panels could keep that battery full. The same battery could run radios, instruments and pumps after all fuel is lost, including after landing on water. This is the most promising idea to test.

### Members

| Member | Question | Working file |
|---|---|---|
| 1. Sun and surfaces | How much energy lands on our real shape by hour, season, heading and place? | Calculation using the concept model, including shade and curved surfaces |
| 2. Skin and structure | Can cells be built into printed skin that bends, heats, meets salt water and lightning, and needs inspection? | Three layer designs with weights and a small panel test plan |
| 3. Electrical system | How should solar, batteries, generators and fuel cells share the work? | Wiring diagram and hour-by-hour energy model |
| 4. Range and cruise | What is gained at 90, 115, 130 and 160 knots? | Results for battery-electric, hydrogen-electric and hydrogen with a separate solar-charged battery |
| 5. Emergencies | What still works after fuel, generator or main battery loss? | Failure table, glide map, powered-landing energy and survival power after a water landing |
| 6. Power on the ground | What could a parked aircraft run for a clinic, a radio station or its own hydrogen system? | Daily energy budgets for the tropics, middle latitudes and bad weather |
| 7. Skeptic | Does each kilogram earn its place? | Comparison with extra battery, extra fuel, a ram-air turbine and fold-out ground panels |
| 8. Planner | What should be fitted first, later or never? | Recommendation with proving tests |

A ram-air turbine is a small propeller that drops into the airflow to make emergency power.

**Powertrain rule for the comparison.** One version lets the hydrogen system power everything. The other gives instruments, radios, pumps and controls their own solar-charged battery. The group must show the hydrogen saved, the weight added and what still works after each failure.

## Order, effort and records

Both groups run at the same time. The solar group starts from the provisional numbers in `models/energy/inputs.json`. When the credibility group finishes its weight table, 3D model and electrical load list, those numbers replace the provisional ones and the solar scripts are run again.

The propulsion think tank had 9 agents and took about 47 minutes. These groups are slightly smaller but do more computing. Allow about an hour each, or longer because they share a computer with 8 GB of memory.

Results go in `docs/research/credibility-think-tank/` and `docs/research/solar-think-tank/`. Each report carries its start and finish time, sources, scripts and unanswered questions. The final summaries are added to the [research log](README.md), and any correction goes in [decisions](../decisions.md).
