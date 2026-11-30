# 4-Week Pilot Rollout Plan & UAT Acceptance Matrix

## 1. Phased Implementation Roadmap
- **Week 1 (Baseline & Prep):** Configure POS receipt Wi-Fi token logic (`FR-02`), install entrance pickup shelf (`FR-03`), and brief baristas on non-confrontational hospitality scripts.
- **Week 2 (Soft Launch — Weekday Lunch Window):** Activate Zone A dining priority (11:30 AM–2:30 PM, Mon–Fri) across 4 communal/4-top tables.
- **Week 3 (Afternoon Retention Offset):** Launch the *"2:30 PM Second-Cup Pass"* so solo laptop regulars feel rewarded for shifting long study sessions to off-peak hours.
- **Week 4 (Post-Pilot Audit):** Compare Week 2–3 POS RevPASH, walk-away counts, and Google/customer sentiment scores against Week 1 baseline.

## 2. User Acceptance Testing (UAT) & Operational Sign-Off Criteria
| UAT ID | Test Scenario | Expected Outcome / Pass Criteria |
|---|---|---|
| **UAT-01** | Single espresso order ($4.50) printed at POS | Receipt prints valid 120-minute Wi-Fi access code without manual cashier override. |
| **UAT-02** | Lunch combo order ($18.00) printed at POS | Receipt automatically prints 240-minute Wi-Fi access code. |
| **UAT-03** | Mobile order placed at 12:15 PM peak | Ticket routes to barista prep screen with `PICKUP-SHELF` tag; customer collects without entering register line. |
| **UAT-04** | Solo regular seated in Zone A at 11:20 AM | Barista offers complimentary batch-brew top-up when inviting transition to window bar seating. |
