# Prefix Sums

## Core Idea
Precompute running totals `prefix[i]` so the sum of *any* subarray `[l..r]` can be answered in `O(1)` time via `prefix[r + 1] - prefix[l]`.

## Business & Analytics Parallels
- Fast cumulative revenue, running cash-flow balances, and arbitrary date-range totals in financial tables
- Cohort retention and rolling KPI dashboards

## Completed Examples
- *(Upcoming)*
