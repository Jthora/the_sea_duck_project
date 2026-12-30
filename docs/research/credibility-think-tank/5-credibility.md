# What made partners take a project seriously

*Research report. Started 2026-12-29 16:33 CST, finished 2026-12-29 16:46 CST. Later corrections are in [decisions](../../decisions.md).*

## Short answer

**A partner can say yes to a purely digital design. In our cases, the ones that ended well usually had trusted people behind them.** We compared 41 projects in an [evidence table](credibility-evidence.csv). In 20, we found only ideas, drawings, studies or simulations when backers first joined. Eight of those 20 later delivered, and at least seven of the eight had a relevant track record.

**We score 8 out of 30 today.** Two gaps matter most: nobody is named as responsible, and [our first weight study](../../../analysis/AP-001_empty-weight/) says the present design does not work. At its central empty weight of 7,220 kg it cannot carry 1,000 kg any useful distance. The 600 nm (1,111 km) mission needs about 5,775 kg.

Digital work alone can lift the score to about 19. The rest needs people, a physical test and some money.

## What the cases show

| Result so far | Projects | Test hardware existed first | Relevant track record shown |
|---|---|---|---|
| Delivered its main aim | 13 | 4 | 10 |
| Partly delivered | 5 | 3 | 2 |
| Still open | 10 | 4 | 4 |
| Stalled, ended or failed | 13 | 5 | 4 |

Test hardware did not separate success from failure here. A track record did. One AI agent coded the table and some entries are "unknown", so treat this as a clue.

**Five useful examples**

- **SpaceShipOne:** the funder first met the designer in 1996. The agreement came [after a specific design was found](https://thespacereview.com/article/1829/1).
- **Solar Impulse:** about [30 university experts studied the idea for a year](https://spectrum.ieee.org/around-the-world-in-a-solar-plane) while its leader was still looking for sponsors.
- **Quest Kodiak:** a mission aviation group raised about [$5.5 million, to be repaid in aircraft](https://avweb.com/leadnews/with-a-mission/). It needed the aircraft itself. Quest still needed another $20 million (added 2026-12-29).
- **OpenSky M-02J:** an artist [flew a scale model, then found an aircraft builder](https://kitplanes.com/?p=137850). It is the closest match to us.
- **White Rabbit:** several laboratories shared one timing problem and [built an open design together](https://white-rabbit-collaboration-website.web.cern.ch/?p=771). Users with a shared need may suit us better than a single company.

**How projects failed, and what we can do**

| Failure | Solution | Test |
|---|---|---|
| Raptor's empty weight was [1,344 lb (610 kg) over its first estimate](https://en.wikipedia.org/wiki/Raptor_Aircraft_Raptor) | Design for the heavy end of our estimate | Predict real aircraft without looking, and publish every miss |
| Dornier Seastar flew and had over 50 options and letters of intent, but [lacked production money](https://en.wikipedia.org/wiki/Dornier_Seastar) | Plan each stage to be useful if the next is never funded | Ask an outsider what remains valuable if we stop there |
| Moller sold shares on [claims beyond its tests](https://www.sec.gov/litigation/complaints/comp17987.htm) | Link every public claim to a result | A stranger traces ten claims to their files |
| MakerPlane, the nearest open aircraft project, [asked for $75,000](https://www.engadget.com/2013-07-29-makerplane-open-source-aircraft-campaign.html) before it had a flying model | Show one measured result first | A small, priced experiment finds a backer |

### Survivor bias

Failed projects often leave no record, so our table makes success look too common. One directory held [over 1,100 electric vertical-takeoff concepts](https://vtol.org/news/press-release-vfs-electric-vtol-directory-hits-1-100-designs) in 2025. We also chose the cases ourselves, and track records are easier to find for famous winners. The table shows what early support looked like. It cannot give our chance of success.

## Testing the proposed threshold

The proposal was that an independent engineer can download the project, repeat the main results and find that the aircraft closes.

- **It catches Raptor.** An honest weight check would have failed.
- **It misses Seastar.** Two flown prototypes did not solve the money problem.
- **It is stricter than history.** We found no aircraft partner who asked for a public, repeatable design. We need one because we have no track record to show.
- **It leaves out people, users and the next step.**

**Improved threshold:** *A named lead gives an outside engineer one fixed version. Within a day, that engineer repeats the main results and confirms in writing that one design meets its mission at the heavy end of its weight range, with misses shown. An operator has confirmed the need. The lead then asks for one small test with a price, a pass mark and a prediction already published.*

"Within a day" is our judgement. Passing makes a small partnership reasonable. It does not prove safety or pay for certification.

## Scored checklist

Each item scores 0 (missing), 1 (started) or 2 (someone else could rely on it). The scores are one agent's judgement at 16:46 CST, while other groups were still working. **D** is fully digital, **O** needs an owner's decision and **P** needs people, tests, legal steps or money.

| # | Item | Now | Needs |
|---|---|---|---|
| 1 | Named person responsible, in writing | 0 | P |
| 2 | Adviser with relevant aircraft experience | 0 | P |
| 3 | Licence, neutral name and a fixed public version | 0 | D, O |
| 4 | Clear mission and testable requirements | 1 | D |
| 5 | One set of dimensions feeds every calculation | 1 | D |
| 6 | Weight built up by part and tested blind | 1 | D |
| 7 | The design closes at the heavy end | 0 | D |
| 8 | Floating, flooding and water takeoff checked | 1 | D |
| 9 | Balance, stability and flutter checked | 1 | D |
| 10 | Tools compared with published tests, misses shown | 1 | D |
| 11 | Independent engineer repeats it and signs a review | 0 | P |
| 12 | A prediction published first, then a physical test | 0 | P |
| 13 | An operator confirms the need in writing | 0 | P |
| 14 | One small next test with price and pass mark | 1 | D |
| 15 | Hazards, legal owner and full cost path | 1 | Part D, part P |
| | **Total** | **8 / 30** | |

**Suggested gate:** at least 20 points, with no zero on items 1, 3, 6, 7, 11 or 13. We have not tested this number on other projects.

**Order of work**

1. Fix item 7 first. Change the mission, weight limit or shape until one design closes.
2. Name the lead and choose a licence. 
3. Freeze one version and let a stranger repeat it.
4. Ask an engineer to review it, and interview operators.
5. Publish a prediction, then test a scale hull or printed joint.

## An expert's first ten minutes

This is our judgement, informed by [DARPA's standard questions](https://www.darpa.mil/about/heilmeier-catechism) and [NASA's eight factors for trusting simulations](https://ntrs.nasa.gov/api/citations/20090005963/downloads/20090005963.pdf).

| Minute | They look for | What they find today |
|---|---|---|
| 0-2 | Who is responsible, and what do you want from me? | No named lead or single request |
| 2-4 | Empty weight as a share of takeoff weight | About 84% at the central estimate; the mission needs 67% |
| 4-6 | Balance point, step, waterline, ramp sill and propellers on one drawing | Three outside views; an inside layout is under way |
| 6-8 | Cargo against distance, and flight on one engine | First cargo table exists; it misses the goal |
| 8-10 | One plot against real test data, then its raw file | Two validation cases under way, which is our best evidence |

## What we could not check

- Fourteen cases rely on Wikipedia alone. Five second sources were seen only as search excerpts, and Replica 55 comes from an earlier project report.
- Dates conflict for SpaceShipOne and are approximate for 11 others.
- We found no private contracts, so partners may have seen evidence that was never published.
