# Cost ledger

Ceiling: **USD 200/month in total**, including existing costs (`docs/GOVERNANCE.md` §6).

## Validation note
Rows with `status=TO_FILL` are incomplete baseline records, not zero-cost records. Do not fill `amount_usd` by estimation or inference. The owner must enter amounts from invoices, statements, or other authoritative records and change the status to `VERIFIED` only when the amount and period are supported by evidence. Unknown values remain unknown.

The verified total is the sum of `amount_usd` for rows with `status=VERIFIED`. Compare it with the ceiling at each weekly review.

## Lovable submission efficiency control
Before any Lovable request is sent, use the Hub role `lovable-submission-quality-credit-efficiency-controller` as the mandatory pre-send gate. Review existing implementation and request history, detect semantic duplicates, rate credit intensity, and consolidate to the smallest complete change. After timeout or ambiguous response, check the original request status before retrying. Cancel only safely cancellable duplicate drafts/queued requests; never delete source code or completed work. Use authoritative balance data only, record UNKNOWN when unavailable, and enforce the existing project-specific daily cap. Keep measured credits separate from estimates; no purchases, subscriptions or platform-limit bypasses. This document records governance only and does not install a runtime or grant direct Lovable permissions.
