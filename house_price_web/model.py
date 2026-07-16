import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression

# LOAD DATA
df = pd.read_csv("Housing_v2.csv")

# CLEANING
columns = ['Price', 'Bedrooms', 'Bathrooms', 'Floor Area', 'Land Area']
df = df[columns]

df = df.fillna(df.mean())

# REMOVE OUTLIERS
Q1 = df['Price'].quantile(0.25)
Q3 = df['Price'].quantile(0.75)
IQR = Q3 - Q1

df = df[(df['Price'] >= Q1 - 1.5*IQR) & (df['Price'] <= Q3 + 1.5*IQR)]

# LOG TRANSFORM
df['Price_log'] = np.log1p(df['Price'])

# FEATURES
X = df[['Bedrooms', 'Bathrooms', 'Floor Area', 'Land Area']]
y = df['Price_log']

# TRAIN
model = LinearRegression()
model.fit(X, y)

# PREDICT FUNCTION
def predict_price(bed, bath, floor, land):
    data = np.array([[bed, bath, floor, land]])
    log_price = model.predict(data)
    price = np.expm1(log_price)
    return round(price[0], 2)