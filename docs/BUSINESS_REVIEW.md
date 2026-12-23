# HerdProof business review

A sceptical outsider's review from public sources, updated 24 December 2026. No lender or farmer has been interviewed. Prices and thresholds marked *assumed* are guesses to test.

## Verdict

**Not a good business on what we know. Paused.** It restarts only if a lender pays for a trial.

| Question | Answer |
|---|---|
| Can we build it? | Yes. The herd check works on typed-in numbers, with no account. |
| Do lenders need emissions packs from us? | No. They can report from estimates, and a competitor already works with several of them. |
| Do they need a herd check? | A few might. The losses we found are small. |
| How many customers would it take? | 2,000 checks a year at A$150 (*assumed*) to cover A$300,000 of costs. We see no route to that. |
| Can we build a dataset nobody else has? | Only if lenders use it. See the [data plan](DATA_PLAN.md). |

**New since 23 December.** [StockCo ran a two-year pilot with Ruminati][stockco-rum], and [Bendigo Bank piloted it too][bendigo]. The livestock lender we thought fitted best already knows the competitor. That leaves smaller lenders, such as [AgriFunder, Ottley, AgriLending and Delaypay][nonbank].

## Why the emissions case is weak

- **Our first target does not need us.** The Regional Investment Corporation already reports its loan emissions with estimates, at data quality score 5 (the lowest). It says it will watch for ways to improve, but commits to no farm data collection ([climate statement 2025–26][ric]).
- **A competitor is already there.** Ruminati sells banks farm emissions data shared with each farmer's agreement, and shows CommBank and Rabobank among its partners ([Ruminati][rum]). CommBank offers eligible customers 12 months free ([partnership page][rum-cba]).
- **Our data score claim is at risk.** CommBank's 2024 climate report gives score 3, not 2, where it has customer farm activity data.

## The better question: is the herd really there?

When a lender's security is cattle, missing cattle are a direct loss. The checks HerdProof already runs (records against movements) fit that question, and emissions become an extra.

**For**

- Fraud over cattle that did not exist has happened. In the US, one rancher's false invoices passed US$200 million ([summary][ghost]). In Australia, a former breeder is before the NSW courts over alleged cattle sales fraud; he has pleaded not guilty ([ABC, Jun 2025][abc-nsw]).
- Lenders already spend effort here: inspections, yearly reviews and movement tracking.

**Against**

- **A leading specialist built its own tool.** StockCo's software reads the national movement database live and raises alerts ([research report, 2017][stockco]).
- **Losses look small.** That report lists one Australian missing-livestock loss of $19,000 and a long-run New Zealand loss rate of 0.4%. StockCo's Australian book was A$228 million in September 2026 ([Heartland][heartland]).
- **Others count cattle.** [CattleQuants][cq] uses drones and AI for US lenders. We compare records; we do not count animals.
- **The name is taken.** A 2026 hackathon project also called [HerdProof][hp2] checks cattle counts for lenders. We need a trademark check, and probably a new name.

**Rough size.** If a lender paid 0.1% of its livestock loans a year (*assumed*), a A$228 million book is worth about A$230,000. That is one of the largest customers we could name, and it already has a tool.

## What changes

| Before | Now |
|---|---|
| Lead with emissions evidence | Lead with a herd check; emissions are an extra |
| Regional Investment Corporation first | Smaller lenders and rural brokers without a stock-tracking tool |
| AgriWebb and NLIS connections | The farmer's own records and their own NLIS report, typed in or uploaded |
| A$50–150 per farm a year | A$150 per check (*assumed*), done at loan start or yearly review |

## How the herd check works

1. The lender asks the borrower for their herd numbers and their own NLIS movement report.
2. HerdProof adds it up: opening herd, plus births and purchases, minus deaths and sales. It compares that with the number declared to the lender, and compares purchases and sales with the movements.
3. The lender sees the gap in head and in dollars, measured against the farm's records and again against NLIS, with the questions to ask and the papers that would settle them.

**Limits.** It does not count cattle. A gap can be innocent, such as agistment or a move between a farmer's own properties. Calves are not in NLIS until tagged or moved. A farmer could edit their own report, so a lender should have them download it in front of it, or ask ISC for a verified route.

## The test: two weeks, no spending

Run this only if a lender shows interest first.

| Step | Pass | If it fails |
|---|---|---|
| Show the herd check to 5 smaller lenders or livestock finance brokers | 3 say they have had a stock mismatch in the last two years | Stop |
| Ask each to try it on one real loan, with the borrower's consent | 2 do it | Stop |
| Ask for a paid trial of 20 checks at A$150 | 1 pays | Stop |

Use the [field test kit](FIELD_TEST.md) to run it.

## Hard questions

- **Why would a lender not use its own staff?** Most do. The case is only for lenders too small to build a tool and too large to visit every farm.
- **Why would a borrower agree?** Because it is a condition of the loan, or saves a visit. There is no other strong reason.
- **What stops a copy?** Very little. This is the weakest part of the plan.

[ric]: https://www.ric.gov.au/sites/default/files/documents/Climate-Statement-FY2025-26.pdf
[rum]: https://ruminati.com.au/products/vision
[rum-cba]: https://ruminati.com.au/partners/collaboration-cba
[ghost]: https://en.wikipedia.org/wiki/Ghost_cattle_fraud
[abc-nsw]: https://www.abc.net.au/news/2025-06-27/nsw-cattle-breeder-pleads-not-guilty-to-fraud-charges/105468070
[stockco]: https://www.fiig.com.au/docs/default-source/issues/stockco-research.pdf
[heartland]: https://www.listcorp.com/asx/hgh/heartland-group-holdings-limited/news/heartland-trading-update-3427605.html
[cq]: https://cattlequants.com/why-use-drones-for-livestock-collateral-verification/
[hp2]: https://portal.dnhacks.org/e/2026/showcase/herdproof
[stockco-rum]: https://stockco.com.au/stockco-and-ruminati-join-forces-on-farm-emissions-pilot-project/
[bendigo]: https://www.bendigoadelaide.com.au/globalassets/documents/bendigoadelaide/investorcentre/results-and-reporting/sustainability-reports/climate-disclosure-2024.pdf
[nonbank]: https://www.farmweekly.com.au/story/8847603/how-the-rise-of-non-bank-finance-has-affected-the-cattle-market/
