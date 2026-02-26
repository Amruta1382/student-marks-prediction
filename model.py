import pandas as pd
from sklearn.linear_model import LinearRegression
import pickle

# Load data
data = pd.read_csv("student_marks.csv")

# Split data
X = data[['Hours']]
y = data['Marks']

# Train model
model = LinearRegression()
model.fit(X, y)

# Save trained model
pickle.dump(model, open("model.pkl", "wb"))

print("Model trained successfully!")