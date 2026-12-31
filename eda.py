import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("books.csv")
df["rating"] = df["rating"].map({"One": 1, "Two": 2, "Three": 3, "Four": 4, "Five": 5})

# Data check
df.info()
print(df.describe())
print("Missing values:\n", df.isnull().sum())

# Chart 1: prices
df["price"].plot(kind="hist", bins=20, title="Price distribution")
plt.savefig("price.png")
plt.close()

# Chart 2: ratings
df["rating"].value_counts().sort_index().plot(kind="bar", title="Books per rating")
plt.savefig("rating.png")
plt.close()

# Question: do higher rated books cost more?
print(df.groupby("rating")["price"].mean())
print("Task 2 done")