# ism2411 Capstone Project - IT Helpdesk Ticketing System

# Author: Christopher Estevez

# Business Questions:
# 1. Which ticket types take longest, and which miss their deadline most?
# 2. Which support channel has the happiest clients?
# 3. Which day of the week is busiest, and did anything unusual happen in the fall?

# AI Usage: Generator for pandas and matplotlib syntax help

import pandas as pd
import matplotlib.pyplot as plt

# load then head then info then describe
print("Loading data...")

df = pd.read_csv("data/capstone_it_helpdesk.csv")

print(df.shape)

print(df.head())

df.info()

print(df.describe())
print(df.isnull().sum())

# document the issues

# 27 missing values in opened date
# 120 missing values in channel
# 702 missing values in satisfaction
# billed amount is stored as text not number
# client size is string not number

# clean the data

# make all column names lower case
df.columns = df.columns.str.lower()

# make the opened date in datetime format
df['opened date'] = pd.to_datetime(
    df['opened date']
    , errors='coerce'
)

# take of dollar sign and convert billed amount to float
df['billed amount'] = (
    df['billed amount']
        .str.replace('$', '', regex=False)
        .str.replace(',', '', regex=False)
)

df['billed amount'] = pd.to_numeric(
    df['billed amount'],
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

# round everything to 2 decimal places
df = df.round(2)

# save cleaned data
df.to_csv("data/capstone_it_helpdesk_cleaned.csv", index=False)

# Question 1

revenue_by_category = (
    df.groupby("category")
    ["billed amount"]
    .sum()
    .sort_values(ascending=False)
)
print(revenue_by_category)

# chart

revenue_by_category.plot(kind='bar')
plt.title("Revenue by Ticket Category")
plt.xlabel("Category")
plt.ylabel("Revenue ($)")
plt.tight_layout()    
plt.savefig("charts/question1.png")
plt.show()

# Question 2

avg_resolution = (
    df.groupby("category")
    ["resolution hours"]
    .mean()
    .sort_values(ascending=False)
)
print(avg_resolution)

# chart
# some resolution hours = 9999 which are impossible, so we will remove those from the chart
df = df[df["resolution hours"] != 9999]

avg_resolution.plot(kind='bar')
plt.title("Average Resolution Time by Ticket Category")
plt.xlabel("Category")
plt.ylabel("Average Resolution Time (hours)")
plt.tight_layout()    
plt.savefig("charts/question2.png")
plt.show()

# Question 3

client_revenue = (
    df.groupby("client size")
    ["billed amount"]
    .sum()
    .sort_values(ascending=False)
)
print(client_revenue)

# chart

client_revenue.plot(kind='bar')
plt.title("Revenue by Client")
plt.xlabel("Client Name")
plt.ylabel("Revenue ($)")
plt.tight_layout()
plt.savefig("charts/question3.png")
plt.show()


print(df["category"].value_counts())

# chart 4 channel counts
channel_counts = df["channel"].value_counts()
print(channel_counts)

channel_counts.plot(kind='bar')
plt.title("Ticket Counts by Support Channel")
plt.xlabel("Support Channel")
plt.ylabel("Ticket Counts")
plt.tight_layout()
plt.savefig("charts/question4.png")
plt.show()