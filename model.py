import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
import pickle

# Load data
data = pd.read_csv("data/students.csv")

# Target (average score)
data['average_score'] = (
    data['math score'] + 
    data['reading score'] + 
    data['writing score']
) / 3

# Select ONLY required features
data = data[['gender', 'lunch', 'test preparation course', 'average_score']]

# One-hot encoding
data = pd.get_dummies(data)

# Split
X = data.drop("average_score", axis=1)
y = data["average_score"]

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

# Train model
model = RandomForestRegressor()
model.fit(X_train, y_train)

# Save feature names (VERY IMPORTANT)
pickle.dump((model, X.columns), open("model.pkl", "wb"))