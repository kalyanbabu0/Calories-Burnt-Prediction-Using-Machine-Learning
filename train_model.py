import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import RandomForestRegressor
import joblib

# Load data
calories_df = pd.read_csv('calories.csv')
exercise_df = pd.read_csv('exercise.csv')

# Combine datasets
df = pd.concat([exercise_df, calories_df['Calories']], axis=1)

# Select features and target
X = df[['Age', 'Height', 'Weight', 'Duration']]
y = df['Calories']

# Split the data
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Scale features
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

# Train model
model = RandomForestRegressor(n_estimators=100, random_state=42)
model.fit(X_train_scaled, y_train)

# Save model and scaler
joblib.dump(model, 'calories_model.pkl')
joblib.dump(scaler, 'scaler.pkl')

print("Model training completed and saved!")