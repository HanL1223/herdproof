# HerdProof

**Checks whether a cattle farm's records add up, for lenders. Emissions evidence comes from the same checks.**

> **Paused, 24 December 2026.** We found few likely buyers, small losses, and a competitor already working with them. HerdProof restarts only if a lender asks to pay for a trial. See the [business review](docs/BUSINESS_REVIEW.md).
>
> **Status: working demo, not a product.** All farm data is synthetic and every name is fictional. The emissions engine is a simplified, unofficial version of the standard Australian beef method, and the bank scoring factors are illustrative. No bank has agreed to pay for it yet.

[Interactive demo](demo/index.html) (one offline HTML file: GitHub shows its source, so download it and open it in a browser) · [Business review](docs/BUSINESS_REVIEW.md) · [Product brief](docs/PRODUCT_BRIEF.md) · [Data access review](docs/DATA_ACCESS_REVIEW.md) · [Real data guide](docs/REAL_DATA.md) · [Quickstart](#quickstart)

## At a glance

**What it does first.** A herd check: does the herd declared to a lender match the farm's own records and its cattle movement report? It shows the gap in head and in dollars, and what to ask the farmer next. A sealed emissions report comes from the same checks.

**Business model.** A lender pays A$150 per herd check, at loan start or yearly review. Emissions evidence is an extra (A$50–150 per farm a year). Farmers pay nothing. All prices are untested.

**How we use APIs.** The herd check needs none: the farmer gives their numbers and their own movement report. APIs could collect the same data automatically later. Satellite data is open, so it needs nobody's permission.

**Is it working?** The herd check works in the demo on typed-in numbers. The rest of the demo uses made-up data. The code for two data sources is written and tested offline, but **neither has been run against the real service yet**.

**Is it a good business?** No, on what we know today. Lenders can use estimates for emissions, a competitor already works with several of them, and the livestock losses we found are small. The [business review](docs/BUSINESS_REVIEW.md) has the evidence and what would change our mind.

| Source | What we use it for | Can we register today? | ABN needed? | Our code |
|---|---|---|---|---|
| Digital Earth Australia (satellite) | Tree cover for the deforestation check, ground cover, farm area | **Yes, no account needed.** Free, and commercial use is allowed with credit | No | Built |
| AgriWebb (farm software) | Herd numbers, sales, purchases, weights, paddocks | **Not on our own.** AgriWebb staff issue every key, and the farm's account administrator must approve | Not listed in their docs; ask | Built, waiting for a key |
| NLIS (national cattle movements, run by ISC) | Independent check on sales and purchases | **No, not yet.** ISC approves the sign-up, then assesses the software before giving real access | **Yes.** The agreement asks for an ABN and at least A$5 million of public and product liability insurance | Not built |
| Cibo Labs (pasture satellite) | Whether the land can carry the recorded herd | **No.** Needs a paid commercial licence. Optional | Expect yes | Not built |
| **Farmer's own numbers and NLIS report** | The herd check, without AgriWebb or NLIS access | **Yes, nothing to register** | No | **Typed in: built.** File upload: planned |

- **What we can do today without an ABN:** run a herd check with a farmer's own numbers, and run the real satellite check on any farm boundary.
- **ABN and GST.** An ABN is free to apply for once you are starting a business. GST registration is only compulsory from A$75,000 turnover a year.
- **The gap.** The herd check relies on what the farmer provides. An automatic feed needs AgriWebb's or ISC's agreement, and neither is open to us today.

Sign-up rules checked 22 Dec 2026 from public docs; we have not submitted any application. Steps and links: [docs/REAL_DATA.md](docs/REAL_DATA.md#registration-and-abn).

## HerdProof in 60 seconds

- **What it is.** A service that checks a cattle farm's records against its movements and turns the result into something a lender can rely on: first a herd check, then a sealed emissions *evidence pack*.
- **Who it helps.** Lenders whose security is cattle and who have no stock-tracking tool of their own. Banks that report the emissions tied to their loans can use the same checks.
- **Farmers use it free.** They choose, purpose by purpose, who sees what, and can withdraw consent at any time.
- **What it never does.** HerdProof never sells, pools or shares raw farm data. Banks receive figures, flags and a tamper-evident seal, not animal-level records.
- **How it learns.** HerdProof plans to train its own models on de-identified data, from farmers who switch that on. No model has been trained yet.

## Contents

- [At a glance](#at-a-glance)
- [How HerdProof solves it](#how-herdproof-solves-it)
- [Background: why banks now count farm emissions](#background-why-banks-now-count-farm-emissions)
- [The problem](#the-problem)
- [See it in the demo](#see-it-in-the-demo)
- [Where the data comes from](#where-the-data-comes-from)
- [Where the money comes from](#where-the-money-comes-from)
- [Risks](#risks)
- [Next step](#next-step)
- [Quickstart](#quickstart)
- [Architecture](#architecture)
- [Methodology and limitations](#methodology-and-limitations)
- [Project layout](#project-layout)
- [Licence and attribution](#licence-and-attribution)
- [Sources](#sources)

## How HerdProof solves it

Two terms in the diagram: **DEA** is Digital Earth Australia, Geoscience Australia's free satellite data service. **PCAF** is the global standard banks use to score the quality of their emissions data, from 1 (best, independently verified) to 5 (worst, a sector-average guess).

```mermaid
flowchart TB
    G(["Grazier: free, consents"]) --> AW["Herd records<br/>AgriWebb or upload"] & NL["NLIS<br/>cattle movements"] & SAT["Satellite (DEA)<br/>land and tree cover"]
    AW & NL & SAT --> HP["HerdProof<br/>cross-checks + emissions engine"]
    HP --> PK["Sealed evidence pack"]
    PK -- grazier shares --> L["Lender portfolio<br/>PCAF score, reported vs estimated"]
    HP -. "opted-in, de-identified" .-> P["Processor cohort (later)"]
    L == "pays A$ per farm per year" ==> HP
    P -. "cohort licence (later)" .-> HP
```

For each farm that consents, HerdProof:

1. **Cross-checks** the farm's records against independent sources. Sales and purchases in the farm's herd records (from AgriWebb, the farm record-keeping software the demo uses, or an upload) are compared with NLIS, the national livestock ID and movement database. Herd numbers are compared with what satellite pasture data says the land can carry. Seven checks give a confidence score out of 100.
2. **Calculates** the farm's emissions with the standard Australian beef method, the Greenhouse Accounting Framework (GAF). The demo uses a simplified, unofficial version; a real product would call the official free engine.
3. **Scores** the bank's data quality on the PCAF scale, before and after. A connected farm scores 2. A pack that cross-checks well is marked **assurance-ready**: organised so an independent assurer (an outside professional who checks reported numbers) can sign it off. It reaches score 1 only after that sign-off. **HerdProof never awards itself score 1.**
4. **Checks for deforestation** against the 31 December 2020 cut-off used by the EU Deforestation Regulation (**EUDR**), using satellite tree-cover history.
5. **Seals** the result in an evidence pack with a digital fingerprint (a SHA-256 hash). Anyone can re-check it; changing one number breaks the seal.
6. **Shows lenders a portfolio view**, including how much of the loan book is backed by reported data rather than estimates.

The grazier stays in control. Sharing is a separate consent for each lender, and it can be revoked:

```mermaid
sequenceDiagram
    actor G as Grazier
    participant H as HerdProof
    actor L as Lender
    G->>H: Connect AgriWebb, link NLIS
    H->>H: Cross-check and seal
    G->>H: Share with lender
    H-->>L: Sealed evidence pack
    L->>H: Verify
    H-->>L: Hash valid, consent active
    G->>H: Revoke sharing
    L->>H: Fetch pack again
    H-->>L: Stub only, content withheld
    L->>H: Verify stored copy
    H-->>L: Hash valid, consent withdrawn
```

## Background: why banks now count farm emissions

Australia is phasing in mandatory climate reporting. The first group of large companies reports for financial years starting 1 January 2025, the second from 1 July 2026 and the third from 1 July 2027.

The rules include **Scope 3** emissions: those from a company's wider chain, outside its own operations. For a bank, the biggest Scope 3 item is the emissions of the businesses it lends to, called **financed emissions**. Scope 3 is required from each company's second reporting year.

Beef matters because the numbers concentrate there. Westpac reports that agriculture is about 2% of its lending but about 26% of its financed emissions, and about 80% of that comes from livestock. Lenders hold more than A$140 billion of agricultural credit, and banks supply about 93% of rural finance.

Three recent changes add pressure:

- A December 2025 accounting standard (AASB S2025-1) lets companies limit this part of Scope 3 to financed emissions, so banks' effort now goes on their loans.
- Commonwealth guidance on financed emissions (3 November 2026) names the Regional Investment Corporation (RIC) and the Clean Energy Finance Corporation (CEFC) as required reporters. It asks them to show which data is reported and which is estimated, and how much of the portfolio each covers.
- Companies have reduced legal exposure for Scope 3 statements only for financial years starting up to 31 December 2027. After that, weak figures carry normal legal risk.

## The problem

- **Lenders guess.** Banks mostly estimate a farm's emissions from sector averages, such as emissions per dollar lent. An average cannot tell a good borrower from a poor one, cannot support pricing and is hard to defend to an auditor. Some banks already price emissions: NAB offers a 1.15% rate discount on agribusiness finance that cuts emissions. A discount like that needs farm-level evidence.
- **Farmers are tired of it.** Graziers (cattle farmers) get repeated data requests from banks and meat buyers. Many distrust anything labelled "carbon" and worry their data will be resold.
- **Meat processors have the same gap.** About 98.5% of the emissions in boxed beef sit in processors' own Scope 3. They hold thousands of supplier records but only broad carcase-based estimates, and no property-level evidence on deforestation.

When someone asks "how do you know?", the honest answer today is "we don't".

## See it in the demo

`demo/index.html` (synthetic data, FY2025-26, as at 20 Nov 2026). Grazier: Ellie Marsh, Kurrajong Downs (PIC QBRJ1293, Central Highlands, QLD). Lender: Ironbark Rural Bank (facility L1-864713). Every figure below is from the synthetic demo; it shows how the product works, not results from real farms. IDs shown assume the benchmark switch from step 2 is on; with it off, the report and pack leave out the benchmark and get different IDs.

1. **Connect the farm records (grazier).** On "Connect and consent", click **Connect AgriWebb**. A simulated AgriWebb screen asks for read-only access to animals, records and paddocks, with no write access and no financial data. Sharing with anyone else needs a separate consent. Click **Allow read access**.
2. **Link the PIC and opt in to benchmarks.** Click **Link PIC** (the property identification code used by NLIS). The sources now read: AgriWebb 4,051 animals, records and paddocks; NLIS 121 movements; satellite 21 observations. Switch on "Include my farm in de-identified regional benchmarks". Each consent is separate, with a plain "sees / never sees" list, and nothing is on until she turns it on.

   ![Connect and consent](docs/images/walkthrough/02-consent.jpg)

3. **Cross-checks and deforestation check.** Click **Next: See my footprint**. Intensity is 14.4 kg CO2e per kg liveweight (+2.0% against the Australia median of 14.1), with gross emissions of 820 t CO2e. All 7 cross-checks pass, so confidence is 100/100: for example, 121 AgriWebb sales match NLIS off-movements, and the closing herd of 510 head equals the 510 implied by recorded events. Woody cover is "Clear: deforestation-free".

   ![Footprint, cross-checked](docs/images/walkthrough/03-cross-checked-footprint.jpg)

4. **Seal and share (grazier).** Go through Levers to "Lender-ready report". Her report is sealed as HP-EA2F-5586-021C. Click **Share with Ironbark Rural Bank**. Ironbark receives its own evidence pack, HP-511B-8FB3-6576, and its PCAF score for this loan moves from 4 to 2.
5. **The bank's portfolio moves (lender).** Click **Next: See the lender's view**. Now 11 of 25 borrowers share evidence. The portfolio PCAF score moves from 4.0 to 3.1 (2.9 once assurance-ready packs are independently assured). Coverage: 5 assurance-ready, 6 farm-reported, 14 proxy. Financed emissions are 5,803 t CO2e, against a proxy-only estimate of 5,730 t. "Reported vs estimated": 44% reported, 56% still estimated, the split the Commonwealth guidance asks for. Before Ellie shared, it stood at 10 of 25, 4.0 to 3.2, 38% reported.

   ![Lender portfolio](docs/images/walkthrough/05-lender-portfolio.jpg)

6. **The pack verifies.** In the borrowers table, click **Kurrajong Downs**, then **Verify**. The browser recomputes the hash and shows "Intact". The pack shows score 4 before (PCAF option 3a) and 2 now (option 1b), attribution factor 0.272 and financed emissions of 223 t CO2e (was 199).

   ![Evidence pack verified](docs/images/walkthrough/06-pack-verified.jpg)

7. **Tampering is caught.** Click **Tamper test**. Gross emissions are edited to 738 t and the result reads "Tampered": the hash no longer matches. Verify keeps failing until you click **Restore original**.
8. **Revoke.** Close the pack, return to "Lender-ready report" and click **Revoke sharing**. The portfolio falls back to 10 of 25, and Kurrajong Downs shows "Revoked: consent withdrawn". Its pack now returns only a "content withheld" stub, but **Verify stored copy** still shows "Hash valid" and "Consent withdrawn" (`{"valid": true, "consent_active": false}`).

The demo's **Processor** view shows a de-identified supplier cohort for two processors. **How it works** and **Why HerdProof** cover the consent rules, the comparison with free calculators and the risks.

The live API (without the demo's simulated share) shows Ironbark at 4.0 to 3.24 (3.06 once assured) with 10 of 25 sharing, and Riverbend Agri Finance at 3.32 to 2.64 (2.05 once assured).

## Where the data comes from

**Short answer: the data that matters most is held by a few parties, and none offers an open API for this use.** The [data access review](docs/DATA_ACCESS_REVIEW.md) (Dec 2026) covers every holder, the access routes, edge cases and open questions. Its verdict: the plan is feasible only if HerdProof accepts herd records from any source and onboards farms through the lender, rather than depending on two gated APIs.

| Source | What it is | Access | What it can and cannot prove |
|---|---|---|---|
| **Herd records: AgriWebb** | Farm record-keeping software; more than 15% of the national herd in 2022 | GraphQL API. Credentials are issued by AgriWebb staff, and the farmer approves each farm. Partner terms, including whether results may go to a lender, are not public. | Shows what the farmer recorded. Cannot prove the records are complete or true. |
| **Herd records: upload** (planned) | An export from any farm app (for example Figured, which many farm accountants use), a spreadsheet, or the accountant's year-end livestock figures | The grazier or their accountant uploads it with the grazier's consent | Same as above. The only route that reaches farms on paper or other software. |
| **NLIS** (run by Integrity Systems Company, ISC) | The national livestock ID and movement database | A licence after ISC's multi-step application, or the grazier's own NLIS report. The licence bars passing data to others without ISC's consent, so sending results to a lender must be agreed in writing. A new NLIS is due late 2027. | Animals moving on and off the property: an independent check on recorded sales and purchases. The movement format is not published, so the demo models it. |
| **Satellite: Digital Earth Australia (DEA)** | Free public satellite products from Geoscience Australia | Open data, no key. The live adapter reads DEA's Landsat land cover and fractional (ground) cover products. | Tree cover over time for the deforestation check, ground cover and boundary area. No pasture biomass, so the stocking-rate check shows "not assessed". |
| **Clearing maps and boundaries** (planned) | Queensland and NSW SLATS clearing maps; state property boundaries | Open data (Queensland cadastre: CC BY 4.0; SLATS file licence to confirm) | Official mapped clearing, a second source for the deforestation check; parcel boundaries |
| **Satellite: Cibo Labs** | Commercial pasture biomass and cover | Available inside AgriWebb with paid add-ons; no public API spec found, so a commercial licence is needed | Pasture biomass, which makes the stocking-rate check possible. Optional. |

In the demo, the three connected sources are synthetic fixtures shaped like the real APIs; the satellite fixture includes biomass, as a Cibo Labs feed would. The demo shows the AgriWebb route because it is quickest to show; it is one route, not the only one. No single source proves the number: the value is in the cross-check. Status, access steps, costs and data terms per source are in [`docs/REAL_DATA.md`](docs/REAL_DATA.md).

## Where the money comes from

**All prices are hypotheses to test in a pilot, not validated numbers.**

| Payer | What they buy | Price hypothesis |
|---|---|---|
| Grazier | Footprint, benchmark, improvement levers, sealed report | Free |
| Smaller livestock lender or broker (first payer) | Herd check | A$150 per check; **a paid trial of 20 is the go threshold** |
| Lender (extra) | Evidence packs, PCAF scoring, portfolio view | A$50–150 per borrower farm per year |
| Meat processor (later) | De-identified supplier cohort, deforestation evidence | Not yet priced |
| Farm accountant (channel) | Bundled offer to clients at year end | Referral fee or reseller margin |

For scale: 1,000 herd checks at A$150 is A$150,000 a year. That is small, and we found no evidence of a much larger market. See [the business review](docs/BUSINESS_REVIEW.md#the-better-question-is-the-herd-really-there).

**Why this is not selling data.** A farmer's consent to share with a bank is not a right to resell. HerdProof never sells raw farm data, and never shares it raw. It trains its own models only on de-identified data from farmers who opt in, and it does not sell that data. Revenue comes from services: evidence packs, portfolio reporting and verification support.

## Risks

- **The need may be rare.** A leading livestock lender already tracks stock with its own tool, and the losses we found are small.
- **The name is taken.** A 2026 hackathon project called HerdProof also checks cattle counts for lenders. Check trademarks before using it.
- **Gated data.** The farm's herd records are spread across AgriWebb (more than 15% of the herd in 2022), other apps, spreadsheets and paper. AgriWebb's partner terms are not public, and it markets its own records to banks and processors. NLIS is run by one body, ISC, whose licence does not allow passing data on without its consent, and its new database is now due late 2027. See the [data access review](docs/DATA_ACCESS_REVIEW.md).
- **The obvious emissions buyer already uses estimates.** The RIC reports at the lowest data score and commits to no farm data collection. It has settled 3,397 loans since 2018; 99% of its customers are small-to-medium family farms and regional businesses. A further A$1 billion in loan funding has been committed, so the pool will grow, but even 1,000 beef borrowers at A$75 would be A$75,000 a year: too small to build on.
- **The free part is already free, and the channels are taken.** AgriWebb, a free, open-source engine (support funded to June 2028) and CSIRO's FarmPrint all offer footprint calculators. Ruminati is certified under the Australian Farm Data Code, sits inside AgriWebb, was announced by CommBank for its agribusiness customers from July 2024, and lets accountants work on client farms. Carcase-based estimates come close to verified footprints on average (11.7 vs 11.4 kg CO2e/kg).
- **PCAF score 2 is not certain.** A pack is a calculation from herd data. A lender may treat it as the borrower's own reported emissions (score 2), but an assurer could score it 3.
- **Demand has softened.** The red meat industry dropped its 2030 carbon-neutral target in June 2025, and the carbon-credit method for beef herds closed to new projects on 30 September 2025.
- **Estimates may stay acceptable.** ASIC stresses proportionality over precision for Scope 3, and NAB's program accepts baselines from free calculators. Banks may comply without borrower-level evidence.
- **EUDR is support, not a mandate.** The EU rule applies from 30 December 2026, but Australia is rated low risk, so importers run simplified due diligence.

What must be true:

1. Herd records for most of a lender's borrowers, by any route: AgriWebb (with terms that allow sharing derived results with a lender the grazier chooses; benchmarks need their own right), a file export, a spreadsheet or the accountant's year-end figures. This is the largest dependency.
2. Movement evidence: the grazier's own NLIS report, or an ISC licence scoped to the consenting property with ISC's written consent to share derived results with lenders. The new NLIS is due late 2027.
3. A lender pays: for a herd check first, or for reported-not-estimated emissions coverage.
4. Assurers accept multi-source cross-checks as evidence for limited assurance, or HerdProof partners with one.
5. Proxies stay "not good enough" for borrower-level pricing. If they are accepted at PCAF 2, the case weakens.
6. Satellite rights: Cibo Labs (or similar) allows derived figures in packs, or free DEA data is good enough for lenders.
7. Lender-led onboarding works: the lender shares its borrower list and invites borrowers, and the borrowing entity consents. AgriWebb covered more than 15% of the national herd in 2022, so most borrowers will come through other routes.
8. Lenders want more than estimates (see above).

**What the demo does not prove.** All data is synthetic. The emissions engine is unofficial. The scoring factors are illustrative. No source has been run against its real service yet (see [Real data](docs/REAL_DATA.md)). Nobody has shown they will pay.

## Next step

**HerdProof is paused.** No more building, and no applications for AgriWebb or NLIS access.

**What would restart it:** one lender pays for a trial of 20 herd checks at A$150. The most likely are smaller livestock lenders without their own tracking tool.

If you talk to one anyway, the messages, questions and consent wording are in the [field test kit](docs/FIELD_TEST.md), and the data we would use is in the [data plan](docs/DATA_PLAN.md).

---

## Quickstart

Requires [uv](https://docs.astral.sh/uv/), which installs a matching Python (3.12 or 3.13) itself. `demo/index.html` is committed, so you can open it without building anything. Commands are for Windows PowerShell:

```powershell
# Install uv once
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"

git clone https://github.com/HanL1223/herdproof
cd herdproof
uv sync                        # dbt-core, dbt-duckdb, DuckDB, FastAPI
uv run herdproof build         # generate synthetic data, ingest consented sources, dbt build (~20 s)
uv run herdproof export-demo   # rebuild demo\index.html from the warehouse
start demo\index.html          # works offline

uv run herdproof serve         # API docs at http://127.0.0.1:8000/docs
# then, in a second terminal:
Invoke-RestMethod http://127.0.0.1:8000/lenders/L1/portfolio -Headers @{ "X-Demo-Principal" = "lender:L1" }
```

**macOS / Linux:** install uv with `curl -LsSf https://astral.sh/uv/install.sh | sh`, open the demo with `open demo/index.html` (Linux: `xdg-open`), and call the API with `curl -H "X-Demo-Principal: lender:L1" http://127.0.0.1:8000/lenders/L1/portfolio`. Every other command is the same.

**Other commands**

```powershell
uv run herdproof pack --farm F002 --lender L1 --out pack.json   # lender evidence pack (needs lender_share consent)
uv run herdproof pack --farm F001 --out report.json             # grazier report
uv run herdproof verify pack.json                               # exit code 1 if tampered
uv run herdproof build --skip-generate                          # re-ingest and re-model only
```

`build` writes synthetic fixtures, landing files and the DuckDB warehouse to `data/` (not committed; reproducible from `HERDPROOF_SEED`). Stop `serve` before `build`, which recreates the DuckDB file. `demo/index.html` is byte-identical across rebuilds.

**Real data.** `pull-live` swaps one demo farm's data for real API data and rebuilds. DEA satellite data works today with no key: `uv sync --extra dea`, then `uv run herdproof pull-live --source dea --farm F001 --boundary farm.geojson`. AgriWebb needs credentials from AgriWebb; NLIS and Cibo Labs need licences. See [`docs/REAL_DATA.md`](docs/REAL_DATA.md).

**Optional AI summaries.** `uv sync --extra ai`, then set `ANTHROPIC_API_KEY` (PowerShell: `$env:ANTHROPIC_API_KEY="..."`). `HERDPROOF_LLM_MODEL` overrides the default model. Without a key, or if a call fails, summaries come from fixed templates. The AI only rewrites facts already in the pack and never computes numbers.

### API

Every route except `/health` and `/verify` needs a demo principal header, for example `X-Demo-Principal: lender:L1`.

| Method | Path | Purpose |
|---|---|---|
| GET | `/connect/{source}/callback?farm_id&code` | Mock AgriWebb authorisation or NLIS PIC link |
| GET, POST, DELETE | `/farms/{id}/consents[/{purpose}]` | List, grant and revoke purpose-bound consents |
| GET | `/farms/{id}/consents/history` | Append-only grant and revoke events |
| GET | `/farms/{id}`, `/farms/{id}/footprint`, `/levers`, `/reconciliation`, `/deforestation`, `/report` | Grazier's own results and sealed report |
| GET | `/benchmarks` | Published benchmarks (consenting farms only, k >= 5 with complementary suppression) |
| GET | `/lenders/{id}/portfolio` | PCAF before and after; farm figures only for consenting borrowers |
| POST | `/lenders/{id}/borrowers/{farm}/evidence-pack` | Issue a lender pack; **403** without `lender_share:{id}` consent |
| GET | `/packs/{pack_id}` | Fetch a pack; a revoked lender pack returns a `{"status": "revoked"}` stub |
| POST | `/verify` | Recompute the hash, check the registry and whether consent is still active |
| GET | `/processors/{id}/cohort` | De-identified supplier cohort (suppressed below k = 5) |

## Architecture

```mermaid
flowchart TB
    SRC["AgriWebb · NLIS · satellite<br/>fixtures or pull-live"] --> CG{"Consent gate"}
    CG --> AD["Source adapters"] --> RAW[("Raw tables in DuckDB")]
    RAW --> DBT["dbt: staging → intermediate → marts"]
    DBT --> SVC["Services: live consent checks"]
    SVC --> PACK["Evidence packs: SHA-256 sealed"]
    SVC & PACK --> API["FastAPI"]
    SVC & PACK --> EXP["export-demo → demo/index.html"]
```

| Decision | Why |
|---|---|
| **dbt-core + dbt-duckdb**, Snowflake-portable SQL | Runs on a laptop in seconds with no cloud account. Models use dbt cross-database macros, `QUALIFY`, `percentile_cont ... within group` and `* exclude`, all supported by Snowflake, so production is a profile swap to `dbt-snowflake`. Lineage gives an auditor a readable path from source row to number |
| **Source adapters** behind one `SourceAdapter` contract | Each source lands typed raw tables per consented farm. The demo replays recorded fixtures; `pull-live` swaps in a live HTTP client without touching models |
| **Append-only consent ledger** | Grants and revocations are events, never updates, so "who could see what, when" is provable. Lender reads check the live ledger; benchmarks and cohorts apply consent at each rebuild |
| **Purpose-bound consents with scopes** | Connecting a source only lets HerdProof compute the grazier's own results. `lender_share:<lender>`, `regional_benchmark`, `processor_cohort` and `model_training` are separate, with scopes (`footprint`, `reconciliation`, `deforestation`, `herd_detail`). Packs include the benchmark comparison only while `regional_benchmark` is on. Designed to align with the [Australian Farm Data Code](https://nff.org.au/programs/australian-farm-data-code/) and Privacy Act APPs 3, 6 and 11 |
| **k-anonymity with complementary suppression** | Benchmarks and cohorts publish only at k >= 5. A level (benchmark regions, benchmark states, a processor's state segments) publishes only if every segment in it clears k, so a small segment cannot be worked out by subtraction. P25-P75 needs 10 or more farms. In the demo data this leaves only the national benchmark published |
| **SHA-256 sealed packs with source snapshots** | Canonical-JSON hash plus a hash of the exact raw rows each source contributed. Anyone can re-verify, including in the browser |
| **Demo-principal auth stub** | `X-Demo-Principal` demonstrates the access rules (a farm sees only itself, a lender only its borrowers). It is not authentication; production would use OAuth2 / Cognito |
| **AI summaries with offline fallback** | An LLM only rewrites facts already in the pack. Without a key, templates write the summary, so the demo always runs offline |
| **Python entry points, no shell scripts** | One `herdproof` CLI works the same on Windows and Unix |

**Path to production (sketch, AWS ap-southeast-2):** API Gateway + ECS Fargate for this FastAPI app; Cognito for grazier, lender and processor tenants; Aurora PostgreSQL for the consent ledger and pack registry; EventBridge + Step Functions running adapters, with tokens in Secrets Manager; S3 landing in Parquet; Snowflake via Snowpipe with the same dbt project; KMS asymmetric keys to sign packs on top of the hash; Claude via Amazon Bedrock to keep farm data onshore; AIA's engine for footprints. Satellite: a licensed provider such as Cibo Labs if per-property derived use can be licensed, otherwise DEA's public Landsat products (Sentinel-2 indices later).

## Methodology and limitations

- **Engine.** Core GAF beef Scope 1 equations ported to SQL from AIA's emissions-calculators v3.0.2 (`fct_farm_footprint`): dry-matter intake (Minson and McDonald), enteric CH4 at 20.7 g/kg DMI, manure CH4, faecal and urinary N2O with IPCC-default indirect fractions, plus fertiliser, urea, lime, fuel, state Scope 2 electricity and purchased cattle. GWP is AR5 (CH4 28, N2O 265). The port is unofficial and not validated by AIA. AIA asks integrators not to alter its logic, so production should call AIA's engine and keep the SQL port for reconciliation and what-ifs.
- **Simplifications.** Seasons are FY quarters; calves under 200 days are excluded and replaced by a cow lactation uplift; diet quality by zone and season is approximate; plantings use a flat sequestration rate; northern-herd parameters are illustrative.
- **Intensity.** (Scope 1 + 2 + purchased-cattle Scope 3) / liveweight produced, where liveweight produced = sold - purchased + closing - opening.
- **Cross-checks.** Seven weighted checks (seed `ref_reconciliation_checks`). Confidence is the weighted score over checks that could be assessed; thresholds are heuristic.
- **PCAF (business loans).** Baseline is option 3b, 3a or 2b depending on what the lender holds. Connected farms score 2 (option 1b). When all three sources are assessed, confidence is at least 75 and the deforestation check is clear, the pack is **assurance-ready**; it reaches score 1 (1a) only after third-party verification, which HerdProof never self-awards. The portfolio shows both the score today and the score once assured. Financed emissions attribute Scope 1 + 2 only, using outstanding / total assets. **Proxy factors are illustrative**: roughly right on average, wrong per farm.
- **Deforestation.** Baseline woody area at 31 Dec 2020. "Review" if a later observation falls more than max(10 ha, 2% of baseline) below it; "insufficient data" with fewer than 3 post-cut-off observations. Review is not fail, because clearing can be lawful.
- **Benchmarks.** Consenting farms only. Each farm is compared with the most local published level (region, then state, then national).
- **Levers.** First-order what-ifs on the farm's own numbers, indicative only.

| Component | Status |
|---|---|
| Warehouse, models, cross-checks, PCAF, deforestation, benchmarks | **Real** dbt-core + dbt-duckdb logic |
| Consent ledger, evidence packs, hashing, verification, revocation | **Real** logic |
| FastAPI service and access rules | **Real**, with a **demo auth stub** |
| AI summaries | **Real** Anthropic client when a key is set; templates otherwise |
| Farm, lender and processor data | **Synthetic**: seeded generator, 56 farms in QLD, NSW, VIC and NT, 41 connected, about 22k animals and 113k records, with deliberate NLIS mismatches, phantom animals, unrecorded sales, under-mapped paddocks, post-2020 clearing and cloud gaps |
| AgriWebb | **Mocked fixtures** shaped from AgriWebb's public GraphQL docs; a live client is built and needs AgriWebb credentials |
| NLIS movements | **Mocked**; field names are modelled because the payload is not published |
| Satellite | **Mocked**, provider-agnostic; **real** DEA Landsat data for one farm with `pull-live --source dea` |
| AgriWebb authorisation screen | **Simulated** dialog and callback endpoint |

The consent model, personas and full research notes are in [`docs/PRODUCT_BRIEF.md`](docs/PRODUCT_BRIEF.md).

## Project layout

```
docs/
  BUSINESS_REVIEW.md        is it doable, valuable and worth doing; when to stop
  DATA_PLAN.md              data to start with, what only we would hold, and consent
  FIELD_TEST.md             messages, questions and consent wording for the first five lenders
  PRODUCT_BRIEF.md          problem, personas, consent model, journeys, risks, data sources
  REAL_DATA.md              pulling real data: status, access steps and terms per source
  images/walkthrough/       README screenshots
src/herdproof/
  cli.py                    `herdproof` entry point: build, pull-live, export-demo, serve, pack, verify
  config.py                 paths and settings (HERDPROOF_* environment variables)
  synth.py                  seeded synthetic farms, herds, NLIS, satellite and lenders
  adapters/                 SourceAdapter contract, AgriWebb/NLIS/satellite adapters, live AgriWebb and DEA clients
  ingest.py                 consent-gated extract-load into DuckDB raw tables
  consent.py                append-only, purpose-bound consent ledger
  transform.py              runs `dbt build` in a child process
  services.py               read model over marts; lender reads check live consent
  levers.py                 quantified improvement levers
  evidence.py               evidence packs: assemble, snapshot-hash, seal, verify, register
  narrative.py              AI summary writer with template fallback
  api.py                    FastAPI service
  export.py                 embeds backend output into the demo template
  web/index.html            demo template (inline CSS and JS; only Google Fonts load from the network)
warehouse/                  dbt project: seeds, staging, intermediate, marts, macros
demo/index.html             built, self-contained demo (about 350 KB)
NOTICE                      third-party attribution (AIA and DEA, CC BY 4.0)
```

## Licence and attribution

Copyright (c) 2026 Han Li. Proprietary: you may view the code and run the demo to evaluate it; copying, redistribution and commercial use need written permission. See [`LICENSE`](LICENSE).

Parts of the footprint model and emission-factor seeds are adapted from the **AIA Environmental Accounting Platform emissions-calculators** (Agricultural Innovation Australia), licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/); those adapted parts remain under CC BY 4.0. This is an unofficial derivative, not reviewed or validated by AIA. Real satellite figures from `pull-live --source dea` are calculated from Digital Earth Australia products (Geoscience Australia, CC BY 4.0). Details and changes are in [`NOTICE`](NOTICE).

Farm, lender and processor names in the demo are fictional.

## Sources

- ASIC reporting groups and start dates: https://www.asic.gov.au/about-asic/news-centre/find-a-media-release/2024-releases/24-205mr-asic-urges-businesses-to-prepare-for-mandatory-climate-reporting/
- Scope 3 from second reporting period (Anthesis): https://www.anthesisgroup.com/au/regulations/asrs-aasb-s2/
- Scope 3 modified liability (BDO): https://www.bdo.com.au/en-au/insights/esg-sustainability/asic-provides-guidance-on-the-modified-liability-settings-for-mandatory-sustainability-reporting
- AASB S2025-1 (Dec 2025): https://standards.aasb.gov.au/sites/default/files/2025-12/AASBS2025-1_ES_12-25.pdf
- Commonwealth financed-emissions guidance (3 Nov 2026; RIC and CEFC named): https://www.finance.gov.au/sites/default/files/2026-11/financed-emissions-guidance.pdf
- AUASB 2026 work plan (financed-emissions assurance guidance): https://www.auasb.gov.au/media/ec5nq4l4/auasb-workplanoverview-15jun2026.pdf
- PCAF 2026–28 standard priorities: https://carbonaccountingfinancials.com/en/newsitem/pcaf-announces-new-standard-development-priorities
- Westpac 2% / 26% / ~80%: https://bankingday.com/westpac-takes-on-herd
- Ag credit >A$140B, banks ~93%: https://www.ausbanking.org.au/wp-content/uploads/2025/11/254512-Agri-report_WEB.pdf
- NAB 1.15% emissions-reduction discount: https://www.nab.com.au/news/business-banking/nab-cefc-discount
- NAB program baselines from free calculators: https://www.nab.com.au/news/business-banking/from-fleece-to-footprint--reducing-emissions-in-ultrafine-wool-production
- ASIC Scope 3 proportionality (Deloitte summary, Aug–Sep 2026): https://www.deloitte.com/au/en/services/audit-assurance/analysis/clarity-corporate-reporting-august-september-2026.html
- AMPC 98.5% and 11.7 vs 11.4: https://ampc.com.au/media/o3zmlbzz/ampc-showcase-3-things-about-scope-3-publish.pdf
- MLA beef fast facts 2025 (53,964 cattle businesses; 30.4M head, Jun 2024): https://www.mla.com.au/globalassets/mla-corporate/prices--markets/documents/trends--analysis/fast-facts--maps/mla_beef-fast-facts-2025_301025.pdf
- AgriWebb >15% of national herd (Oct 2022): https://techcrunch.com/2022/10/10/agriwebbs-software-seeks-to-boost-yields-lower-environmental-impacts-for-farmers-and-ranchers/
- AgriWebb GAF calculator: https://help.agriwebb.com/en/articles/11846390-greenhouse-accounting-framework
- CSIRO FarmPrint launch (24 Feb 2026): https://www.csiro.au/en/news/All/News/2026/February/CSIRO-unveils-new-tool-to-help-farmers-measure-environmental-footprint
- AIA emissions-calculators (CC BY 4.0, support funded to June 2028): https://github.com/aginnovationaustralia/emissions-calculators
- AIA free EAP access, grant to June 2028: https://www.agriculture.gov.au/agriculture-land/farm-food-drought/climatechange/greenhouse-gas-accounting/grant-program
- Australian Farm Data Code (NFF): https://nff.org.au/programs/australian-farm-data-code/
- Ruminati CBA pilot: https://commbank.com.au/articles/newsroom/2024/02/cba-emissions-calculator-ruminati.html
- RIC A$1 billion new loan funding: https://www.ric.gov.au/news/ric-welcomes-australian-government-commitment-1-billion-boost-new-funding
- Rabobank: https://www.rabobank.com.au/media-releases/2024/cultivating-clarity-understanding-emissions-basics-increasingly-important-for-Australias-farm-sector
- CN30 dropped: https://www.beefcentral.com/news/aus-red-meat-sector-drops-carbon-neutral-2030-target/
- ACCU beef cattle herd management method: https://cer.gov.au/schemes/australian-carbon-credit-unit-scheme/accu-scheme-methods/beef-cattle-herd-management-method
- EUDR application 30 Dec 2026: https://www.addleshawgoddard.com/en/insights/insights-briefings/2026/retail-consumer/eu-deforestation-regulation-final-countdown-to-application-30-december-2026/
- EC rates Australia low risk: https://www.beefcentral.com/news/european-commission-declares-australia-low-risk-for-deforestation/
- Data-source access: [AgriWebb docs](https://docs.agriwebb.com) · [AgriWebb Marketplace](https://help.agriwebb.com/en/articles/6976821-agriwebb-marketplace) · [ISC API](https://www.integritysystems.com.au/about/api/) · [ISC Developer Portal](https://developer.integritysystems.com.au/get-started) · [Cibo Labs in AgriWebb](https://help.agriwebb.com/en/articles/3245061-cibolabs-integration) · [Cibo Labs products](https://www.cibolabs.com.au/products) · [DEA Land Cover](https://knowledge.dea.ga.gov.au/data/product/dea-land-cover-landsat/) · [DEA Fractional Cover Percentiles](https://knowledge.dea.ga.gov.au/data/product/dea-fractional-cover-percentiles-landsat/)
