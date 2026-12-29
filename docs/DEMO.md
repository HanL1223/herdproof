# The HerdProof demo, step by step

[Back to the README](../README.md). The herd check is the product we want to sell, so the demo opens on it:

1. It starts from the **real** average beef farm in Queensland: 1,320 cattle, 419 calves, 84 bought and 405 sold ([ABARES](https://www.agriculture.gov.au/abares/data/farm-data-portal), CC BY 4.0). The story is **made up**: the lender was told about 106 more cattle than the records explain, worth A$173,840.
2. Pick **Cattle on other land**. The gap has an innocent reason, and the check asks for proof of where the cattle are.
3. Pick **A sale nobody wrote down**. The lender's number fits the farm's records but not the official report.
4. Change any number, or pick another state.
5. Choose **Print or save report**. This report is what a lender pays for. It has room to write the farmer's answers. Reports from demo farms are marked DEMO.
6. For a real farm, choose **Check my own numbers**. The boxes are cleared, and the report is no longer marked DEMO.

The rest of this page covers the larger emissions demo, which is a later extra. It is under *Later idea* in the menu.

## What the emissions demo does

The demo began as an emissions product. It works, but nobody needs to buy it from us today, so it is kept for reference. Background and sources are in the [product brief](PRODUCT_BRIEF.md).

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

## Walkthrough

`demo/index.html` (synthetic data, FY2025-26, as at 20 Nov 2026). Grazier: Ellie Marsh, Kurrajong Downs (PIC QBRJ1293, Central Highlands, QLD). Lender: Ironbark Rural Bank (facility L1-864713). Every figure below is from the synthetic demo; it shows how the product works, not results from real farms. IDs shown assume the benchmark switch from step 2 is on; with it off, the report and pack leave out the benchmark and get different IDs.

1. **Connect the farm records (grazier).** On "Connect and consent", click **Connect AgriWebb**. A simulated AgriWebb screen asks for read-only access to animals, records and paddocks, with no write access and no financial data. Sharing with anyone else needs a separate consent. Click **Allow read access**.
2. **Link the PIC and opt in to benchmarks.** Click **Link PIC** (the property identification code used by NLIS). The sources now read: AgriWebb 4,051 animals, records and paddocks; NLIS 121 movements; satellite 21 observations. Switch on "Include my farm in the group figures that farms compare with". Each consent is separate, with a plain "sees / never sees" list, and nothing is on until she turns it on.

   ![Connect and consent](images/walkthrough/02-consent.jpg)

3. **Cross-checks and deforestation check.** Click **Next: See my footprint**. Intensity is 14.4 kg CO2e per kg liveweight (+2.0% against the Australia median of 14.1), with gross emissions of 820 t CO2e. All 7 cross-checks pass, so confidence is 100/100: for example, 121 AgriWebb sales match NLIS off-movements, and the closing herd of 510 head equals the 510 implied by recorded events. Woody cover is "Clear: deforestation-free".

   ![Footprint, cross-checked](images/walkthrough/03-cross-checked-footprint.jpg)

4. **Seal and share (grazier).** Go through Levers to "Lender-ready report". Her report is sealed as HP-EA2F-5586-021C. Click **Share with Ironbark Rural Bank**. Ironbark receives its own evidence pack, HP-511B-8FB3-6576, and its PCAF score for this loan moves from 4 to 2.
5. **The bank's portfolio moves (lender).** Click **Next: See the lender's view**. Now 11 of 25 borrowers share evidence. The portfolio PCAF score moves from 4.0 to 3.1 (2.9 once assurance-ready packs are independently assured). Coverage: 5 assurance-ready, 6 farm-reported, 14 proxy. Financed emissions are 5,803 t CO2e, against a proxy-only estimate of 5,730 t. "Reported vs estimated": 44% reported, 56% still estimated, the split the Commonwealth guidance asks for. Before Ellie shared, it stood at 10 of 25, 4.0 to 3.2, 38% reported.

   ![Lender portfolio](images/walkthrough/05-lender-portfolio.jpg)

6. **The pack verifies.** In the borrowers table, click **Kurrajong Downs**, then **Verify**. The browser recomputes the hash and shows "Intact". The pack shows score 4 before (PCAF option 3a) and 2 now (option 1b), attribution factor 0.272 and financed emissions of 223 t CO2e (was 199).

   ![Evidence pack verified](images/walkthrough/06-pack-verified.jpg)

7. **Tampering is caught.** Click **Tamper test**. Gross emissions are edited to 738 t and the result reads "Tampered": the hash no longer matches. Verify keeps failing until you click **Restore original**.
8. **Revoke.** Close the pack, return to "Lender-ready report" and click **Revoke sharing**. The portfolio falls back to 10 of 25, and Kurrajong Downs shows "Revoked: consent withdrawn". Its pack now returns only a "content withheld" stub, but **Verify stored copy** still shows "Hash valid" and "Consent withdrawn" (`{"valid": true, "consent_active": false}`).

The demo's **Processor** view shows a de-identified supplier cohort for two processors. **How it works** and **Why HerdProof** cover the consent rules, the comparison with free calculators and the risks.

The live API (without the demo's simulated share) shows Ironbark at 4.0 to 3.24 (3.06 once assured) with 10 of 25 sharing, and Riverbend Agri Finance at 3.32 to 2.64 (2.05 once assured).

**The web page.** GitHub Pages serves the `gh-pages` branch, which holds only `demo/index.html`. After a change to the demo is merged, publish it with `git subtree push --prefix demo origin gh-pages`. Never publish a demo built with `pull-live`: it can hold real data. The page asks search engines not to list it, and a browser rule stops it from sending anything out.
