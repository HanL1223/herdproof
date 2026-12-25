# HerdProof field test kit

> Active. The job now is five 15-minute calls to small livestock lenders. We go on if one pays for 20 checks, and then orders again. If none has paid by 31 March 2027 (proposed), we decide whether to carry on.

## 1. Who to call

Small lenders that take cattle as security and have no stock-tracking tool of their own. Skip large specialists; they already have one. The [business review](BUSINESS_REVIEW.md#who-might-pay) lists four reported by Farm Weekly; not confirmed by us.

## 2. Message to lenders

> Hi [name], I'm working on a quick check of whether the cattle on a loan file match the farm's own records and its NLIS movements. I'd like to learn how you do this today. Could you spare 15 minutes this week? I'm not asking you to buy anything on the call.

## 3. The call (15 minutes)

Ask first, show second.

1. How do you check cattle numbers today, how often, and what does it cost?
2. Can you already see the farmer's NLIS account?
3. In the last two years, has a count not matched the file? What happened?
4. Who else pays to have cattle checked, for example when cattle graze on someone else's land?
5. Show *Herd check* in the demo. Which part would you use? What is missing?

Follow up afterwards: "Twenty checks are A$300 each, A$6,000 plus any GST. Do you want them?" If yes, do the [three steps](BUSINESS_REVIEW.md#if-a-lender-says-yes) in order.

## 4. What to ask the farmer for

- Cattle at the start of the year, calves born and marked, bought, died and sold.
- The number of cattle they told the lender about, and the date of that count.
- Their own NLIS report for the same dates, downloaded with the lender watching.
- Any cattle away on other land, and any that belong to someone else.

## 5. Consent forms

Plain wording to start from. A lawyer must check it first.

**Form 1: the check.** Signed before the check.

> I agree that HerdProof may use my cattle numbers, my NLIS report and my reasons for any gap to do one herd check for [lender]. The lender will see the herd totals and movement totals I give, any gap and my reasons. The lender pays HerdProof for the check. My lender may charge me for this check if my loan terms allow it. I can ask first. HerdProof will not sell my data or share it with anyone else. HerdProof deletes my numbers and my NLIS report within 90 days, unless I agree to more on a separate form. I can ask it to delete them sooner. The lender may keep the report it already has.

**Form 2: optional.** HerdProof sends this straight to the farmer after the check. The lender is never told the answer.

> Say yes or no to each one. You can change your mind. Your answer does not change your check, and we will not tell your lender what you chose.
>
> ☐ **Learning.** HerdProof may keep my cattle numbers, my reasons for any gap and how it was settled, and use them to train its own computer models, without my name, PIC, tag numbers or exact location. We keep only my state or territory.
>
> ☐ **Group results.** HerdProof may use the same numbers in results for groups of 5 or more farms, and may be paid for those results. It will never sell my own numbers.
>
> ☐ **Follow-up.** HerdProof may keep my contact details and receipt number in a separate list, only to ask me how a gap was settled. It deletes them once the gap is settled, or sooner if I ask.
>
> We remove these details, but no method is perfect. We keep a scrambled code with your numbers, so we can find and delete them. The key to that code is in a separate file. If you change your mind, we delete your check and your numbers and stop using them. Models already trained and group results already shared cannot be undone.

Follow-up needs at least one of the other two ticks, because without them there is no record to update.

Leave the NLIS report out of Form 2 uses unless ISC, which runs NLIS, agrees in writing.

## 6. Keep score

| Lender | How they check now | Mismatch in two years? | Paid for 20 checks? | Ordered again? |
|---|---|---|---|---|
| 1 | | | | |
| 2 | | | | |
| 3 | | | | |
| 4 | | | | |
| 5 | | | | |

Keep the checks a farmer agreed to with `herdproof herd add`, and record how each gap was settled with `herdproof herd outcome` ([commands](ENGINEERING.md#commands)). Use the farm's PIC in the `farm` column; only a scrambled code is stored. To change their mind, a farmer sends the receipt. Within 90 days, delete the CSV rows and the NLIS report. After `herd withdraw`, also delete the farm's row from your CSV file.

Keep real names and farm numbers out of this repo.
