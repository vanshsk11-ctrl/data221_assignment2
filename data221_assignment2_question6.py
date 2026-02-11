import pandas as pd
import numpy as np

#Load crime data
crime_data = pd.read_csv("crime-data.csv")

#Creates a new column risk where violent crimes is at least 0.5
#HighCrime if at least 0.5 if not LowCrime
crime_data["risk"] = np.where(
    crime_data["ViolentCrimesPerPop"] >= 0.5,
    "HighCrime",
    "LowCrime"
)

#Checks the average rate of unemployment depending on risk factor
unemployment_by_risk = crime_data.groupby("risk")["PctUnemployed"].mean()



#Computes and displays the unemployment rate depending on if they are High or Low crime
if "HighCrime" in unemployment_by_risk.index:
    high_crime_unemployment = unemployment_by_risk["HighCrime"]
    print(f"High Crime Areas: {high_crime_unemployment:.4f} ({high_crime_unemployment * 100:.2f}%)")
else:
    print("High Crime Areas Unemployment Rate: No data available")

if "LowCrime" in unemployment_by_risk.index:
    low_crime_unemployment = unemployment_by_risk["LowCrime"]
    print(f"Low Crime Areas Unemployment Rate: {low_crime_unemployment:.4f} ({low_crime_unemployment * 100:.2f}%)")
else:
    print("Low Crime Areas Unemployment Rate: No data available")

