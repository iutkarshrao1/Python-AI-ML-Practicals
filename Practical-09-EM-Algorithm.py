
import numpy as np
from sklearn.mixture import GaussianMixture
import matplotlib.pyplot as plt

# Sample dataset
X = np.array([
    [1, 2], [1.5, 1.8], [2, 2.5],
    [8, 8], [8.5, 9], [9, 8.5]
])

# Create Gaussian Mixture Model
model = GaussianMixture(
    n_components=2,
    random_state=42
)

# Train model using EM algorithm
model.fit(X)

# Predict clusters
labels = model.predict(X)

print("Cluster Labels:")
print(labels)

print("\nCluster Means:")
print(model.means_)

print("\nModel Converged:")
print(model.converged_)

# Visualize clusters
plt.scatter(X[:, 0], X[:, 1], c=labels)
plt.title("EM Algorithm - Gaussian Mixture Model")
plt.xlabel("X Axis")
plt.ylabel("Y Axis")
plt.show()
