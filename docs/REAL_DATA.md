# Real data

The demo runs on synthetic data by default. `herdproof pull-live` swaps one demo farm's source data for real data from an official API, then re-runs dbt, so the footprint, reconciliation, deforestation check and evidence pack are built from it. Every other farm and source stays synthetic.

Source status checked 1 Dec 2026. Access terms, other holders and edge cases were reviewed on 22 Dec 2026 in the [data access review](DATA_ACCESS_REVIEW.md).

| Source | Status | What you need |
|---|---|---|
| Digital Earth Australia (DEA) | **Open, but off until 5 January 2027** | Nothing: open data, no key, free |
| AgriWebb | **Client built, needs credentials from AgriWebb** | An API key or Marketplace partner access |
| ISC NLIS | **Not built: needs an NLIS licence and the API spec** | Developer Portal registration and ISC approval |
| Cibo Labs | **Not built: needs a commercial licence** | A data agreement with Cibo Labs |
| Herd records upload (export, spreadsheet or accountant's figures) | **Not built: planned** | A file from the grazier or their accountant |
| QLD and NSW SLATS, state cadastre | **Not built: planned** | Nothing: open data (confirm the SLATS file licence) |

## Registration and ABN

Checked 22 Dec 2026 from public documents. No application has been submitted, so a form may ask for more than is listed here.

| Source | Who approves | Business details asked for |
|---|---|---|
| DEA | Nobody | None |
| AgriWebb | AgriWebb staff; for an API key, also an administrator of the farm's account ([guide](https://help.agriwebb.com/en/articles/4251206-agriwebb-graphql-api-guide)) | Partner registration lists client name, description, homepage, logo and URLs; no ABN ([docs](https://docs.agriwebb.com/partner-registration)) |
| ISC NLIS | ISC, at sign-up and again after a security review and live demonstration ([ISC](https://www.integritysystems.com.au/about/api/)) | Company details at sign-up. The [access agreement](https://integritysystems.com.au/globalassets/isc/pdf-listing-block/nlis-api-system-access-agreement-11.02.2025.pdf) asks for company name and ABN, and clause 11.1 requires public and product liability insurance of at least A$5 million per occurrence |
| Cibo Labs | Cibo Labs, by commercial agreement | Not published |

An ABN is free ([business.gov.au](https://business.gov.au/registrations/register-for-taxes/tax-registration-for-your-business)). GST registration is compulsory only from A$75,000 turnover a year.

## How it works

Each source has an adapter that turns API responses into the raw tables dbt reads. In the normal demo the adapters read recorded fixture files. `pull-live` gives one farm's adapter a live HTTP client instead (`src/herdproof/adapters/dea.py`, `agriwebb.py`), so nothing downstream changes. Consent still applies: a farm is only pulled for a source it has connected.

Real data is attached to an existing demo farm id (for example `F001`, the hero farm). Its other sources stay synthetic, so cross-checks that compare a real source with a synthetic one (for example paddock area against the real boundary) will usually fail. That is expected. Pull DEA and AgriWebb together for the same farm to see a real-on-real land-area check.

To go back to the all-synthetic demo, run `uv run herdproof build`. `data/` is git-ignored, but `demo/index.html` is committed: after an `export-demo` with real data, do not commit it unless the grazier has agreed (run `build` and `export-demo` again, or `git checkout demo/index.html`).

## 1. Digital Earth Australia: no key needed

**What it gives you, per calendar year, inside the property boundary:**

- Woody cover (area and %), 2018 to the latest published year, from [DEA Land Cover (Landsat) v2.0.0](https://knowledge.dea.ga.gov.au/data/product/dea-land-cover-landsat/). This feeds the 31 Dec 2020 deforestation check.
- Ground cover % (100 minus median bare soil) for the reporting period's years, from [DEA Fractional Cover Percentiles (Landsat) v4.0.0](https://knowledge.dea.ga.gov.au/data/product/dea-fractional-cover-percentiles-landsat/).
- Boundary area in hectares, measured in the equal-area Australian Albers projection.

**Steps (Windows PowerShell):**

1. Make a boundary file. Draw the paddock or property at [geojson.io](https://geojson.io) and save it as GeoJSON. Coordinates are longitude, latitude (WGS84). A Polygon, MultiPolygon, Feature or FeatureCollection all work.
2. Install the optional reader once: `uv sync --extra dea`. This adds `rasterio`, which reads only the pixels inside your boundary from DEA's Cloud-Optimised GeoTIFFs. It ships Windows wheels with GDAL included.
3. Pull, rebuild and view:

```powershell
uv sync --extra dea
uv run herdproof pull-live --source dea --farm F001 --boundary C:\farms\my-farm.geojson
uv run herdproof export-demo
start demo\index.html
uv run herdproof pack --farm F001 --out report.json   # sealed report built from the real satellite data
```

No boundary file yet? Use a box instead: `--bbox 148.10,-23.55,148.14,-23.51` (min lon, min lat, max lon, max lat).

**Cost and limits.** Free, no key. Data is found through the [DEA STAC API](https://knowledge.dea.ga.gov.au/guides/setup/gis/stac/) (`https://explorer.dea.ga.gov.au/stac/search`) and read from DEA's public S3 bucket. DEA does not publish rate limits; the client paces requests and retries with backoff. One pull makes two STAC searches and reads small windows from about 10 to 20 image files.

**Data terms.** [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/): commercial use is allowed if Geoscience Australia is credited (see `NOTICE`). The woody and ground-cover numbers are HerdProof's own calculations from DEA products, not GA products.

**What to know before showing a lender:**

- **No biomass.** DEA has no pasture biomass (TSDM) product, so the stocking-rate check shows "not assessed". Cibo Labs would fill this gap.
- **Annual and 30 m.** These are Landsat annual products, not 10 m Sentinel-2. They were chosen because they are pre-computed and reach back before the 2020 cut-off. One pixel is 0.09 ha, so use boundaries of at least about 10 ha. Sentinel-2 indices are a later upgrade and need heavier processing.
- **Woody means DEA's woody lifeform** (at least 20% canopy cover). Thinning of sparse woodland may not show. Year-to-year classification noise can trigger "review", which means "look at this", not "cleared".
- **Release timing.** 2025 data was published on 30 Apr 2026. The 2026 year is expected around April 2027.

**If it fails.** "No Land Cover or Fractional Cover pixels" means the boundary is outside DEA coverage or very small. "has no 'level4' asset" means DEA renamed a band; the message lists the new names. Behind a TLS-inspecting company proxy, set `GDAL_CURL_CA_BUNDLE` to your company CA file.

## 2. AgriWebb: needs credentials from AgriWebb

**Status.** The live GraphQL client is built against AgriWebb's published docs: endpoint `POST https://api.agriwebb.com/v2` ([environments](https://docs.agriwebb.com/environments)), auth by `x-api-key` or `Authorization: Bearer` ([authentication](https://docs.agriwebb.com/authentication)), queries [`fields`](https://docs.agriwebb.com/graphql/queries/fields) and [`animalsWithCount`](https://docs.agriwebb.com/graphql/queries/animals-with-count) with `limit`/`skip` paging. It has been tested only against a local mock, because no credentials exist yet.

**Steps to get access:**

1. Ask AgriWebb for staging credentials first. Every credential is issued by AgriWebb staff, and credentials are separate per environment.
   - **API key** (bespoke integration): issued by AgriWebb on request. Simplest for a pilot.
   - **Marketplace partner** ([partner registration](https://docs.agriwebb.com/partner-registration)): you get a Client ID and Secret. The farmer clicks "Allow access", and you exchange the code at `https://auth.agriwebb.com/oauth2/token` ([token exchange](https://docs.agriwebb.com/api/oauth2-token-exchange)) for an access token that lasts 12 hours.
2. Request read scopes only: `read:farms read:fields read:animals read:records`.
3. Copy `.env.example` to `.env` (`Copy-Item .env.example .env`; `.env` is git-ignored) and fill in `AGRIWEBB_API_KEY` or `AGRIWEBB_ACCESS_TOKEN`. For staging, set `AGRIWEBB_API_URL=https://api.staging.agriwebb.com/v2`.
4. Find the farm id:

```powershell
$h = @{ "x-api-key" = "<your key>"; "Content-Type" = "application/json" }
Invoke-RestMethod https://api.agriwebb.com/v2 -Method Post -Headers $h -Body '{"query":"{ farms { id name } }"}'
```

5. Pull (add `dea` with a boundary to get both real sources for the same farm):

```powershell
uv run --env-file .env herdproof pull-live --source agriwebb --farm F001 --agriwebb-farm-id <farm id>
uv run --env-file .env herdproof pull-live --source agriwebb dea --farm F001 --agriwebb-farm-id <farm id> --boundary C:\farms\my-farm.geojson
```

**Cost.** Not published; ask AgriWebb.

**Limits.** Rate limits are not published, but the token endpoint documents HTTP 429. The client sends at most 5 requests a second, retries 429 and 5xx with backoff, and honours `Retry-After`. Refresh tokens are single use: reusing one revokes every token for the integration. The client therefore takes an access token and does not refresh it itself. Production should rotate refresh tokens in a secrets store.

**Data terms that matter.** The farmer's "Allow access" lets HerdProof compute that farmer's own results. It is **not** a right to resell, pool or benchmark the data. AgriWebb's partner terms on reuse and aggregation are not public. Before using AgriWebb data in regional benchmarks, processor cohorts, model training or anything shown to a third party, get AgriWebb's written agreement as well as the grazier's separate HerdProof consent. AgriWebb updated its customer agreement on 25 Feb 2026 and is not on the Australian Farm Data Code register of certified providers (Dec 2026).

**Known gap.** The NLIS ID is taken from the animal's active tag of type `nlis` (`tags { type vid state }`). Check this against a real herd in staging, because tag practice varies between farms.

## 3. ISC NLIS: needs an NLIS licence and the API spec

**Status: not built.** ISC does not publish the NLIS API endpoints or the movement payload. They sit behind the Developer Portal login, so a client written now would be a guess. The demo's movement fields stay modelled. When the spec arrives, the change is one transport plus the field mapping in `src/herdproof/adapters/nlis.py`. `herdproof.adapters.http.HttpClient` already handles retry and pacing.

**Steps to get access** (ISC's own process, [ISC API page](https://www.integritysystems.com.au/about/api/)):

1. Register on the [ISC Developer Portal](https://developer.integritysystems.com.au/get-started), choose access roles and accept the portal terms. ISC approves the registration.
2. Build and test against the ISC sandbox with test credentials.
3. Submit the API System Access Application (security design, test results, support plan).
4. ISC assesses it, including a live demonstration.
5. Sign the API System Access / Licence Agreement.
6. Receive production credentials.

Read the [NLIS API Standard](https://www.integritysystems.com.au/globalassets/isc/pdf-listing-block/nlis-api-standard.pdf) before applying. ISC is moving to a new NLIS database ("NLIS 2.0"); its go-live moved to late 2027 ([Beef Central, 29 Oct 2026](https://www.beefcentral.com/?p=251499)), and ISC says there is no sunset date yet for the current APIs. Build the client against the new API once it is stable.

**Until then.** The grazier can run their own NLIS report of cattle moved onto and off their PIC and upload it, or authorise a registered third party on ISC's [NLIS third-party authorisation form](https://integritysystems.com.au/about/news--events/news/2023/enabling-third-party-access-to-your-integrity-systems). The movement report exports to Excel ([ISC how-to](https://integritysystems.com.au/globalassets/isc/pdf-files/nlis-documents/how-tos-pdfs/view-livestock-transferred-onto-or-off-your-pic---device-report)). Whether HerdProof qualifies as a third party is still to confirm with ISC. Developer support: developersupport@integritysystems.com.au.

**Cost.** The [NLIS System Access Agreement](https://integritysystems.com.au/globalassets/isc/pdf-listing-block/nlis-api-system-access-agreement-11.02.2025.pdf) (v1.0, Jan 2025) charges no fees for the 12-month term and sets none for renewals. It renews each year unless ISC gives notice.

**Data terms that matter.** Access is under ISC's licence agreement and scoped to PICs the grazier authorises. The agreement bars letting third parties use or access NLIS (cl. 7.2(f)) and disclosing personal information received from ISC to other entities (cl. 9.1(c)(iii)) without ISC's prior written consent. Clause 10.1(b) also limits use of ISC data (Protected Data) to performing the agreement. It says nothing about derived results. So NLIS data stays inside the grazier's own results until ISC agrees in writing, as well as the grazier, that derived results (counts and match rates, never tag-level records) may go to a lender.

## 4. Cibo Labs: needs a commercial licence

**Status: not built.** No public API documentation was found (a third-party directory lists a Cibo Labs API, with no specification). Cibo Labs PastureKey data reaches third parties by being pushed into AgriWebb and PairTree, or as CSV/XLS downloads ([PastureKey](https://www.cibolabs.com.au/pasturekey)). PastureKey is an annual subscription priced by property size and count. Farm Reports were listed at $165 each in Nov 2026 ([products](https://www.cibolabs.com.au/products)).

**Why it matters.** Cibo Labs gives 5-day pasture biomass (TSDM), which DEA does not. With it, the stocking-rate check becomes assessable again. It would plug in as another satellite transport returning the same payload as `dea.py`.

**Steps.** Contact Cibo Labs ([contact](https://www.cibolabs.com.au/contact)) and ask for an API or bulk feed licence that allows per-property derived figures in evidence packs shared with lenders.

## Methodology credit

The footprint equations come from AIA's emissions-calculators (CC BY 4.0, see `NOTICE`). That is code, not a data feed, so there is nothing to pull.
