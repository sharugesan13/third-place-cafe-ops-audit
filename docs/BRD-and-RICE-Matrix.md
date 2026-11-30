# Business Requirements Document (BRD): Third-Place Capacity & Queue Optimization

## 1. Strategic Objective
Increase peak lunch-hour Revenue Per Available Seat-Hour (**RevPASH**) by **>= 25%** and reduce lunch-rush walk-away abandonment below **12%**, while preserving a welcoming, low-friction environment for regular solo remote workers outside peak dining windows.

## 2. RICE Prioritization Matrix (Operational & Digital Interventions)
| Intervention | Reach (Patrons/Mo) | Impact (1-3) | Confidence (%) | Effort (Person-Wks) | RICE Score | Priority |
|---|---|---|---|---|---|---|
| **Peak-Window Laptop-Free Dining Zone** (30% of 4-tops reserved for diners 11:30–14:30) | 3,200 | 3.0 | 90% | 0.5 | **17,280** | **P0 — Immediate Pilot** |
| **Dedicated Mobile Pickup Shelf & QR Routing** (Separates takeaway from espresso queue) | 2,800 | 2.0 | 95% | 1.0 | **5,320** | **P0 — Immediate Pilot** |
| **Afternoon "Second-Cup" Co-Working Pass** (Free batch brew refill after 2:30 PM) | 1,400 | 2.0 | 85% | 1.0 | **2,380** | **P1 — Retention Lever** |
| **IoT Table Occupancy Sensor App** (Live seat map on café website) | 2,000 | 1.5 | 60% | 6.0 | **300** | **P3 — Deprioritized** |

## 3. Functional & Operational Requirements
| Req ID | Requirement Description | Guardrail / Constraint |
|---|---|---|
| **FR-01** | **Time-Boxed Zone Signage & POS Table Tagging:** 4-top tables in Zone A display subtle tabletop tent cards indicating *"Dining Priority 11:30 AM – 2:30 PM; Laptops Welcome All Other Hours."* | Zero confrontational policing; baristas offer a seamless move to communal bar seating at 11:25 AM. |
| **FR-02** | **Two-Hour Wi-Fi Session Token on Single-Beverage Orders:** POS receipts print a 120-minute Wi-Fi voucher; orders >= $15 automatically issue a 240-minute voucher. | Ensures fair bandwidth and seat turnover without awkward staff reminders. |
| **FR-03** | **Decoupled Mobile Pickup Shelf:** App and web orders route directly to a heated/ambient pickup rack by the entrance, bypassing the main register queue. | Eliminates counter congestion during the 12:00 PM rush. |
