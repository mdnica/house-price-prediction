from sklearn.datasets import fetch_california_housing
import pandas as pd

housing =  fetch_california_housing()

df = pd.DataFrame(housing.data, columns=housing.feature_names)
df['HousePrice'] =  housing.target

print(df.head())