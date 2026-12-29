# HerdProof

**A quick check that the cattle behind a farm loan add up.**

**Status: active, testing if lenders will pay.** Working demo and check. No customers and no real farm data yet.

[Demo](demo/index.html) (download and open) · [Demo guide](docs/DEMO.md) · [Business review](docs/BUSINESS_REVIEW.md) · [Data plan](docs/DATA_PLAN.md) · [Engineering guide](docs/ENGINEERING.md) · [Field test kit](docs/FIELD_TEST.md)

## The short version

**The problem.** Some farmers borrow money and promise their cattle to the lender if they cannot pay it back. The lender relies on the number of cattle the farmer reports. Smaller lenders may have no easy way to check it.

**What we do.** The farmer gives us their cattle numbers and their own copy of the official movement report. We check if they match what the lender was told. If not, we show the gap and what to ask. We do not count cattle or say anyone lied.

| | |
|---|---|
| **Who pays** | Small livestock lenders: A$300 a check |
| **What we earn** | About A$240 a check after costs. One founder covers costs at 500 checks a year |
| **Our main data** | The farmer's own numbers, given with consent. They are what the paid report is made from |
| **What APIs do** | Help only. The check needs none. Later they could collect the same numbers automatically |
| **What only we would have** | What the lender was **told** against what the records **explain**, plus the **reason** for each gap and how it was settled |
| **What is proven** | The sums work, on real average farm figures for seven states and territories with made-up stories, and in 20,000 random cases |
| **What is not** | That any lender will pay. Big lenders can already check for themselves. All prices are guesses |

**Next:** five 15-minute calls to small livestock lenders. We go on if one pays for 20 checks, and then orders again. If none has paid by 31 March 2027 (proposed), we decide whether to carry on.

```mermaid
flowchart LR
  L["<b>Lender pays</b>"] --> Y["<b>Farmer says yes</b><br/>form 1"]
  Y --> N["<b>Farmer gives</b><br/>cattle numbers and<br/>movement report"]
  N --> C["<b>We do the sums</b>"]
  C --> R["<b>Report</b><br/>any gap, and what to ask"]
  C --> F["<b>Form 2</b><br/>straight to the farmer"]
  F -- "if they tick yes" --> D[("<b>Our own dataset</b><br/>no names")]
  D -. "5 or more farms" .-> S["Group results,<br/>and better checks"]
```

**Try it now:** open the demo. It starts on *Herd check*. Pick a farm, then a story, to see what the check finds. Then choose *Print or save report* to see what a lender would get.

---

# The full version

