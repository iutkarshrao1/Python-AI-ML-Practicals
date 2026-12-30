
from sklearn.neighbors import KNeighborsClassifier

# Training dataset
X = [
    [1, 2],
    [2, 3],
    [3, 3],
    [6, 7],
    [7, 8],
    [8, 8]
]

# Class labels
y = ['A', 'A', 'A', 'B', 'B', 'B']

# Create KNN model
model = KNeighborsClassifier(n_neighbors=3)

# Train model
model.fit(X, y)

# Predict new data
new_data = [[5, 6]]

prediction = model.predict(new_data)

print("New Data:", new_data)
print("Predicted Class:", prediction[0])
