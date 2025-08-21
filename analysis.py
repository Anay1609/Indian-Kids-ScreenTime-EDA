import pandas as pd
import numpy as np

df=pd.read_csv('C:\\Users\\Anayg\\Desktop\\Projects\\Data Science\\Indian kids screentime\\Indian_Kids_Screen_Time.csv')
print(df.head())

print(df.head())
print("\nDataset Shape:", df.shape)
print("\nData Types:\n", df.dtypes)

# Summary stats
print("\nSummary Statistics:\n", df.describe(include="all"))

# Unique values in columns
print("\nUnique Devices:", df["Primary_Device"].unique())
print("Unique Health Impacts:", df["Health_Impacts"].unique())

# Average screen time by gender
print(df.groupby("Gender")["Avg_Daily_Screen_Time_hr"].mean())

# Average screen time by location
print(df.groupby("Urban_or_Rural")["Avg_Daily_Screen_Time_hr"].mean())

# Count of exceeded vs not exceeded
print(df["Exceeded_Recommended_Limit"].value_counts())

# NumPy: find median screen time
median_screen_time = np.median(df["Avg_Daily_Screen_Time_hr"])
print("Median Screen Time (hrs):", median_screen_time)

# Correlation between age and screen time
print("Correlation (Age vs Screen Time):", 
np.corrcoef(df["Age"], df["Avg_Daily_Screen_Time_hr"])[0,1])
