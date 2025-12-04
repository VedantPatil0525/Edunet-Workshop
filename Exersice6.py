# Pandas library is used to read the data from datasets and perform mathematical operations

import pandas as pd

data = {
    "Project": ["Solar Farm A", "Wind Turbine X", "Hydropower Y", "Solar Roof Z", "Geothermal Plant P"],
    "Technology": ["Solar", "Wind", "Hydropower", "Solar", "Geothermal"],
    "Capacity (MW)": [150, 300, 200, 50, 100], 
    "Cost (Million $)": [200, 400, 350, 100, 250],  
    "Location": ["California", "Texas", "Washington", "Nevada", "Idaho"],
    "Completion Year": [2023, 2024, 2022, 2025, 2023]
}

projects_df = pd.DataFrame(data)

print("\nGreen Technology Projects DataFrame:")
projects_df.head()