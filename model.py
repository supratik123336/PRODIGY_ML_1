import pandas as pd
from sklearn.linear_model import LinearRegression
import pickle

# Load your CSV
df = pd.read_csv("data.csv")

# Features and target
X = df[['SquareFeet', 'Bedrooms', 'Bathrooms']]
y = df['Price']

# Train model
model = LinearRegression()
model.fit(X, y)

# Save to pickle
with open('model.pkl', 'wb') as f:
    pickle.dump(model, f)

print("✅ Model trained and saved to model.pkl")
