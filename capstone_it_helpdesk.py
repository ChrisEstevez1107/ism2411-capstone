"""
ISM2411 Capstone Project - IT Helpdesk Ticketing Analysis
Author: Christopher Estevez
Date: 12/06/2026

Business Questions:
    1. Which ticket category generates the most revenue?
    2. Which ticket category has the longest average resolution time?
    3. Which client size generates the most revenue?
    4. Which support channel has the most tickets?

AI Usage: 
    Generator for pandas and matplotlib syntax help
    Explainer in data cleaning when I had errors while making the data clean    
"""

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# --- 1. LOAD ---

# load then head then info then describe

df = pd.read_csv("data/capstone_it_helpdesk.csv")

print("Raw Shape:", df.shape)

print(df.head())

df.info()

print(df.describe())
print(df.isnull().sum())

# --- 2. CLEAN ---

# document the issues

# 27 missing values in opened date
# 120 missing values in channel
# 702 missing values in satisfaction
# billed amount is stored as text not number
# resolution hours has 9999 which is impossible
# categories are not consistent, some have extra spaces, some are lower case, some are upper case

# clean the data

# make all column names lower case so they are standardized
df.columns = df.columns.str.lower().str.replace(" ", "_")

# make the opened date in datetime format so it can sort and be used for time series analysis
df['opened_date'] = pd.to_datetime(
    df['opened_date']
    , errors='coerce'
)

# take of dollar sign and convert billed amount to float so it can be used for calculations
df['billed_amount'] = (
    df['billed_amount']
        .str.replace('$', '', regex=False)
        .str.replace(',', '', regex=False)
)

df['billed_amount'] = pd.to_numeric(
    df['billed_amount'],
    errors='coerce'
)

# preserve the tickets by replacing the missing values in channel
df['channel'] = df['channel'].fillna('Unknown')

# replace the missing satisfaction values with the mean of the column
df['satisfaction'] = df['satisfaction'].fillna(df['satisfaction'].mean())

# remove any duplicates
df = df.drop_duplicates()

# fix category names to be consistent
df['category'] = df['category'].str.strip().str.title()
df["category"] = df["category"].replace({
    "Hard Ware": "Hardware",
    "Netwrok": "Network"
})

# some resolution hours = 9999 which are impossible, so we will remove those from the chart
df = df[df["resolution_hours"] != 9999]

# round everything to 2 decimal places
df = df.round(2)

print("Cleaned Shape:", df.shape)

# --- 3. DERIVED COLUMNS ---

df["day_of_week"] = df["opened_date"].dt.day_name()
df["month"] = df["opened_date"].dt.month_name()

# --- 4. DESCRIPTIVE SUMMARY ---

print("Descriptive statistics for cleaned data:")
print(df.describe())

print("Tickets by category:")
print(df["category"].value_counts())

print("Tickets by channel:")
print(df["channel"].value_counts())

# --- 5. BUSINESS QUESTION 1 ---

revenue_by_category = (
    df.groupby("category")
    ["billed_amount"]
    .sum()
    .sort_values(ascending=False)
    .round(2)
)
print("Business Question 1:")
print(revenue_by_category)

# chart

revenue_by_category.plot(kind='bar')
plt.title("Revenue by Ticket Category")
plt.xlabel("Category")
plt.ylabel("Revenue ($)")
plt.xticks(rotation=45)
plt.tight_layout()    
plt.savefig("charts/question1.png",
            dpi=150,
            bbox_inches='tight'
)
plt.show()

# --- 6. BUSINESS QUESTION 2 ---

avg_resolution = (
    df.groupby("category")
    ["resolution_hours"]
    .mean()
    .sort_values(ascending=False)
    .round(2)
)
print("Business Question 2:")
print(avg_resolution)

# chart

avg_resolution.plot(kind='bar')
plt.title("Average Resolution Time by Ticket Category")
plt.xlabel(" Ticket Category")
plt.ylabel("Average Resolution Time (hours)")
plt.xticks(rotation=45)
plt.tight_layout()    
plt.savefig("charts/question2.png", 
            dpi=150,
            bbox_inches='tight'
)
plt.show()

# --- 7. BUSINESS QUESTION 3 ---

client_revenue = (
    df.groupby("client_size")
    ["billed_amount"]
    .sum()
    .sort_values(ascending=False)
    .round(2)
)
print("Business Question 3:")
print(client_revenue)

# chart

client_revenue.plot(kind='bar')
plt.title("Revenue by Client Size")
plt.xlabel("Client Size")
plt.ylabel("Revenue ($)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("charts/question3.png", 
            dpi=150,
            bbox_inches='tight'
)
plt.show()

# --- 8. BUSINESS QUESTION 4 ---

print(df["category"].value_counts())

# chart 4 channel counts
channel_counts = df["channel"].value_counts()

print("Business Question 4:")
print(channel_counts)

channel_counts.plot(kind='bar')
plt.title("Ticket Counts by Support Channel")
plt.xlabel("Support Channel")
plt.ylabel("Ticket Counts")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("charts/question4.png", 
            dpi=150, 
            bbox_inches='tight'
)
plt.show()

# --- 9. SAVE CLEANED DATA ---

# save cleaned data
df.to_csv("data/capstone_it_helpdesk_cleaned.csv", index=False)
print("Capstone complete. Clean data saved to data/capstone_it_helpdesk_cleaned.csv")