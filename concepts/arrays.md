# Arrays

## Core Idea
Arrays (Python `list`) store ordered data sequentially. Many seemingly `O(n^2)` nested-loop problems collapse to `O(n)` by tracking minimal running state in a single pass.

## Key Patterns
- **Single-Pass State Tracking:** Maintain running variables (e.g., `min_cost`, `max_profit`) as you scan left to right.
- **Two Pointers:** Move two indexes inward or in tandem to avoid extra space.
- **Sliding Window:** Expand/shrink a contiguous window for moving averages, rate limits, or longest valid segments.

## Business & Analytics Parallels
- Time-series price tracking, margin windows, and drawdown calculations
- Sessionization and moving-window anomaly detection

## Completed Examples
- [#121 Best Time to Buy and Sell Stock](../challenges/2026/12-december/0121-best-time-to-buy-and-sell-stock.py)
