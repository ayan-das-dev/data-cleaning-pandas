import pandas as pd

df = pd.read_csv("../data/raw_data.csv")

#  Handle missing values
df["discount"] = df["discount"].fillna(0)
df["product"] = df["product"].fillna("Unknown")

#  Remove duplicates
df = df.drop_duplicates(subset=["order_id"])

# Standardize column names
df.columns = df.columns.str.lower().str.replace(" ", "_")

# 4. Calculate net profit
df["net_profit"] = df["final_amount"] - df["discount"]
df["net_profit"] = df["net_profit"].fillna(0)

# Filter data
electronics_df = df[df["category"] == "Electronics"]
high_value_df = df[df["final_amount"] > 20000]

#  Analysis
city_sales = df.groupby("city")["final_amount"].sum()
print(city_sales)
category_sales = df.groupby("category", as_index=False)["final_amount"].sum()
print(category_sales)

# Save cleaned data
df.to_csv("../output/cleaned_data.csv", index=False)
