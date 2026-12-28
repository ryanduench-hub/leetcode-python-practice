# Difference Arrays

## Core Idea
Instead of updating every element in a range `[l..r]` in `O(n)` per update, record `+delta` at `diff[l]` and `-delta` at `diff[r + 1]`, then take one prefix sum at the end.

## Business & Analytics Parallels
- Peak concurrent bookings / hotel or meeting-room occupancy checks
- Scheduling capacity across overlapping shifts or promotional discount windows

## Completed Examples
- *(Upcoming)*
