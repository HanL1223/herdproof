# HerdProof engineering guide

[Back to the README](../README.md). For an engineer who wants to check the work. Updated 25 December 2026.

## The part that matters: the herd check

`src/herdproof/herd_check.py` is about 60 lines of standard-library Python. The demo page runs the same sums in the browser, so nothing typed there is uploaded.

1. **What the records explain** = starting herd + calves + bought - died - sold.
2. **What official movements explain** = starting herd + calves - died + came on - left + away on other land.
3. **Four comparisons:** the lender's number against each answer, bought against came on, and sold plus away against left.
4. **A gap** is a difference above 2%, or 2 cattle, whichever is larger. This limit is a guess. Smaller differences are still shown.
5. **Impossible numbers are refused,** such as more cattle sold than ever existed.

The starting herd, calves, deaths and cattle away are the farmer's own figures. The check cannot prove them, and says so with every result.

## What has been checked

| Check | Result | What it does not prove |
|---|---|---|
| Python against the demo page | Same answer on all 20,000 random herds | Both could share a design mistake |
| Hard cases: whole herd sold, cattle away, zero and negative numbers, cancelling errors | Behave as intended, kept in `tests/` | That real farms look like this |
| Real average farms | ABARES averages for seven states and territories (2024–25), each with four made-up stories: all 28 give the expected answer in the demo page | Averages are not single farms, and the stories are ours |
| Digital Earth Australia (satellite) | Called on 25 Dec 2026. **The service is [switched off until 5 January 2027](https://knowledge.dea.ga.gov.au/tech-alerts/)** for the holidays, so nothing was pulled | Try again after that date |
| AgriWebb | Client written from its public documents. **Needs a key that AgriWebb staff issue** | Not run against the real service |
| NLIS | **Not built.** Its API details are only given to approved companies | The demo's field names are our guess |

The random comparison was a one-off run. The repo keeps a small test set in `tests/`. Run it with `uv run pytest`. It repeats 2,000 random herds each time, and fails if the page and Python disagree or if `demo/index.html` was not rebuilt after a page change.

## How consented data is stored

`src/herdproof/register.py` holds the herd register in one SQLite file.

- **Nothing goes in without a yes on Form 2.** Learning and group results are two separate choices. The wording version is stored with each record.
- **No name, PIC, tag number, exact place or lender.** The farm becomes a code made with HMAC-SHA256.
- **No figure from the NLIS report is kept,** because ISC has not agreed to that use.
- **The key is a separate file,** readable by one user. Today it must sit beside the register, so protect the whole folder. Someone holding both could test guesses at a farm.
- **Always use the farm's PIC** in the `farm` column. Only its code is stored. Spacing and capitals do not matter, but two different spellings count as two farms.
- **Follow-up contacts are a separate list,** kept by hand outside the register. The receipt number links a farmer to their record, so store the list apart. Delete the entry once the gap is settled or the farmer asks.
- **Region is a state or territory,** checked against a fixed list.
- **Withdrawing** deletes every check of that farm and wipes it from the file.
- **Group results** need 5 different farms in a state and count each farm once, by the check added last.
- **Training rows** hold shares and size bands, not herd counts or codes, and leave out states with fewer than 5 farms. No method is perfect: a very unusual farm could still be guessed.

The wider demo keeps its own consent log (`consent.py`): every yes and no is added, never changed.

Before real farms: encrypt the disk, back up the key apart from the data, log every read, and move both to a managed database and secret store.

## Architecture of the full demo

The herd check and register do not use any of this. It supports the emissions demo.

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

## Known gaps

| Gap | Why it is open | When to close it |
|---|---|---|
| Sign-in is a stub: the API trusts a header | Demo only. It listens on this computer by default | Before any shared server |
| The NLIS report is typed in by hand | We have not seen a real one | First paid check: read the file directly |
| No protection against an edited report | A farmer could change the download | Today the lender watches the download. Later, licensed NLIS access |
| Register is a local file | One person can run 20 checks with it | Before a second person needs access |
| The 90-day deletion is a manual step | Few checks, so a calendar reminder is enough | Before the second lender |
| No model is trained | There is no real data | After enough farms agree |
| Checks are run by hand | Automatic checks on GitHub need the founder's yes | Before a second engineer joins |
| Packs are hashed, not signed | The emissions product is not being sold | Before anyone relies on one |

## Methodology and limits of the emissions demo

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
| Starting numbers in the herd check | **Real** state averages from [ABARES](https://www.agriculture.gov.au/abares/data/farm-data-portal) farm surveys, CC BY 4.0. Calves are worked out as cows x marking rate; price as sale income / cattle sold. Deaths (2%), the official report and the declared count are made up |
| Farm, lender and processor data | **Synthetic**: seeded generator, 56 farms in QLD, NSW, VIC and NT, 41 connected, about 22k animals and 113k records, with deliberate NLIS mismatches, phantom animals, unrecorded sales, under-mapped paddocks, post-2020 clearing and cloud gaps |
| AgriWebb | **Mocked fixtures** shaped from AgriWebb's public GraphQL docs; a live client is built and needs AgriWebb credentials |
| NLIS movements | **Mocked**; field names are modelled because the payload is not published |
| Satellite | **Mocked**, provider-agnostic; **real** DEA Landsat data for one farm with `pull-live --source dea` |
| AgriWebb authorisation screen | **Simulated** dialog and callback endpoint |

The consent model, personas and full research notes are in [`docs/PRODUCT_BRIEF.md`](PRODUCT_BRIEF.md).

## Commands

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

**Herd check commands**

```bash
uv run herdproof herd check examples/herd-sample.csv        # compare the numbers; nothing is stored
uv run herdproof herd add examples/herd-sample.csv          # keep the checks whose farmer agreed
uv run herdproof herd outcome HPR-... recounted             # record how a gap was settled
uv run herdproof herd withdraw HPR-...                      # delete every check of that farm
uv run herdproof herd dataset                               # group results and training rows
```

**Other commands**

```powershell
uv run herdproof pack --farm F002 --lender L1 --out pack.json   # lender evidence pack (needs lender_share consent)
uv run herdproof pack --farm F001 --out report.json             # grazier report
uv run herdproof verify pack.json                               # exit code 1 if tampered
uv run herdproof build --skip-generate                          # re-ingest and re-model only
```

`build` writes synthetic fixtures, landing files and the DuckDB warehouse to `data/` (not committed; reproducible from `HERDPROOF_SEED`). Stop `serve` before `build`, which recreates the DuckDB file. `demo/index.html` is byte-identical across rebuilds.

**Real data.** `pull-live` swaps one demo farm's data for real API data and rebuilds. DEA satellite data needs no key, but the service is off until 5 January 2027: `uv sync --extra dea`, then `uv run herdproof pull-live --source dea --farm F001 --boundary farm.geojson`. AgriWebb needs credentials from AgriWebb; NLIS and Cibo Labs need licences. See [`REAL_DATA.md`](REAL_DATA.md).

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

## Project layout

```
docs/
  BUSINESS_REVIEW.md        who might pay, the sums, and when to stop
  DATA_PLAN.md              data to start with, what only we would hold, and consent
  FIELD_TEST.md             messages, questions and consent wording for the first five lenders
  PRODUCT_BRIEF.md          problem, personas, consent model, journeys, risks, data sources
  REAL_DATA.md              pulling real data: status, access steps and terms per source
  DATA_ACCESS_REVIEW.md     who holds the data and how to reach it
  ENGINEERING.md            this guide
  DEMO.md                   the emissions demo, step by step
  images/walkthrough/       demo screenshots
examples/                   a sample list of herd checks (made up)
tests/                      tests for the herd check and the register
src/herdproof/
  cli.py                    `herdproof` entry point: herd, build, pull-live, export-demo, serve, pack, verify
  herd_check.py             the herd check (the demo page runs the same sums)
  register.py               the herd register: consent, receipts, withdrawal, safe group results and training rows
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
