# HerdProof data plan

What data HerdProof uses, what only we would hold, and how consent works. Checked 25 December 2026. Not legal advice.

## Do we have enough to start?

**Enough to run one herd check for one lender: yes, once ISC confirms its rules. Enough to train a model or publish anything: no.** We hold no real farm data.

| Data | What it gives us | Can we use it now? | Limit |
|---|---|---|---|
| **Farmer's own cattle numbers** (main source) | The herd check, which is what we sell | Yes, with the farmer's consent | Only what the farmer reports |
| **Farmer's own NLIS report** | Cattle moved on and off the farm | Not confirmed: ask ISC in writing before totals go to a lender | Not for training or group results until ISC agrees in writing |
| [ABARES farm surveys](https://www.agriculture.gov.au/abares/data/farm-data-portal) | Real average herd, calves, cattle bought and sold, and price for beef farms in each state | **In use** in the demo. CC BY 4.0: commercial use is allowed with credit | Averages from a survey, not single farms. Some small-state figures are rough |
| Digital Earth Australia satellite data | Ground and tree cover | Yes, free, with credit | Support only. Cannot see cattle |
| Demo data | Shows the product | Yes | Made up. Never use it as evidence |

## What only we would hold

Every check that a farmer agrees to adds one record to the register (`herdproof herd add`). It holds the number declared, the number the records explain, the reason for each gap and how it was settled. Each lender sees only its own loans.

**The collection could be ours. Each farmer's data would stay theirs** to give to anyone. Paid checks come first; group results are a later idea with no price and no buyer yet.

## Consent

- Two separate forms, in the [field test kit](FIELD_TEST.md#5-consent-forms). One covers the check. The other is optional: HerdProof sends it straight to the farmer after the check, and never tells the lender the answer.
- Names, PICs, tag numbers and exact location are removed; only the state or territory stays. No method is perfect. States with fewer than 5 farms are left out.
- To delete a farmer's numbers later, we keep a scrambled code with them; its key is a separate file.
- Follow-up contacts are a separate list, kept by hand outside the register. The receipt number links a farmer to their record, so store the list apart. Delete the entry once the gap is settled or the farmer asks.

## What is built, and what is not

- **Built:** the register, the step that removes names and exact places, receipts, deletion, group results for 5 or more farms, and training rows without names ([how](ENGINEERING.md#how-consented-data-is-stored)).
- **Not built:** a trained model. There is no real data yet. The register is empty.