**Business:** [Problem](#the-problem) · [How the check works](#how-the-check-works) · [Business model](#business-model) · [Unique data](#our-unique-data) · [APIs](#how-we-use-apis) · [Risks](#risks) · [Milestones](#milestones-and-funding)
**Engineering:** [Overview](#engineering) · [Run it](#run-it) · [Words we use](#words-we-use) · [Sources](#sources)

## The problem

Australian livestock lending was [estimated at A$7 billion in 2022][beef]. Cattle move, die and get sold, so the number on a loan file goes out of date.

- **Large lenders** can already look. One big lender's [terms][terms] give it access to the farmer's account in the official movement system (NLIS).
- **Smaller lenders** may rely on what the farmer sends. We have not confirmed how they check today. That is the first question on our calls.
- **Farmers** answer the same questions again and again, and an honest gap can look bad.

## How the check works

1. **From the farm's records:** starting herd, plus calves and cattle bought, minus deaths and sales.
2. **From official movements:** the same sum, using cattle that came on and left.
3. **Compare both** with the number the lender was told.
4. **Show the gap,** what it is worth, and what to ask. Innocent reasons come first, such as cattle grazing on someone else's land.

**In the demo's made-up example** (choose *Small made-up farm* in the list), the lender was told 700 cattle. The records explain 648. The other 52 are worth A$78,000 at A$1,500 each.

**What real farm figures tell us.** The government's farm survey, [ABARES][abares], covers beef farms in 2024–25:

- The average beef farm held 871 cattle. A count that is 5% out is 44 cattle, worth about A$69,000 at the average sale price of about A$1,570.
- About 1 in 8 cattle that left a farm were moved to other land, not sold. So a gap often has an innocent reason, and asking first is the right approach.

**Limits.** The starting herd, calves, deaths and cattle away are the farmer's own figures. We do not check them. A gap is a question, not proof of wrongdoing.

## Business model

A small livestock lender would pay for each herd check. Farmers pay HerdProof nothing, but a lender may pass on the fee if its loan terms allow. The report is made from numbers the farmer agreed to give. These prices are guesses; nobody has paid.

| Price per check, before GST (*assumed*) | Cost per check (*assumed*) | Left after costs | Checks a year, founder alone (A$120,000) | Checks a year, two people (A$300,000) |
|---|---|---|---|---|
| A$150 | A$60 | A$90 | 1,334 | 3,334 |
| **A$300, the price to test** | A$60 | **A$240** | **500** | **1,250** |
| A$300, if costs double | A$120 | A$180 | 667 | 1,667 |
| A$600 | A$60 | A$540 | 223 | 556 |

500 or 1,250 checks is about 2.1% or 5.4% of Australian farmers who borrow against cattle. That market size is a rough guess. If only 1 borrower in 10 is with a lender that needs us (*assumed*), it is 21% or 54%, which is hard. The [business review](docs/BUSINESS_REVIEW.md#do-the-sums-work) shows the sums and sources.

**We never sell farm data.** In a herd check, the lender sees the herd totals and movement totals the farmer agreed to give. Learning from a farmer's numbers, or using them in group results, needs a [separate yes](docs/FIELD_TEST.md#5-consent-forms).

**One lender order.** 20 checks at A$300 is A$6,000, with about A$4,800 left after costs. The first order proves interest. The second one starts to prove a business.

**What could grow it, if lenders pay.** These are ideas, not in the sums.

1. **Repeat checks.** A loan reviewed every year needs a check every year.
2. **Group results,** from 5 or more farms that agreed. No price or buyer yet.
3. **Emissions reports.** The [demo](docs/DEMO.md) shows them. Banks can use estimates today, so nobody has to buy them.

## Our unique data

**This is the most important asset, and today it is empty.** The code to collect it is built and tested. No real farm is in it.

### How we capture it

```mermaid
flowchart LR
  A["<b>1. Farmer signs form 1</b><br/>yes to one check"] --> B["<b>2. Farmer gives cattle numbers<br/>and their own NLIS report</b>"]
  B --> C["<b>3. HerdProof does the sums</b>"]
  C --> D["<b>4. Lender sees totals,<br/>any gap and the reasons</b>"]
  C --> E["<b>5. Farmer gets form 2</b><br/>straight from HerdProof"]
  E -- "only if they tick yes" --> F["<b>6. We keep the numbers</b><br/>no name or exact place"]
```

1. **Form 1 covers one check for one lender.** It lets the lender see the totals, any gap and the farmer's reasons. We delete the numbers and the report within 90 days, unless the farmer agrees to more.
2. **Form 2 is optional and separate.** It has three choices: let HerdProof learn from the numbers, count them in group results of 5 or more farms, which we may be paid for, and let us ask later how a gap was settled.
3. **The lender is never told** what the farmer chose on form 2, so there is less pressure to say yes.
4. **Farmers can change their mind.** We then delete their check and their numbers. The lender may keep a report it already has, and models already trained or group results already shared cannot be undone.

ISC must first confirm that totals from a farmer's own NLIS report may go to a lender. Until ISC also agrees in writing, that report is not used for learning or group results. The exact words are in the [consent forms](docs/FIELD_TEST.md#5-consent-forms).

### What makes it unique

Each result we keep joins up facts that sit in different places today:

| We keep | Who else has it? |
|---|---|
| The number the **lender was told** against the number the **farm's records explain** | Each lender sees only its own loans |
| The **reason** for each gap, such as cattle grazing on other land | Only the farmer can tell us |
| How the gap was **settled** | Not in NLIS or farm software, as far as we know |

The register never holds a name, farm code (PIC), tag number, exact place, lender or any figure from the official report. If a farmer ticks the follow-up box, their contact details and receipt number sit in a separate list, used only to ask how a gap was settled. Farmers can still share their own data with anyone. Only the collection is ours. More in the [data plan](docs/DATA_PLAN.md).

### How it grows

Lenders pay for each check, so customers pay for the data to be collected.

| Farms that agreed | What it lets us do |
|---|---|
| 0 (today) | Nothing to sell but the check itself |
| 5 in one state | Share a first group result |
| 100 or more (*assumed*) | Learn which gaps are usually innocent, and ask better questions |

**Why it could last.** The sums are easy to copy. The reasons and how each gap was settled are not in any official system we know of.

## How we use APIs

| | Data the farmer gives us | Data from APIs |
|---|---|---|
| **What it is for** | **The check itself, and what we earn from** | Starting and supporting: could collect the same numbers automatically |
| **Who controls it** | The farmer | The company or agency that runs the API |
| **Do we keep it?** | For the check. Longer only if the farmer agrees | Not today: no real API is connected |
| **Do we sell it?** | Never the farmer's own numbers. We sell the report | Never |

### What each API is used for

**The herd check needs no API.** We have written code for the ones marked *built* and tried it on sample data, but **we have not connected a real account to any of them yet**.

| API | What we would use it for | Can we sign up today? | ABN needed? | Our code |
|---|---|---|---|---|
| AgriWebb (farm software) | Fetch herd numbers, sales, purchases, weights and paddocks, so the farmer does not type them | **Not on our own.** AgriWebb staff issue every key, and the farm must approve | Not listed; ask | Built, waiting for a key |
| NLIS (run by ISC) | Fetch official cattle movements, to compare with sales and purchases | **Not yet.** ISC must approve us and test our software | **Yes,** and at least A$5 million of liability insurance | Not built; made-up data in the demo |
| Digital Earth Australia (satellite) | See tree and ground cover, for the emissions demo. It cannot see cattle | **Yes, no account needed.** Free, with credit | No | Built |
| Cibo Labs (pasture satellite) | Check if the land could feed that many cattle | **No.** Needs a paid licence. Optional | Expect yes | Not built |

**ABN.** It is free. We must get one before the first paid check. GST is only compulsory from A$75,000 of sales a year.

Checked 22 December 2026 from public documents; we have not applied anywhere. More: [how to sign up](docs/REAL_DATA.md#registration-and-abn) and [every source reviewed](docs/DATA_ACCESS_REVIEW.md).

## Risks

- **Lenders may not need it.** Big ones already track cattle through NLIS, and the losses we found are small.
- **Farmers may not trust it.** They may say yes only because a lender asked.
- **The data has limits.** The check relies on what the farmer gives. ISC has not confirmed that totals from a farmer's own NLIS report may go to a lender. We must ask before the first paid check.
- **It is easy to copy, and the name is taken** by another project.
- **Farmers may say no on form 2.** The unique data depends on how many tick yes. We do not know, and will count it from the first check.
- **It may be too small.** Two people would need about half of the borrowers we think we can reach.

**What must be true:** lenders must pay, farmers must agree, and we must be allowed to use the data.

## Milestones and funding

| Stage | What we do | Go on if | Cost (*assumed*) |
|---|---|---|---|
| 1. Prove demand | Five 15-minute calls to small lenders | One wants 20 checks at A$300 | Founder's time |
| 2. Get allowed | Ask ISC in writing. Get an ABN, an insurance quote and a lawyer's check of the forms | ISC says yes | Quotes needed |
| 3. Paid trial | 20 checks for one lender | The same lender orders again | A$1,200 of check costs, against A$6,000 of sales |
| 4. Grow | Add lenders, and read the official report file directly | 500 checks a year | One founder for a year: A$120,000 |

If no lender has paid by 31 March 2027 (proposed), we decide whether to carry on. **Funding is mainly for stage 4.** Stages 1 and 3 answer whether this deserves it. The questions and forms are in the [field test kit](docs/FIELD_TEST.md).

## Engineering

**In short:** a small, tested core that does the paid job, and a larger emissions demo around it. Full detail, evidence and known gaps are in the [engineering guide](docs/ENGINEERING.md).

| Part | What it is | State |
|---|---|---|
| Herd check | `herd_check.py`: four comparisons, with impossible numbers refused | Works |
| Herd register | `register.py`: consent, receipts, withdrawal, scrambled codes, safe group results, training rows without names | Works, empty |
| Demo page | One HTML file. Numbers typed in stay in the browser | Works offline |
| API connectors | AgriWebb and satellite clients, with pacing and retries | Not connected. AgriWebb needs a key; the satellite service is off until 5 January 2027 |
| Data pipeline | DuckDB and dbt: farm data cleaned, cross-checked and turned into sealed reports | Works on made-up data |
| Checks | Lint and tests, run by hand: `uv run ruff check src tests` and `uv run pytest` | In place. They also check that the demo page and the Python code agree (needs Node.js). Automatic checks on GitHub are not set up yet |

**Choices an engineer may ask about**

- **Few dependencies in the core.** The check and register use only Python's standard library.
- **Consent is a log, not a switch.** In the wider demo every yes and no is stored, and lender access follows the latest one.
- **Two separate forms.** The farmer's answer on form 2 never reaches the lender.
- **AI never makes a number.** It may reword facts already in a report. If it fails, a template does the job.
- **Emissions reports carry a fingerprint** that shows accidental or simple changes. They are not signed yet, and herd check reports have none.

**Not ready for production:** sign-in is a stub, the register is a local file, and the official report is typed in by hand. Each has a trigger for when to fix it in the [known gaps](docs/ENGINEERING.md#known-gaps).

## Run it

Needs [uv](https://docs.astral.sh/uv/), which installs Python and everything else.

```bash
git clone https://github.com/HanL1223/herdproof && cd herdproof
uv sync
uv run herdproof herd check examples/herd-sample.csv         # the herd check
uv run herdproof herd add examples/herd-sample.csv           # keep consented results
uv run pytest                                                # the tests
uv run herdproof build && uv run herdproof export-demo       # the full demo, about 20 seconds
```

Every command, setting and API route is in the [engineering guide](docs/ENGINEERING.md#commands).

## Words we use

- **NLIS:** the National Livestock Identification System, the official record of livestock moved between farms. ISC (Integrity Systems Company) runs it.
- **PIC:** the code that identifies a farm in NLIS.
- **ABN:** an Australian Business Number, which a business puts on its bills.
- **GST:** Australia's 10% sales tax.
- **API:** a way for two computer systems to share data.

## Licence and attribution

Copyright (c) 2026 Han Li. Proprietary: you may view the code and run the demo to evaluate it; copying, redistribution and commercial use need written permission. See [`LICENSE`](LICENSE).

Parts of the footprint model and emission-factor seeds are adapted from the **AIA Environmental Accounting Platform emissions-calculators** (Agricultural Innovation Australia), licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/); those adapted parts remain under CC BY 4.0. This is an unofficial derivative, not reviewed or validated by AIA. Real satellite figures from `pull-live --source dea` are calculated from Digital Earth Australia products (Geoscience Australia, CC BY 4.0). Details and changes are in [`NOTICE`](NOTICE).

Farm, lender and processor names in the demo are fictional.

## Sources

Market and money: linked in the [business review](docs/BUSINESS_REVIEW.md). Emissions rules: listed in the [product brief](docs/PRODUCT_BRIEF.md#sources).

- Commonwealth financed-emissions guidance (3 Nov 2026; RIC and CEFC named): https://www.finance.gov.au/sites/default/files/2026-11/financed-emissions-guidance.pdf
- AIA emissions-calculators (CC BY 4.0, support funded to June 2028): https://github.com/aginnovationaustralia/emissions-calculators
- Australian Farm Data Code (NFF): https://nff.org.au/programs/australian-farm-data-code/
- Data-source access: [AgriWebb docs](https://docs.agriwebb.com) · [AgriWebb Marketplace](https://help.agriwebb.com/en/articles/6976821-agriwebb-marketplace) · [ISC API](https://www.integritysystems.com.au/about/api/) · [ISC Developer Portal](https://developer.integritysystems.com.au/get-started) · [Cibo Labs in AgriWebb](https://help.agriwebb.com/en/articles/3245061-cibolabs-integration) · [Cibo Labs products](https://www.cibolabs.com.au/products) · [DEA Land Cover](https://knowledge.dea.ga.gov.au/data/product/dea-land-cover-landsat/) · [DEA Fractional Cover Percentiles](https://knowledge.dea.ga.gov.au/data/product/dea-fractional-cover-percentiles-landsat/)

[beef]: https://www.beefcentral.com/news/livestock-financier-stockco-australia-bought-by-nzs-heartland-group/
[abares]: https://www.agriculture.gov.au/abares/data/farm-data-portal
[terms]: https://stockco.com.au/wp-content/uploads/2025/05/StockCo-MLA-Terms-and-Conditions-2025-04-30.pdf
