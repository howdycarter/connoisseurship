# The March invoice run took nine minutes

We moved invoice generation to a nightly job on March 4, 2026. It failed twice
in the first week. Both failures were the same bug: a timezone offset in the
Leander billing export, fixed by Priya Nair in commit 8f31c2.

The run now finishes in nine minutes, down from 41 minutes in February
(source: https://example.com/ops/invoice-timing). That number is ours, from
our own logs. I do not trust it past April, when volume doubles.

Two things still bother me. Refunds post a day late. Nobody has explained why,
and I have stopped pretending the queue order is principled. We will look
again after the April close, with the actual ledger open, not a dashboard.
