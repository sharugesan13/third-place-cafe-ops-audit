# Third-Place Café Ops Audit: Solving the "Laptop Camper vs. Lunch Rush" Bottleneck

A **Service Operations & Product Delivery** case study modeling capacity allocation, Revenue Per Available Seat-Hour (**RevPASH**), and queue friction in independent specialty cafés.

## 1. The Business Problem
Independent specialty cafés thrive as "third places" for remote workers and creatives—but face a sharp unit-economics conflict during peak hours:
- **Peak Capacity Squeeze:** Solo laptop patrons occupy 4-top tables for ~145 minutes on a single beverage (~$1.42/seat-hour), forcing higher-margin lunch groups (~$11.85/seat-hour) to abandon the queue.
- **Counter Congestion:** Mobile takeaway pickups bottleneck at the main espresso bar during the 11:30 AM–2:30 PM rush.
- **Goal:** Recover lost peak lunch revenue without alienating loyal solo regulars or compromising the café’s calm atmosphere.

## 2. As-Is vs. To-Be Floor & Order Workflow

```mermaid
flowchart LR
    subgraph AsIs["As-Is: Unzoned Peak Bottleneck"]
        A1["Solo Laptop Takes 4-Top at 11:00 AM"] --> A2["12:15 PM Lunch Group Arrives"]
        A2 --> A3["Zero 4-Tops + Bar Queue Clogged"]
        A3 --> A4["31% Lunch Walk-Away Loss"]
    end

    subgraph ToBe["To-Be: Time-Boxed Zoning + Pickup Shelf"]
        B1["30% Tables Dining-Only (11:30–14:30)"] --> B2["Mobile Orders Route to Pickup Shelf"]
        B2 --> B3["Lunch Groups Seated in < 4 Mins"]
        B3 --> B4["2:30 PM Second-Cup Pass Retains Solo Regulars"]
    end
```

## 3. Quantitative Findings (n = 1,200 POS & Dwell Records)
| Patron Segment | Avg Spend | Avg Dwell Time | Avg Seats Occupied | RevPASH ($/Seat-Hr) |
|---|---|---|---|---|
| **Lunch Diner Group** | $26.50 | 48 min | 3.4 | **$11.85** |
| **Solo Laptop Camper** | $8.20 | 145 min | 2.9 | **$1.42** |
| **Quick Takeaway** | $6.50 | 6 min | 0 (Counter) | **N/A** |

### Visual Evidence
![RevPASH vs Dwell Time](assets/revpash_vs_dwell.png)

![Lunch Rush Walk-Away Impact](assets/lunch_walkaway_impact.png)

## 4. Product Delivery & Business Analysis Artifacts
- **[Business Requirements Document & RICE Prioritization Matrix](docs/BRD-and-RICE-Matrix.md):** Full functional specifications (`FR-01`–`FR-03`) and RICE scoring comparing physical zoning, POS Wi-Fi tokens, and pickup shelves against costly IoT apps.
- **[4-Week Pilot Rollout & UAT Matrix](docs/Pilot-Rollout-and-UAT.md):** Phased operational rollout plan, hospitality guardrails, and testable UAT acceptance criteria (`UAT-01`–`UAT-04`).
- **[RevPASH Audit Summary](analysis/revpash_findings.md):** Complete unit-economics breakdown from the simulated POS dataset.
