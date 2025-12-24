import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.datasets import fetch_california_housing


housing = fetch_california_housing()
df = pd.DataFrame(housing.data, columns=housing.feature_names)
df["HousePrice"] = housing.target

print(df.info())
print(df.describe())
print(df.isnull().sum())

plt.figure(figsize=(8, 5))
sns.histplot(df["HousePrice"], bins=30, kde=True)
plt.title("Distribution of House Prices")
plt.show()

plt.figure(figsize=(8, 5))
sns.scatterplot(x=df["MedInc"], y=df["HousePrice"])
plt.title("Median Income vs House Price")
plt.show()

plt.figure(figsize=(10, 8))
sns.heatmap(df.corr(), annot=True, cmap="coolwarm")
plt.title("Feature Correlation Heatmap")
plt.show()
