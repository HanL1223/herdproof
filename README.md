# HerdProof

**Checks whether a farm's cattle numbers add up.**

1. Some farmers borrow money and promise their cattle to the lender if they cannot pay it back.
2. HerdProof checks whether the number of cattle the farmer reports matches the farm's records and the official list of cattle moved on and off the farm.
3. If the numbers do not match, it shows the gap and what to ask. It does not count the cattle or say anyone lied.
4. The project is paused. No lender has agreed to pay, and big lenders can already check for themselves.
5. **What restarts it:** one lender paying for 20 checks.

**Whose data is it?** The farmer's. They give it to us, and choose if we may keep it. See [how we would collect it](#how-we-would-collect-data-with-consent).

**What are APIs for?** Only to help. The herd check does not need one. Later, they could collect the same numbers automatically. See [what each API is used for](#what-each-api-is-used-for).

> Paused means no building and no spending. The one job left is five 15-minute calls to lenders. If no lender pays for 20 checks by 31 March 2027 (proposed), close the project.

This is a working demo, not a product. All its farms, people and numbers are made up.

[Demo](demo/index.html) (download the file and open it in a browser) · [Business review](docs/BUSINESS_REVIEW.md) · [Data plan](docs/DATA_PLAN.md) · [Field test kit](docs/FIELD_TEST.md) · [Product brief](docs/PRODUCT_BRIEF.md) · [Data access review](docs/DATA_ACCESS_REVIEW.md) · [Real data guide](docs/REAL_DATA.md)

**Words we use**

- **NLIS:** the National Livestock Identification System, the official record of livestock moved between farms. ISC (Integrity Systems Company) runs it.
- **PIC:** the code that identifies a farm in NLIS.
- **ABN:** an Australian Business Number, which a business puts on its bills.
- **GST:** Australia's 10% sales tax.
- **API:** a way for two computer systems to share data.

## Contents

- [Where the money comes from](#where-the-money-comes-from)
- [Data and APIs](#data-and-apis)
- [Risks](#risks)
- [Next step](#next-step)
- [The full demo: emissions evidence](#the-full-demo-emissions-evidence)
- [See it in the demo](#see-it-in-the-demo)
- [Quickstart](#quickstart)
- [Architecture](#architecture)
- [Methodology and limitations](#methodology-and-limitations)
- [Project layout](#project-layout)
- [Licence and attribution](#licence-and-attribution)
- [Sources](#sources)

## Where the money comes from

A small livestock lender would pay for each herd check. Farmers pay HerdProof nothing, but a lender may pass on the fee if its loan terms allow. The report is made from numbers the farmer agreed to give. These prices are guesses; nobody has paid.

| Price per check, before GST (*assumed*) | Cost per check (*assumed*) | Left after costs | Checks a year, founder alone (A$120,000) | Checks a year, two people (A$300,000) |
|---|---|---|---|---|
| A$150 | A$60 | A$90 | 1,334 | 3,334 |
| **A$300, the price to test** | A$60 | **A$240** | **500** | **1,250** |
| A$300, if costs double | A$120 | A$180 | 667 | 1,667 |
| A$600 | A$60 | A$540 | 223 | 556 |

500 or 1,250 checks is about 2.1% or 5.4% of Australian farmers who borrow against cattle. That market size is a rough guess. If only 1 borrower in 10 is with a lender that needs us (*assumed*), it is 21% or 54%, which is hard. The [business review](docs/BUSINESS_REVIEW.md#do-the-sums-work) shows the sums and sources.

**We never sell farm data.** In a herd check, the lender sees the herd totals and movement totals the farmer agreed to give. Learning from a farmer's numbers, or using them in group results, needs a [separate yes](docs/FIELD_TEST.md#5-consent-forms).

## Data and APIs

| | Data the farmer gives us | Data from APIs |
|---|---|---|
| **What it is** | Their cattle numbers, their own NLIS report, and the reason for any gap | Farm software records, NLIS movements and satellite pictures |
| **What it is for** | **The herd check itself, and what we earn from** | Help only: could collect the same numbers automatically later |
| **Who controls it** | The farmer, who chooses to share it | The company or agency that runs the API |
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

### How we would collect data with consent

HerdProof is paused, so **no real farm data has been collected**. This is the plan.

```mermaid
flowchart LR
  A["<b>1. Farmer signs form 1</b><br/>yes to one check"] --> B["<b>2. Farmer gives cattle numbers<br/>and their own NLIS report</b>"]
  B --> C["<b>3. HerdProof does the sums</b>"]
  C --> D["<b>4. Lender sees totals,<br/>any gap and the reasons</b>"]
  C --> E["<b>5. Farmer gets form 2</b><br/>straight from HerdProof"]
  E -- "only if they tick yes" --> F["<b>6. We keep the numbers</b><br/>no name or exact place"]
```

1. **Form 1 covers one check for one lender.** It lets the lender see the totals, any gap and the farmer's reasons.
2. **Form 2 is optional and separate.** It has two choices: let HerdProof learn from the numbers, and count them in group results of 5 or more farms, which we may be paid for.
3. **The lender is never told** what the farmer chose on form 2, so there is less pressure to say yes.
4. **Farmers can change their mind.** We then delete their check and their numbers. The lender may keep a report it already has, and models already trained or group results already shared cannot be undone.

ISC must first confirm that totals from a farmer's own NLIS report may go to a lender. Until ISC also agrees in writing, that report is not used for learning or group results. The exact words are in the [consent forms](docs/FIELD_TEST.md#5-consent-forms).

### What would make our data unique

Each result we keep would join up facts that sit in different places today:

| We would keep | Who else has it? |
|---|---|
| The number the **lender was told** against the number the **farm's records explain** | Each lender sees only its own loans |
| The **reason** for each gap, such as cattle grazing on other land | Only the farmer can tell us |
| How the gap was **settled** | Not in NLIS or farm software, as far as we know |

**This collection does not exist yet.** The code to store it and to remove names is not built, and should not be until a lender pays and orders again. Farmers would stay free to share their own data with anyone. More in the [data plan](docs/DATA_PLAN.md).

## Risks

- **Lenders may not need it.** Big ones already track cattle through NLIS, and the losses we found are small.
- **Farmers may not trust it.** They may say yes only because a lender asked.
- **The data has limits.** The check relies on what the farmer gives. ISC has not confirmed that totals from a farmer's own NLIS report may go to a lender. We must ask before the first paid check.
- **It is easy to copy, and the name is taken** by another project.

What must be true:

1. Lenders must pay.
2. Farmers must agree.
3. We must be allowed to use the data.

## Next step

Paused means no building and no spending. The one job left is five 15-minute calls to lenders. If no lender pays for 20 checks by 31 March 2027 (proposed), close the project.

The message, questions and consent forms are in the [field test kit](docs/FIELD_TEST.md).

---

## The full demo: emissions evidence

The demo began as an emissions product. It works, but nobody needs to buy it from us today, so it is kept for reference. Background and sources are in the [product brief](docs/PRODUCT_BRIEF.md).

Two terms in the diagram: **DEA** is Digital Earth Australia, Geoscience Australia's free satellite data service. **PCAF** is the global standard banks use to score the quality of their emissions data, from 1 (best, independently verified) to 5 (worst, a sector-average guess).

```mermaid
flowchart TB
    G(["Grazier: free, consents"]) --> AW["Herd records<br/>AgriWebb or upload"] & NL["NLIS<br/>cattle movements"] & SAT["Satellite (DEA)<br/>land and tree cover"]
    AW & NL & SAT --> HP["HerdProof<br/>cross-checks + emissions engine"]
    HP --> PK["Sealed evidence pack"]
    PK -- grazier shares --> L["Lender portfolio<br/>PCAF score, reported vs estimated"]
    HP -. "group results, if farmers agree" .-> P["Meat processor (later)"]
    L == "pays per check" ==> HP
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

## See it in the demo

`demo/index.html` (synthetic data, FY2025-26, as at 20 Nov 2026). Grazier: Ellie Marsh, Kurrajong Downs (PIC QBRJ1293, Central Highlands, QLD). Lender: Ironbark Rural Bank (facility L1-864713). Every figure below is from the synthetic demo; it shows how the product works, not results from real farms. IDs shown assume the benchmark switch from step 2 is on; with it off, the report and pack leave out the benchmark and get different IDs.

1. **Connect the farm records (grazier).** On "Connect and consent", click **Connect AgriWebb**. A simulated AgriWebb screen asks for read-only access to animals, records and paddocks, with no write access and no financial data. Sharing with anyone else needs a separate consent. Click **Allow read access**.
2. **Link the PIC and opt in to benchmarks.** Click **Link PIC** (the property identification code used by NLIS). The sources now read: AgriWebb 4,051 animals, records and paddocks; NLIS 121 movements; satellite 21 observations. Switch on "Include my farm in the group figures that farms compare with". Each consent is separate, with a plain "sees / never sees" list, and nothing is on until she turns it on.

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
  BUSINESS_REVIEW.md        who might pay, the sums, and when to stop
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

Market and money: linked in the [business review](docs/BUSINESS_REVIEW.md). Emissions rules: listed in the [product brief](docs/PRODUCT_BRIEF.md#sources).

- Commonwealth financed-emissions guidance (3 Nov 2026; RIC and CEFC named): https://www.finance.gov.au/sites/default/files/2026-11/financed-emissions-guidance.pdf
- AIA emissions-calculators (CC BY 4.0, support funded to June 2028): https://github.com/aginnovationaustralia/emissions-calculators
- Australian Farm Data Code (NFF): https://nff.org.au/programs/australian-farm-data-code/
- Data-source access: [AgriWebb docs](https://docs.agriwebb.com) · [AgriWebb Marketplace](https://help.agriwebb.com/en/articles/6976821-agriwebb-marketplace) · [ISC API](https://www.integritysystems.com.au/about/api/) · [ISC Developer Portal](https://developer.integritysystems.com.au/get-started) · [Cibo Labs in AgriWebb](https://help.agriwebb.com/en/articles/3245061-cibolabs-integration) · [Cibo Labs products](https://www.cibolabs.com.au/products) · [DEA Land Cover](https://knowledge.dea.ga.gov.au/data/product/dea-land-cover-landsat/) · [DEA Fractional Cover Percentiles](https://knowledge.dea.ga.gov.au/data/product/dea-fractional-cover-percentiles-landsat/)
