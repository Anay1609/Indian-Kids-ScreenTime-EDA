import pandas as pd
import matplotlib.pyplot as plt

df=pd.read_csv('C:\\Users\\Anayg\\Desktop\\Projects\\Data Science\\Indian kids screentime\\Indian_Kids_Screen_Time.csv')

# Histogram of screen time
plt.hist(df["Avg_Daily_Screen_Time_hr"], bins=20, edgecolor='black')
plt.title("Distribution of Daily Screen Time")
plt.xlabel("Hours per Day")
plt.ylabel("Frequency")
plt.show()

# Bar plot: Average screen time by device
device_means = df.groupby("Primary_Device")["Avg_Daily_Screen_Time_hr"].mean()
device_means.plot(kind="bar", color="blue", edgecolor="black")
plt.title("Average Screen Time by Device")
plt.xlabel("Primary Device")
plt.ylabel("Average Hours")
plt.show()

# Pie chart: Urban vs Rural
df["Urban_or_Rural"].value_counts().plot(kind="pie", autopct="%1.1f%%")
plt.title("Urban vs Rural Distribution")
plt.ylabel("")
plt.show()

# Age Group Analysis
df["Age_Group"] = pd.cut(df["Age"], bins=[5,10,15,20], labels=["6-10","11-15","16-20"])
plt.figure(figsize=(8,6))
df.groupby("Age_Group")["Avg_Daily_Screen_Time_hr"].mean().plot(kind="bar", color="pink", edgecolor="black")
plt.title("Average Screen Time by Age Group")
plt.xlabel("Age Group")
plt.ylabel("Avg Hours")
plt.show()