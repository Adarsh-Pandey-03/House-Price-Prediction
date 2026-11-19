import pandas as pd

data=pd.read_csv("data.csv")

print(data.head())

print(f"row: {data.shape[0]} column: {data.shape[1]}")

print("Statistics Of Data:")
print(data.describe())

print("Info About Data:")
print(data.info())

print("Total Null Values:")
print(data.isna().sum())

data.drop(columns=["date","sqft_living","sqft_lot","sqft_above","sqft_basement"
                   ,"yr_built","yr_renovated","street","city","statezip",
                   "country"],inplace=True)

print(data.head())

data.to_csv("House_data.csv",index=False)


