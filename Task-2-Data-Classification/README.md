# DecodeLabs AI Internship - Project 2

## Data Classification Using AI (KNN on Iris Dataset)

## Overview

This project demonstrates a supervised machine learning workflow using the Iris dataset and the K-Nearest Neighbors (KNN) algorithm.

The implementation covers:

* Dataset loading and exploration
* Feature scaling
* Train-test split
* Hyperparameter tuning
* Model training
* Performance evaluation
* Visualization
* Prediction on unseen samples

---

## Workflow

```text
Iris Dataset
    ↓
Feature Scaling
(StandardScaler)
    ↓
Train-Test Split
(80% / 20%)
    ↓
Optimal K Selection
(Elbow Method)
    ↓
KNN Training
    ↓
Predictions
    ↓
Evaluation
    ↓
Visualization
```

---

## Project Structure

```text
Task-2-Data-Classification/

├── iris_classifier.py
├── requirements.txt
├── README.md
├── dashboard.png
└── screenshots/
```

---

## Dataset Information

| Property    | Value     |
| ----------- | --------- |
| Dataset     | Iris      |
| Samples     | 150       |
| Classes     | 3         |
| Features    | 4         |
| Algorithm   | KNN       |
| Split Ratio | 80% / 20% |

### Features

* Sepal Length
* Sepal Width
* Petal Length
* Petal Width

### Classes

* Setosa
* Versicolor
* Virginica

---

## Technologies Used

* Python
* NumPy
* Pandas
* Matplotlib
* Seaborn
* Scikit-Learn

---

## Installation

Clone the repository:

```bash
git clone https://github.com/praveen4107/decodelabs_tasks.git
```

Navigate to the project folder:

```bash
cd Task-2-Data-Classification
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the project:

```bash
python iris_classifier.py
```

---

## Evaluation Metrics

The model is evaluated using:

* Accuracy Score
* F1 Score
* Classification Report
* Confusion Matrix

Typical results:

| Metric    | Value |
| --------- | ----- |
| Accuracy  | ~96%  |
| F1 Score  | ~0.96 |
| Optimal K | 5     |

---

## Visualizations

The project generates the following visualizations:

* Elbow Curve
* Confusion Matrix
* Classification Dashboard

Generated output:

```text
dashboard.png
```

---

## Prediction Demo

Example samples:

```python
[5.1, 3.5, 1.4, 0.2]

[6.2, 2.9, 4.3, 1.3]

[7.0, 3.1, 5.9, 2.1]
```

Predicted classes:

```text
setosa
versicolor
virginica
```

---

## Concepts Demonstrated

* Supervised Learning
* Classification
* Feature Scaling
* Train-Test Split
* K-Nearest Neighbors
* Hyperparameter Tuning
* Confusion Matrix
* F1 Score
* Model Validation

---

## Project Structure

```text
Task-2-Data-Classification/

├── iris_classifier.py
├── requirements.txt
├── README.md
├── dashboard.png
└── screenshots/
```
