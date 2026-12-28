
import os
import pandas as pd

# Input and output paths
input_file = "kpi_outputs/kpi_summary.csv"
output_folder = "kpi_outputs"

os.makedirs(output_folder, exist_ok=True)

# Load the calculated KPI summary
kpi_df = pd.read_csv(input_file)

# Convert KPI rows into dashboard-friendly columns
dashboard_df = kpi_df.set_index("KPI").T
dashboard_df.columns = [
    column.lower()
    .replace(" (%)", "_percent")
    .replace(" ", "_")
    .replace("'", "")
    for column in dashboard_df.columns
]

# Save dashboard-ready KPI data
dashboard_df.to_csv(
    os.path.join(output_folder, "dashboard_kpis.csv"),
    index=False
)

print("Dashboard KPI file created successfully!")
print("\nDashboard data:")
print(dashboard_df.to_string(index=False))
print("\nSaved: kpi_outputs/dashboard_kpis.csv")
