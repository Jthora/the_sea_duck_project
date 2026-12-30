# Keeping our ideas free to use

*Policy set by the project owner on 2026-12-30.*

This project files no patents. It publishes everything it designs, dated and detailed enough to build from, so that nobody can patent the same thing later. Anyone may build on the work. Whoever has the best idea and engineers it best should win, not whoever controls the most paperwork.

The same policy covers [PhysForge](https://github.com/Jthora/PhysForge), the simulation repository linked into this one. This page is not legal advice, and any legal question still needs a patent lawyer's check.

## What publishing does

A patent must be new and not obvious on the day it is filed. Anything made public before that day counts against it, in any country or language. In [Europe](https://www.epo.org/en/legal/guidelines-epc/2026/g_iv_1.html) this includes any public document, and the [US](https://www.law.cornell.edu/uscode/text/35/102) works the same way.

- **It blocks** patents on what we describe and on obvious changes to it.
- **It does not block** a genuine improvement that we did not describe. Someone who out-engineers us can still patent their own step, and the detail of our documents decides how big that step must be.
- **It does nothing** about applications filed before we publish. Applications usually stay secret for 18 months, so publish early.
- **It ends our own chance** of a patent: at once in Europe, and after one year in the US. The owner has accepted this.

## What makes a disclosure count

| Need | Why | Source |
|---|---|---|
| Enough detail for a skilled person to build it | Text that only names an idea does not stop a patent | [US examiners' manual 2121](https://www.uspto.gov/web/offices/pac/mpep/s2121.html), [EPO](https://www.epo.org/en/legal/guidelines-epc/2026/g_iv_2.html) |
| Exact values as well as ranges | Others cannot claim a narrow slice of a range that is already published with examples | [Manual 2144](https://www.uspto.gov/web/offices/pac/mpep/s2144.html) |
| Named combinations, not long menus | A reader must be able to picture the combination at once | [Manual 2131](https://www.uspto.gov/web/offices/pac/mpep/s2131.html) |
| Ordinary search words and classification codes | Examiners search with words and codes | [Manual 904](https://www.uspto.gov/web/offices/pac/mpep/s904.html) |
| A date that others can check | Git commit dates can be set by anyone. Archive copies carry independent dates | [Manual 2128](https://www.uspto.gov/web/offices/pac/mpep/s2128.html), [EPO](https://www.epo.org/en/legal/guidelines-epc/2026/g_iv_7_5_4.html) |

## How we do it

1. **Write** each design or idea from [TEMPLATE.md](TEMPLATE.md) as `PA-0000-short-name.md` in this folder, with the next free number. The [index](index.md) lists those already published.
2. **Act as a rival.** Someone else, a person or an AI agent, asks: "Which narrow version could I still patent?" Add text that closes each gap, with values and a way to build it.
3. **Check** it with `python3 tools/prior_art.py`. This finds unfilled template text and missing sections, and updates the [index](index.md) and the file fingerprints in `manifest.json`.
4. **Push** it. The push makes it public.
5. **Copy** it to dated archives.
   - The Internet Archive's Wayback Machine, after every push of new disclosures. US examiners accept its dates. `python3 tools/prior_art.py --archive` sends the files' addresses there and records the copies in `archive-log.csv`. The owner has approved this step in advance.
   - The others below need a maintainer to approve each copy.
   - [Software Heritage](https://archive.softwareheritage.org/save/) for the whole repository, using its web form.
   - [Zenodo](https://about.zenodo.org/policies/), which gives each GitHub release a permanent identifier. It needs the owner's account.
   - [Technical Disclosure Commons](https://www.tdcommons.org/faq.html) for the strongest ideas. It is free, and it says Google Patents can search it.

All five steps cost nothing.

## When someone files anyway

We watch new applications in our field. When one claims something we published, we prepare the documents and a short explanation, and a maintainer decides whether to send them.

| Route | When | Official fee |
|---|---|---|
| [US third-party submission](https://www.uspto.gov/patents/initiatives/third-party-preissuance-submissions) | Before the patent is allowed | [Free](https://www.ecfr.gov/current/title-37/section-1.290) for a first set of up to three documents |
| [European observations](https://www.epo.org/en/searching-for-patents/legal/observations) | Any time after publication | Free, and [may be anonymous](https://www.epo.org/en/legal/guidelines-epc/2026/e_vi_3.html) |
| [European opposition](https://www.epo.org/en/legal/epc/2020/a99.html) | Within nine months of grant | €880 |
| US re-examination or review | After grant | $2,710 and up; not a $0 route |

## What to leave out of a disclosure

- Views on whether someone's patent is valid or whether we infringe it. In the US, a court can [raise damages](https://www.law.cornell.edu/uscode/text/35/284) for knowing infringement. Keep such notes for a lawyer.
- Anything made for military use, because export rules apply to it.
- Private details, the text of paid standards, copied drawings, and names or characters from the show.
- Anything that an employer, university or funder owns.

## Limits

- Prior art works only if an examiner finds it or someone raises it, which is why copies go to places examiners search.
- In aviation, an approved design and the test data behind it are often a stronger hold on a market than any patent. Our published analyses and tests make that step cheaper for everyone.
- Prior art works under any licence. Our [licences](../../LICENSE) decide how people may copy and change the files. Anyone who sells a changed design must publish the change on the same terms, and the hardware licence then gives everyone a patent licence for it.
