import pandas as pd

# Sensitivity table: modeling lunch-hour revenue lift across zoning percentages (20% to 50%)
zones = [0.20, 0.30, 0.40, 0.50]
rows = []
for z in zones:
    recovered_groups = round(14 * z * 2.1, 1)
    monthly_rev_lift = round(recovered_groups * 26.50 * 22, 2)
    rows.append({"dining_only_zone_pct": f"{int(z*100)}%", "extra_lunch_groups_per_day": recovered_groups, "projected_monthly_lift_usd": monthly_rev_lift})

df_sens = pd.DataFrame(rows)
open("analysis/zoning_sensitivity_matrix.md", "w").write("# Zoning Sensitivity Matrix\n\n" + df_sens.to_string(index=False) + "\n")
print(df_sens.to_string(index=False))
