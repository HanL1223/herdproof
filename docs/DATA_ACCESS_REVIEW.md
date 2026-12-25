# HerdProof data access review

**22 December 2026.** An industry review of who holds the data HerdProof needs, how it can be reached, and what that means for the plan. Sources were checked between 13 and 22 December 2026 unless a date says otherwise. Anything not confirmed from a primary source is marked **(unverified)**.

> **Update, 25 Dec 2026.** Active. The job now is five 15-minute calls to small livestock lenders. We go on if one pays for 20 checks, and then orders again. If none has paid by 31 March 2027 (proposed), we decide whether to carry on. The farmer's own numbers and their own NLIS report are now the main source, so no API is needed. ISC must still confirm in writing that totals from that report may go to a lender. Where this review differs, the [business review](BUSINESS_REVIEW.md) is current.

## Contents

- [1. Executive summary](#1-executive-summary)
- [2. Who holds the data](#2-who-holds-the-data)
- [3. Source coverage](#3-source-coverage)
- [4. What lenders actually need](#4-what-lenders-actually-need)
- [5. Who already holds the relationships](#5-who-already-holds-the-relationships)
- [6. Access strategy, ranked](#6-access-strategy-ranked)
- [7. Edge cases](#7-edge-cases)
- [8. Open questions for calls](#8-open-questions-for-calls)
- [9. Sources](#9-sources)

## 1. Executive summary

**The question.** How can HerdProof capture the data? Is it locked up by a few holders with no open API? Does the current API list support the project? Is it feasible, and have the access issues and edge cases been covered?

**The short answer.**

- **Yes, the data that matters most is held by a few parties, and none of them offers an open API for this use.** The farm's herd book sits in many places: AgriWebb (more than 15% of the national herd in 2022, the latest public figure), a handful of smaller apps, spreadsheets and paper. Cattle movements sit with one body, Integrity Systems Company (ISC), under a licence that limits use of its data to the agreement and does not let a provider pass data on to others without ISC's consent. Carcase feedback sits in MLA's myFeedback (which replaced Livestock Data Link), reached through the producer's own login or users the producer invites; no API was found.
- **The open data is real and covers every farm.** Satellite land cover (Digital Earth Australia), state clearing maps (Queensland and NSW SLATS) and Queensland property boundaries are free to download. DEA and the Queensland boundaries are licensed for commercial use with credit (CC BY 4.0); the clearing maps' file licence still needs confirming. Together they are enough for the land and deforestation checks.
- **The current API list supports the demo, not a product.** Of the four sources on the list (AgriWebb, NLIS, DEA, Cibo Labs), only Digital Earth Australia is open to us, and it is off until 5 January 2027. AgriWebb and NLIS both need agreements whose terms we have not seen, and the exact right we need (sending checked, derived results to a lender) is not covered by any public document. Cibo Labs needs a commercial licence.
- **The plan as drawn reaches too few farms.** "Connect AgriWebb, link NLIS" fits at most the AgriWebb share of the herd, and only once two agreements are signed. The Regional Investment Corporation's customers are 99% small-to-medium family farms and regional businesses, which are likely to be less often on farm software **(unverified)**.

**What share can be reached, and how.**

| Evidence | Reachable share | How |
|---|---|---|
| Land: tree cover, clearing, boundaries | Every farm | Open data, no permission needed |
| Herd records through an API | At most the AgriWebb share (more than 15% of the herd in 2022), and only after a partner deal and the farmer's consent | AgriWebb API |
| Herd records through upload | In principle every farm, since every farm business with livestock has to account for year-end livestock values for tax; quality and effort vary | Export, spreadsheet or the accountant's figures |
| Cattle movements | Every farm (recording is mandatory) | The grazier's own NLIS report now; an ISC licence later, if ISC agrees to sharing derived results |
| Carcase feedback | Only cattle sold to participating processors | The grazier downloads and uploads |

**Verdict: feasible only with a changed plan.** The current plan, built on two gated APIs with unknown terms and timing, is not a sound basis for a 2027 pilot. A narrower version is: start from the lender's borrower list, take herd numbers from any source (software export, spreadsheet or the farm accountant's year-end figures), use the grazier's own NLIS movement report until an ISC agreement allows more, and run the land checks on open data. It is slower to onboard and less automated, but it works for every borrower and does not depend on any one company saying yes.

**Decisions this implies:**

1. **Make "bring your own herd book" the default path.** An upload template and accountant route sit alongside the AgriWebb connector, not behind it. AgriWebb becomes an accelerator, not the foundation.
2. **Onboard through the lender.** The lender supplies the borrower list and invites borrowers at annual review. This settles who the customer is and who must consent (the borrowing entity), and removes the need to market to graziers one by one.
3. **Treat NLIS as a negotiation, not an integration.** Ask ISC in writing whether derived results (counts and match rates, never tag-level records) may go to a lender with the producer's consent. Use the grazier's own NLIS report meanwhile. Build the API client against the new NLIS, now due late 2027, not the current one.
4. **Lead with what is open.** The deforestation and land check, built on DEA, SLATS and the cadastre, is the one deliverable that works for every borrower today. Pasture biomass (Cibo Labs) becomes optional.
5. **Change the stop rule (done).** The current rule is at the top of this page.

**Where the plan is weakest.** Three things are not fixed by the changes above. First, the Regional Investment Corporation can meet its rules with estimates, so HerdProof sells better coverage, not compliance. Second, its loan book is small, so it is a reference customer, not a revenue base. Third, Ruminati, which is certified under the Australian Farm Data Code, already holds the bank, AgriWebb and accountant relationships HerdProof would need. Partnering may beat competing.

## 2. Who holds the data

Green arrows are open today. Amber arrows need an agreement or licence. Red dashed arrows have no route for a third party; the grazier has to pass the data on. The grey dotted arrow is a flow inside the farm.

```mermaid
flowchart LR
    subgraph FARM["Farm business"]
        HB["Herd book<br/>AgriWebb, other apps,<br/>spreadsheets, paper"]
        ACC["Farm accountant<br/>year-end livestock figures"]
        SC["Scales and EID readers<br/>Gallagher, Tru-Test"]
    end
    subgraph IND["Industry bodies"]
        NLIS["ISC: NLIS movements,<br/>LPA, eNVD"]
        LDL["MLA myFeedback<br/>carcase feedback"]
    end
    subgraph OPEN["Open public data"]
        DEA["DEA satellite<br/>land and ground cover"]
        SLATS["QLD and NSW SLATS<br/>mapped clearing"]
        CAD["State cadastre<br/>property boundaries"]
    end
    CIBO["Cibo Labs<br/>pasture biomass"]
    LEN["Lender<br/>borrowers, loan amounts"]
    HP(["HerdProof"])
    SC -. "syncs into" .-> HB
    HB -- "AgriWebb API: partner deal<br/>others: export or upload" --> HP
    ACC -- "upload, grazier consents" --> HP
    NLIS -- "licence; sharing on<br/>needs ISC consent" --> HP
    LDL -. "producer login or invited user" .-> HP
    DEA -- "open, CC BY 4.0" --> HP
    SLATS -- "open data" --> HP
    CAD -- "open (QLD: CC BY 4.0)" --> HP
    CIBO -- "commercial licence" --> HP
    LEN -- "borrower list, by contract" --> HP
    linkStyle 4 stroke:#c0392b,stroke-width:2px
    linkStyle 5,6,7 stroke:#2e7d32,stroke-width:2px
    linkStyle 1,2,3,8,9 stroke:#d68910,stroke-width:2px
```

| Holder | What it holds | What it can see | What it cannot see |
|---|---|---|---|
| The farm (software, spreadsheet or paper) | Head counts by class, births, deaths, weights, sales, purchases, paddocks | Everything the farm records | Whether the records are complete or true |
| Farm accountant | Year-end livestock values, sales and purchase income, inputs bought | The money side, every year, for every farm business with livestock | Animal-level detail; head counts only if the accountant keeps a schedule **(unverified)** |
| ISC (NLIS, LPA, eNVD) | Every tagged animal's movements between properties (PICs), tag status, consignment declarations | Cattle leaving or arriving at a property | Births, deaths and anything that stays on the property |
| MLA myFeedback (replaced Livestock Data Link) | Carcase weights, grading and defects by PIC of origin | Cattle sent to participating processors | Cattle never processed at a participating processor. Breeders could see carcase data for animals they bred but did not consign under LDL (not confirmed for myFeedback). |
| Processors and saleyards | Kill sheets, sale weights and prices | Their own transactions | The rest of the herd |
| DEA, SLATS, cadastre | Tree and ground cover, mapped clearing, parcel boundaries | Every property's land, every year | Cattle, and who operates the land |
| Cibo Labs | Pasture biomass at 1 ha | Feed on offer | Cattle numbers |
| Lender | Borrowing entity, loan amount, security, financial statements | Its own borrowers | Farm activity data, unless it asks |

## 3. Source coverage

| Source | Share covered | Access route | Cost and terms | What it proves | Status for HerdProof |
|---|---|---|---|---|---|
| **AgriWebb** | More than 15% of the national herd (Oct 2022). No newer public figure found. | GraphQL API. An API key or Marketplace partner credentials, issued by AgriWebb staff; the farmer clicks "Allow access" per farm. | Not published. Partner terms not public. Customer agreement updated 25 Feb 2026 (not read). The 2019 agreement let AgriWebb disclose data to API partners and make de-identified derivative data. Not on the Farm Data Code register. | What the farmer recorded | **Gated by one company.** Client built; no credentials. Ask now, do not depend on it. |
| **Other herd apps** (Mobble, MaiaGrazing, Black Box Co, HerdFlow and others) | Small and fragmented. Bush Agribusiness benchmarking clients, some of whom use HerdFlow, manage about 1.43M head, about 6% of the herd (MLA, Jan 2026). | No public third-party APIs found **(unverified per vendor)** | Unknown | What the farmer recorded | Use their exports through the upload path |
| **Figured** (farm financial software) | More than 35,000 farms (not Australia only) | Used by accountants, farm consultants and agri-banks; reconciles livestock by class; pulls from Xero, QuickBooks or MYOB and takes AgriWebb movements. No public API terms checked **(unverified)**. | Unknown | Livestock reconciliation by class alongside the accounts | **Likely accountant-route source, or a competitor.** Ask accountants and Figured. |
| **Spreadsheets and paper** | Unknown, likely large among small family farms. A 2018 report of ABARES data (2016–17) found livestock farms had the lowest ICT share of plant and equipment capital of the four farm types compared (1.9%). | Upload template | None | What the farmer recorded | **Needs a manual path.** No API will ever reach these farms. |
| **Farm accountant** | Primary producers with livestock must account for opening and closing values (ATO). | The grazier forwards the year-end livestock schedule, or the accountant uploads it | If pulling ledgers from Xero: tiered API pricing since 2 Mar 2026 (A$0 to A$1,445 a month) | Sales, purchases and closing values; head counts by class if kept **(unverified)** | **Best universal fallback.** Test with 10 accountants. |
| **ISC NLIS** | All cattle movements between properties (tagging and recording are mandatory) | (a) API licence for a "Systems Provider" after a multi-step application and assessment; (b) the PIC owner's third-party authorisation form; (c) the grazier's own NLIS report of cattle moved on and off the PIC, which exports to Excel | No fees in the first term; none set for renewals. The licence bars letting third parties access NLIS (cl. 7.2(f)) and disclosing personal information received from ISC to other entities (cl. 9.1(c)(iii)) without ISC's consent; cl. 10.1(b) also limits use of ISC data (Protected Data) to performing the agreement. Derived data is not addressed. | Cattle moved on and off: an independent check on sales and purchases | **Reachable, but sending results to a lender needs ISC's written consent.** The NLIS database is being rebuilt; go-live moved to late 2027. |
| **ISC eNVD and LPA** | Consignments with declarations | Separate eNVD API licence | Not published | Who sent what, when, with what declarations | Not needed for the first pilot |
| **MLA myFeedback** (replaced Livestock Data Link) | Cattle consigned to participating processors | Producer myMLA login; producers can add advisors and agents as associate users. No API found. Whether HerdProof could be an associate user is to confirm. | Free to producers | Carcase weights: a check on liveweight sold | Grazier downloads and uploads, or invites HerdProof if allowed **(export format unverified)** |
| **Processors, saleyards, online markets** (AuctionsPlus, Stocklive) | Their own transactions | No public API found **(unverified)** | Unknown | Sale weights and prices | Use the grazier's sale records |
| **Scale and EID clouds** (Gallagher, Tru-Test) | Farms that weigh electronically | Sync into AgriWebb through its Marketplace | Part of the farm's subscription | Weights | Reach through farm software, not directly |
| **Digital Earth Australia** | All of Australia | Open STAC search and public files, no key | Free, CC BY 4.0 | Tree cover (2018 onward), ground cover, area. No biomass. | **Open, but off until 5 January 2027** (`pull-live --source dea`) |
| **SLATS (QLD, NSW)** | Queensland and NSW | Open data on data.gov.au and the NSW data portal | Free. The licence of the spatial files is not stated on data.gov.au; the QLD report pages are CC BY 4.0 **(confirm before commercial use)**. | Official mapped clearing. QLD 2024–25: 226,843 ha of woody vegetation cleared, about 85% replaced by pasture (published 17 Dec 2026). | **Add.** A government map is a stronger second source for the deforestation check. |
| **State cadastre** | QLD: all parcels, open. Other states not checked. | Download or web map service | QLD: free, CC BY 4.0 | Parcel boundaries and area | **Add** for boundaries. Linking parcels to a PIC still needs the grazier. |
| **Cibo Labs** | PastureKey covers more than 60M ha a week (May 2023). Australian Feedbase Monitor is free to MLA members. | No public API spec; a directory lists one with no documentation | PastureKey from A$500 a year (under 500 ha); reports A$165 | Pasture biomass. Typical error 235 kg/ha below 2 t/ha (MAPE 25.7%), larger at higher biomass. | Optional. The stocking-rate check is supporting evidence, not a gate. |
| **The lender** | Its own book | Contract with the lender | Part of the service | Borrower entities and loan amounts (for attribution) | Needed for lender-led onboarding |
| **AIA calculator engine** | Method, not data | Open source and the free Emissions Accounting Platform | Free and open source (CC BY 4.0); support funded to June 2028; Farm Data Code certified (Mar 2026) | The official GAF calculation | Use in production |

## 4. What lenders actually need

- **Estimates are allowed.** The Commonwealth financed-emissions guidance (3 Nov 2026) names the Regional Investment Corporation as a required reporter, but it accepts reasonable estimates where reported data is missing, as long as the lender shows which figures are reported, which are estimated and how much of the book is covered. It does not prescribe PCAF. ASIC's guidance for companies also stresses proportionality over precision for Scope 3.
- **The timing is 2027, not now.** The Regional Investment Corporation is a Tranche 1 entity and first reported in 2024–25. Financed emissions are a Year 3 requirement, so they first apply in its 2026–27 report, and reporting with a one-year lag is common.
- **The pool is small.** The Regional Investment Corporation has settled 3,397 loans worth A$3.62 billion since 2018, and 221 new loans in 2024–25. 99% are small-to-medium family farms and regional businesses. It does not publish how many are beef businesses. The Government has committed a further A$1 billion in RIC loan funding, so the pool will grow.
- **PCAF score 2 is not certain.** PCAF gives score 2 to emissions reported by the borrower itself (option 1b) and score 3 to emissions calculated from production data with emission factors (option 2b). A HerdProof pack is a calculation from herd data. A lender may treat it as the borrower's own reported figure because the grazier adopts and shares it, but an assurer could score it 3. The demo shows 2; this must be tested with an assurer.
- **Deforestation evidence has substance in Queensland.** SLATS mapped 192,119 ha of woody clearing converted to pasture in Queensland in 2024–25. For a lender this is reputational and nature risk. For EU exports the case is weaker: the EU Deforestation Regulation applies from 30 Dec 2026 for medium and large operators and 30 Jun 2027 for micro and small ones, Australia is rated low risk, and ISC already gives processors and feedlots a geolocation API and report for it.

## 5. Who already holds the relationships

| Player | What it already has | What it means for HerdProof |
|---|---|---|
| **AgriWebb** | The largest herd-book share; markets its records as proof for "the bank, the processor, the buyer"; buyer-subsidised subscriptions in US programs; its own GAF report and a Ruminati integration | Can build a lender feature itself. Its partner terms decide whether HerdProof can use its data at all. |
| **Ruminati** | Farm Data Code certified (Nov 2024); integrated with AgriWebb; CommBank announced it would offer it from July 2024 after a 50-customer trial; since June 2025 advisors (accountants, consultants) can work on client farms with producer-controlled permissions and export reports for loan applications | Already holds the bank, software and accountant channel. A possible partner (HerdProof as the cross-check and seal layer) as much as a competitor. |
| **AIA Emissions Accounting Platform** | The official free, open-source calculator engine, with support funded to June 2028; Farm Data Code certified | Use it. It is the method, not a rival. |
| **HerdFlow** (MLA project, Bush Agribusiness) | Herd reconciliation plus emissions, launched 2026; Bush Agribusiness benchmarking clients, some of whom use HerdFlow, manage about 6% of the herd | Proves herd reconciliation is a real pain. A possible data partner through consultants. |
| **Figured** | Farm financial software used by accountants, consultants and agri-banks, with livestock reconciliation by class and AgriWebb, Xero and MYOB links; more than 35,000 farms (not Australia only) | Already sits between farm, accountant and bank. A likely source for the accountant route, or a competitor if it adds emissions evidence. |
| **Pairtree** | Farm Data Code certified; an MLA-backed prototype already pulled NLIS, NVD, MaiaGrazing and Cibo Labs data for compliance pre-fill (2022) | Suggests multi-source farm aggregation, including NLIS, can be agreed with ISC. Ask how they got access. |
| **Banks' own programs** | CommBank (Ruminati), NAB (CEFC-backed discount; soil-carbon pilot with Downforce), Rabobank (emissions education) | Big banks have tools already. The opening is regional and mid-tier lenders and the Regional Investment Corporation. |

## 6. Access strategy, ranked

| Rank | Route | Why this order | Fallback |
|---|---|---|---|
| 1 | **Open land data:** DEA, SLATS and cadastre | No farm's or company's permission needed; covers every borrower; strongest independent evidence | None needed |
| 2 | **Lender-led onboarding:** the lender shares its borrower list and invites borrowers at annual review | Gives reach, a clear payer and the right legal entity to consent | Accountant channel (rank 3) |
| 3 | **Herd numbers from any source:** AgriWebb API where available, an export from any app (including Figured, where the accountant uses it), a standard spreadsheet, or the accountant's year-end livestock schedule. Minimum: opening and closing head by class, births, deaths, purchases and sales, per PIC, per financial year. | Works for every farm, including paper-based ones | Lender's own annual-review head count, scored lower |
| 4 | **NLIS through the grazier:** the grazier exports their own movement report or authorises HerdProof on ISC's third-party form; in parallel, ask ISC for a licence that allows derived results to go to the lender | Independent check without waiting for a licence | Mark the cross-check "not assessed" |
| 5 | **AgriWebb partnership** | Saves farmer time for its users; ask for written rights to share derived results with a nominated lender and to include data in benchmarks | Upload path (rank 3) |
| 6 | **Carcase data (myFeedback) and biomass (Cibo Labs)** | Extra checks, not required | Leave "not assessed" |

**Product changes this review recommends:**

- An upload path with a fixed template, and an accountant invite, as first-class steps next to "Connect AgriWebb".
- A pack that names each source and how it arrived (API, upload, grazier export), so a lender and assurer can weigh it. The confidence score already marks checks it could not assess as "not assessed".
- A loan-to-entity-to-PIC map at onboarding, with consent from each entity that holds data.
- SLATS as a second source for the deforestation check, alongside DEA.
- The AgriWebb and NLIS API adapters stay, but as optional accelerators.

The demo still shows the AgriWebb and NLIS route, because it is the quickest to show. It is one route, not the only one.

## 7. Edge cases

| Case | Impact | Likelihood | Mitigation |
|---|---|---|---|
| **Agistment** (cattle on another PIC, or others' cattle on yours) | Herd book and NLIS do not match; emissions belong to the cattle owner, land checks to the land operator | High, especially in drought | Record agistment in and out as events with the PIC; attribute emissions to the cattle owner by days; land checks only for PICs the borrower operates; show it in the pack |
| **Several PICs per business, or a shared PIC** | Transfers between own PICs look like sales; a shared PIC holds other people's cattle | High | Map business to PICs at onboarding; net out internal transfers; for a shared PIC, get every holder's consent or exclude it |
| **Leased land** | The cadastre shows the owner, not the operator | Medium | Grazier lists the parcels it operates; land checks cover operated parcels; leased land flagged |
| **Mixed farms** (sheep, crops, cattle) | The beef method covers cattle only; fuel and fertiliser are shared | High | Say "beef enterprise only"; split shared inputs by a stated rule; AIA has calculators for 17 commodities if the lender wants the whole business |
| **Feedlots and backgrounding** | Cattle leave the boundary; feedlot emissions belong to another business | Medium (record 1.66M head on feed in 2026) | Boundary is cattle on the borrower's PICs; feedlots stay out of scope; custom-fed cattle flagged |
| **Trading versus breeding herds** | Traders' intensity is driven by purchased cattle | Medium | Show gross emissions and intensity; compare like with like |
| **Paper or spreadsheet farms** | No API | High among small family farms | Upload template and accountant route; the pack shows "uploaded" |
| **Incomplete or wrong herd records** | False flags or false comfort; MLA calls reconciled herd numbers "a major challenge" | High | Cross-checks flag gaps; grazier corrects with a reason; both versions kept; nothing fixed silently |
| **NLIS tag loss, replacement or late recording** | Tag-level matches fail for legitimate reasons | High | Match on counts and dates within tolerance, not tags alone; run checks a few weeks after year end |
| **NLIS rebuild** (go-live late 2027) | An API client built now may need rework | Certain | Use grazier exports until the new API is stable |
| **Boundary uncertainty** | Wrong area, wrong tree-cover result | Medium | Grazier picks cadastre parcels; minimum about 10 ha; area mismatch shown |
| **Cloud and satellite gaps; release lag** | Missing years; DEA's 2026 data is expected around April 2027 | Medium | Annual products; "insufficient data" status; SLATS as a second source |
| **Lawful clearing** (permits, regrowth, thinning) | A "review" looks like a fail | Medium in QLD | "Review", never "fail"; grazier attaches permit evidence |
| **Drought and destocking years** | Liveweight produced can fall or turn negative; intensity swings | Medium | Multi-year view; flag the year; lender sees the reason |
| **Northern stations with yearly musters** | Head counts are estimates | Medium | Accept muster estimates, flagged; give the pasture check less weight |
| **Family trusts and several entities behind one loan** | Borrower, PIC holder and software account holder differ | High | Map loan to entities to PICs; lender confirms the borrower group |
| **Consent from the right legal person** | A manager or agent clicks "Allow" for a company or trust | Medium | Consent signed by an authorised officer of each entity; record who consented and in what capacity |
| **Revocation** | The lender still holds a copy it used in a published report | Certain to come up | Lender may keep versions already received for its records; no new versions after revocation (already built) |
| **Change of ownership mid-year** | PIC and records pass to a new owner | Low | Consents and packs are tied to a period and an entity |
| **Data ownership disputes with a software vendor** | Vendor terms limit what a partner may do | Medium | Rely on the farmer's export right; keep upload as a fallback |
| **Vendor API change or shutdown** | A connector stops working | Medium | Adapters behind one contract; upload path always available |
| **Privacy and security** | Family farm data is often personal information; draft privacy reforms (31 Aug 2026) define consent as voluntary, informed, current, specific and unambiguous; ISC requires immediate breach notice and no offshore disclosure | Certain | Treat all farm data as personal information; host in Australia; aim for Farm Data Code certification |
| **Lender asks about non-consenting borrowers** | Pressure to infer | Medium | Never infer; those borrowers stay on proxies |

## 8. Open questions for calls

**Regional Investment Corporation**
- When is the first financed-emissions disclosure, and which year's data will it use?
- How many active borrowers run cattle? What do you already collect at annual review (head counts, financial statements)?
- Would you invite borrowers to share a pack, and would you treat it as the borrower's own reported emissions (PCAF score 2)?
- What would you pay per borrower, and from which budget?

**AgriWebb**
- What are the partner terms? May a partner send derived results (not raw records) to a lender the farmer nominates? May consented data go into de-identified benchmarks?
- What does access cost, and what share of the Australian herd does AgriWebb manage today?
- Are you building a lender product, and would you partner instead?

**ISC**
- Can an analytics provider become a Systems Provider under the Producer segment?
- With the producer's consent, may derived NLIS results (counts, match rates) appear in a pack shared with a lender? Clauses 7.2(f), 9.1(c)(iii) and 10.1(b) appear to need your written consent.
- Can a producer authorise HerdProof on the NLIS third-party authorisation form? May a producer pass their own movement report (Excel export) to a service provider?
- Will fees apply on renewal, and when will the new NLIS API be stable?

**Regional and mid-tier lenders**
- What do you collect from cattle borrowers today? Would you make sharing a pack part of annual review? At what price?

**Farm accountants**
- Do you keep head counts by class with year-end livestock values? Do you use Figured? Would you upload them with the client's consent, and for what fee?

**An assurance provider**
- Would you score a HerdProof pack as PCAF option 1b (score 2) or 2b (score 3)? What evidence would limited assurance need?

**Cibo Labs, MLA and Pairtree**
- Cibo Labs: is there an API licence for derived figures in packs shared with lenders?
- MLA: could HerdProof be added as an associate user in myFeedback with the producer's consent, and may it use the data in packs shared with lenders?
- Pairtree: how did your prototype get NLIS and NVD access?

## 9. Sources

Accessed 13–22 December 2026 unless noted. Publication dates are in brackets.

**ISC, NLIS and MLA**
- ISC API access process: https://www.integritysystems.com.au/about/api/
- NLIS System Access Agreement v1.0 (Jan 2025): https://integritysystems.com.au/globalassets/isc/pdf-listing-block/nlis-api-system-access-agreement-11.02.2025.pdf
- ISC Developer Portal terms of use: https://www.integritysystems.com.au/identification--traceability/NLIS-Database-Uplift-Project/developer-portal-and-testing-environment-terms-of-use/
- Third-party access to ISC accounts (14 Dec 2023): https://integritysystems.com.au/about/news--events/news/2023/enabling-third-party-access-to-your-integrity-systems
- NLIS rebuild moved to late 2027 (Beef Central, 29 Oct 2026): https://www.beefcentral.com/?p=251499
- NLIS rebuild background (ISC, 29 Jun 2025): https://www.integritysystems.com.au/about/red-meat-integrity-systems/The-NLIS-is-changing/
- ISC geolocation API and report for EUDR: https://www.integritysystems.com.au/livestock-production-assurance/lpa-requirements/voluntary-modules/eudr-for-feedlots-and-processors/
- Lifetime traceability loss reasons (Nov 2024): https://integritysystems.com.au/contentassets/15ba7faa6cd54859a1b0257894d6fdbe/lifetime-traceable-reasons-for-loss---november-2024.pdf
- NLIS producer movement report guide (export to Excel): https://integritysystems.com.au/globalassets/isc/pdf-files/nlis-documents/how-tos-pdfs/view-livestock-transferred-onto-or-off-your-pic---device-report
- Livestock Data Link replaced by myFeedback (ISC): https://www.integritysystems.com.au/data--feedback/livestock-data-link/
- myFeedback associate users for advisors and agents (MLA): https://www.mla.com.au/news-and-events/industry-news/improve-your-clients-productivity-with-myfeedback/
- About Livestock Data Link (older ISC guide): https://www.integritysystems.com.au/globalassets/isc/pdf-files/ldl-pdf-files/about-livestock-data-link.pdf
- MLA HerdFlow project (28 Jan 2026): https://www.mla.com.au/research-and-development/reports/2027/p.psh.1526---herdflow-livestock-accouting-for-beef-businesses
- MLA and Cibo Labs pasture project (24 May 2023): https://www.mla.com.au/contentassets/9d148c6d96b344de8cff0ab0ac6b2c6a/p.psh.1286-cibo-finalreport_feb2024_final.pdf
- MLA and Pairtree data portal (23 Nov 2022): https://www.nationaltribune.com.au/data-collaboration-now-easier-than-ever/

**Farm software and data terms**
- AgriWebb >15% of national herd (Oct 2022): https://techcrunch.com/2022/10/10/agriwebbs-software-seeks-to-boost-yields-lower-environmental-impacts-for-farmers-and-ranchers/
- AgriWebb API docs: https://docs.agriwebb.com · partner registration: https://docs.agriwebb.com/partner-registration
- AgriWebb Marketplace integrations: https://www.agriwebb.com/marketplace-integrations/
- AgriWebb on farm data ownership: https://www.agriwebb.com/blog/owning-your-farm-data-in-the-agriwebb-marketplace/
- AgriWebb sustainability page: https://www.agriwebb.com/sustainability
- AgriWebb customer agreement (25 Feb 2026; text not read): https://www.agriwebb.com/legal/customer-agreement
- AgriWebb customer agreement (15 Oct 2019, superseded): https://agriwebb.com/wp-content/uploads/2025/02/AgriWebb-Global-Customer-Agreement-15-October-2019.pdf
- Australian Farm Data Code register of certified providers: https://nff.org.au/?p=15462
- Figured livestock for advisers: https://www.figured.com/en-au/advisers/livestock
- Xero API pricing change (Accountants Daily, 8 Dec 2025): https://www.accountantsdaily.com.au/technology/21986-all-you-can-eat-xero-data-buffet-comes-to-abrupt-end
- Cibo Labs directory listing (third-party, not Cibo Labs' own docs): https://apis.io/providers/cibo-labs/
- Cibo Labs products: https://www.cibolabs.com.au/products
- ATO valuing livestock: https://www.ato.gov.au/business/primary-producers/livestock-and-other-assets/valuing-livestock/
- ABARES technology use survey (2016–17 data; Beef Central, 2 Nov 2018): https://www.beefcentral.com/ag-tech/connectivity-still-challenges-greater-technology-uptake-in-beef-industry/

**Open land data**
- DEA Land Cover: https://knowledge.dea.ga.gov.au/data/product/dea-land-cover-landsat/
- QLD SLATS 2024–25 key findings (17 Dec 2026): https://www.qld.gov.au/environment/land/management/mapping/statewide-monitoring/slats/slats-reports/2024-25-slats-report/key-findings
- QLD SLATS data (Parquet; licence "Not Specified"): https://www.data.gov.au/data/dataset/statewide-landcover-and-trees-study-slats-woody-vegetation-change-report/resource/9ca02f97-9597-482d-8607-7a1fb22ab2b0
- NSW SLATS guide (24 Jul 2026): https://www.nsw.gov.au/regional-and-primary-industries/native-vegetation-land-management/resources-and-guides/understanding-slats-reporting-and-land-management-nsw
- QLD cadastre access: https://www.business.qld.gov.au/running-business/support-assistance/mapping-data-imagery/data/digital-cadastral/access/

**Demand and regulation**
- Commonwealth financed-emissions guidance (3 Nov 2026): https://www.finance.gov.au/sites/default/files/2026-11/financed-emissions-guidance.pdf
- Commonwealth Climate Disclosure tranches: https://www.finance.gov.au/governance-and-risk/climate-action-government-operations/commonwealth-climate-disclosure/commonwealth-climate-disclosure-requirements
- RIC Annual Report 2024–25: https://www.ric.gov.au/sites/default/files/documents/RIC_25-70_2024-25_Annual_Report.pdf
- RIC A$1 billion new loan funding: https://www.ric.gov.au/news/ric-welcomes-australian-government-commitment-1-billion-boost-new-funding
- RIC Corporate Plan 2026–27: https://www.ric.gov.au/sites/default/files/documents/Corporate_Plan_2026-27.pdf
- PCAF data quality options (DitchCarbon summary of the PCAF Standard): https://ditchcarbon.com/resources/guides/pcaf-data-quality-by-asset-class
- ASIC Scope 3 proportionality (Deloitte summary, Aug–Sep 2026): https://www.deloitte.com/au/en/services/audit-assurance/analysis/clarity-corporate-reporting-august-september-2026.html
- EUDR amendment and dates (Linklaters): https://sustainablefutures.linklaters.com/post/102ly55/eu-changes-to-deforestation-regulation-reach-the-finish-line
- EUDR review, no further changes (Chambers, on COM(2026) 191 of 4 May 2026): https://chambers.com/articles/eudr-review-lands-but-the-text-stays-here-is-what-actually-changes
- Draft privacy reforms (MinterEllison, Sep 2026): https://www.minterellison.com/insights/2026/09/draft-tranche-2-privacy-reforms-what-they-mean-for-businesses
- ABARES farm size (largest 10% of beef farms, almost 61% of output): https://www.agriculture.gov.au/abares/research-topics/surveys/disaggregating-farm-size
- ANZ Agri InFocus (26 Nov 2026; 1.66M head on feed): https://www.anz.com.au/newsroom/media/2026/november/australia-gets-more-beef-from-every-animal/

**Competitors and banks**
- Ruminati advisor update (CFOtech, 26 Jun 2025): https://cfotech.com.au/story/ruminati-expands-emissions-platform-for-advisors-producers
- CommBank Ruminati rollout (AuctionsPlus Pulse, 5 May 2024): https://pulse.auctionsplus.com.au/news/commbank-rolls-out-ruminati-baseline-tool-to-customers
- Ruminati in AgriWebb: https://help.agriwebb.com/en/articles/8640435-ruminati-emissions-calculator-integration
- AIA Emissions Accounting Platform grant (Beef Central, 25 Aug 2025): https://www.beefcentral.com/carbon/6-4m-grant-to-consolidate-ag-emissions-accounting/
- NAB soil carbon pilot: https://news.nab.com.au/news/nab-empowering-farmers-with-carbon-measurement-technology
- Black Box Co (Beef Central, 10 Feb 2021): https://www.beefcentral.com/?p=186147

**Not verified.** AgriWebb's current herd share and 2026 terms; whether other herd apps offer APIs; whether accountants keep head counts by class; the myFeedback export format and whether HerdProof can be an associate user; whether an analytics provider can use ISC's third-party form; AuctionsPlus and processor data routes; the licence of the SLATS spatial files and other states' cadastres; the Regional Investment Corporation's beef share. Each is listed in section 8 as a question to ask.
