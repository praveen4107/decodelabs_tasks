"""
===========================================================
DecodeLabs AI Internship - Project 2
Data Classification Using AI
Algorithm: K-Nearest Neighbors (KNN)
Dataset : Iris Dataset
===========================================================
"""

import warnings

warnings.filterwarnings("ignore")

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import (
    accuracy_score,
    confusion_matrix,
    classification_report,
    f1_score
)

print("=" * 60)
print("DecodeLabs AI Internship | Project 2")
print("Data Classification Using AI")
print("=" * 60)

# ==========================================================
# STEP 1 : LOAD DATASET
# ==========================================================

iris = load_iris()

X = pd.DataFrame(
    iris.data,
    columns=iris.feature_names
)

y = pd.Series(
    iris.target,
    name="species"
)

print("\nDataset Loaded Successfully")

print(f"Samples : {len(X)}")
print(f"Features : {X.shape[1]}")
print(f"Classes : {list(iris.target_names)}")

print("\nFirst Five Records\n")

df = X.copy()

df["species"] = y.map({
    0: "setosa",
    1: "versicolor",
    2: "virginica"
})

print(df.head())

# ==========================================================
# STEP 2 : FEATURE SCALING
# ==========================================================

print("\n" + "=" * 60)
print("Feature Scaling")
print("=" * 60)

scaler = StandardScaler()

X_scaled = scaler.fit_transform(X)

print("StandardScaler applied successfully")

# ==========================================================
# STEP 3 : TRAIN TEST SPLIT
# ==========================================================

print("\n" + "=" * 60)
print("Train Test Split")
print("=" * 60)

X_train, X_test, y_train, y_test = train_test_split(

    X_scaled,

    y,

    test_size=0.2,

    random_state=42,

    shuffle=True

)

print("Training samples :", len(X_train))
print("Testing samples :", len(X_test))

# ==========================================================
# STEP 4 : FIND OPTIMAL K
# ==========================================================

print("\n" + "=" * 60)
print("Finding Optimal K")
print("=" * 60)

errors = []

k_values = range(1, 21)

for k in k_values:

    model = KNeighborsClassifier(

        n_neighbors=k

    )

    model.fit(

        X_train,

        y_train

    )

    pred = model.predict(

        X_test

    )

    error = 1 - accuracy_score(

        y_test,

        pred

    )

    errors.append(error)

optimal_k = errors.index(

    min(errors)

) + 1

print("Optimal K :", optimal_k)

# ==========================================================
# STEP 5 : TRAIN MODEL
# ==========================================================

print("\n" + "=" * 60)
print("Training KNN")
print("=" * 60)

knn = KNeighborsClassifier(

    n_neighbors=optimal_k

)

knn.fit(

    X_train,

    y_train

)

predictions = knn.predict(

    X_test

)

print("Model trained successfully")

# ==========================================================
# STEP 6 : EVALUATION
# ==========================================================

accuracy = accuracy_score(

    y_test,

    predictions

)

f1 = f1_score(

    y_test,

    predictions,

    average="weighted"

)

print("\nAccuracy :", round(

    accuracy * 100,

    2

), "%")

print("F1 Score :", round(

    f1,

    4

))

print("\nClassification Report\n")

print(

    classification_report(

        y_test,

        predictions,

        target_names=iris.target_names

    )

)

cm = confusion_matrix(

    y_test,

    predictions

)

print("\nConfusion Matrix\n")

print(cm)

# ==========================================================
# STEP 7 : VISUALIZATION
# ==========================================================

fig, ax = plt.subplots(

    1,

    2,

    figsize=(12, 5)

)

# Elbow curve

ax[0].plot(

    k_values,

    errors,

    marker="o"

)

ax[0].set_title(

    "Elbow Method"

)

ax[0].set_xlabel(

    "K"

)

ax[0].set_ylabel(

    "Error Rate"

)

ax[0].grid()

# Confusion Matrix

sns.heatmap(

    cm,

    annot=True,

    fmt="d",

    cmap="Blues",

    xticklabels=iris.target_names,

    yticklabels=iris.target_names,

    ax=ax[1]

)

ax[1].set_title(

    "Confusion Matrix"

)

plt.tight_layout()

plt.savefig(

    "dashboard.png",

    dpi=300

)

print("\nDashboard saved as dashboard.png")

plt.show()

# ==========================================================
# STEP 8 : LIVE PREDICTION
# ==========================================================

print("\n" + "=" * 60)

print("Prediction Demo")

print("=" * 60)

flowers = [

    [5.1, 3.5, 1.4, 0.2],

    [6.2, 2.9, 4.3, 1.3],

    [7.0, 3.1, 5.9, 2.1]

]

scaled = scaler.transform(

    flowers

)

result = knn.predict(

    scaled

)

labels = [

    iris.target_names[i]

    for i in result

]

print("\nPredictions")

for i, flower in enumerate(flowers):

    print(

        f"{flower} -> {labels[i]}"

    )

# ==========================================================
# SUMMARY
# ==========================================================

print("\n" + "=" * 60)

print("PROJECT SUMMARY")

print("=" * 60)

print("Dataset      :", "Iris")

print("Samples      :", len(X))

print("Algorithm    :", "KNN")

print("Optimal K    :", optimal_k)

print("Accuracy     :", round(

    accuracy * 100,

    2

), "%")

print("F1 Score     :", round(

    f1,

    4

))

print("=" * 60)