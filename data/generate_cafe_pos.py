import numpy as np
import pandas as pd

np.random.seed(108)
n = 1200

day_part = np.random.choice(
    ["Morning_Commute (07-11)", "Lunch_Rush (11:30-14:30)", "Afternoon_Chill (14:30-18)"],
    size=n,
    p=[0.35, 0.35, 0.30],
)

patron_type = np.random.choice(
    ["Solo_Laptop_Camper", "Lunch_Diner_Group", "Quick_Takeaway"],
    size=n,
    p=[0.38, 0.34, 0.28],
)

# Table size occupied (1-seat bar, 2-top, 4-top communal/booth)
table_seats = np.where(
    patron_type == "Quick_Takeaway",
    0,
    np.where(
        patron_type == "Solo_Laptop_Camper",
        np.random.choice([2, 4], size=n, p=[0.55, 0.45]),  # Solo campers often take 4-tops
        np.random.choice([2, 4], size=n, p=[0.30, 0.70]),
    ),
)

# Dwell time in minutes
dwell_mins = np.where(
    patron_type == "Quick_Takeaway",
    np.random.normal(6, 2, n).clip(2, 15).round(0),
    np.where(
        patron_type == "Solo_Laptop_Camper",
        np.random.normal(145, 35, n).clip(45, 240).round(0),
        np.random.normal(48, 12, n).clip(20, 90).round(0),
    ),
)

# Order spend in USD ($)
order_spend = np.where(
    patron_type == "Quick_Takeaway",
    np.random.normal(6.50, 1.50, n).clip(3.50, 14.00).round(2),
    np.where(
        patron_type == "Solo_Laptop_Camper",
        np.random.normal(8.20, 2.40, n).clip(4.00, 18.00).round(2),  # 1 coffee + occasional pastry
        np.random.normal(26.50, 6.80, n).clip(12.00, 52.00).round(2), # Food + drinks
    ),
)

# Walk-away queue abandonment during Lunch Rush when 4-tops are blocked
walkaway_flag = np.where(
    (day_part == "Lunch_Rush (11:30-14:30)") & (patron_type == "Lunch_Diner_Group"),
    np.random.binomial(1, 0.31, n),
    np.random.binomial(1, 0.04, n),
)

df = pd.DataFrame({
    "order_id": [f"ORD-{5001+i}" for i in range(n)],
    "day_part": day_part,
    "patron_segment": patron_type,
    "table_capacity_occupied": table_seats,
    "dwell_time_mins": dwell_mins.astype(int),
    "order_spend_usd": order_spend,
    "queue_walkaway_lost": walkaway_flag,
})

df.to_csv("data/cafe_pos_dwell_logs.csv", index=False)
print("Saved data/cafe_pos_dwell_logs.csv with", len(df), "records.")
