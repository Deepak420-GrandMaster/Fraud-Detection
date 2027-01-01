"""Trains the four classic models on the same split and measures each one.

Needs creditcard.csv next to this file. Download it from
https://www.kaggle.com/datasets/mlg-ulb/creditcardfraud
"""

import pandas as pd
from sklearn.ensemble import IsolationForest, RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import confusion_matrix, f1_score, precision_score, recall_score
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

data = pd.read_csv("creditcard.csv")
data[["Time", "Amount"]] = StandardScaler().fit_transform(data[["Time", "Amount"]])

# The same split as the notebook, so the results can be compared.
X_train, X_test, y_train, y_test = train_test_split(
    data.drop(columns="Class"), data["Class"], test_size=0.2, random_state=42)


def report(name, predicted):
    _, false_alarms, missed, caught = confusion_matrix(y_test, predicted).ravel()
    print(f"{name:20} precision {precision_score(y_test, predicted):.2f}  "
          f"recall {recall_score(y_test, predicted):.2f}  F1 {f1_score(y_test, predicted):.2f}  "
          f"caught {caught}, missed {missed}, false alarms {false_alarms}", flush=True)


model = LogisticRegression(max_iter=1000).fit(X_train, y_train)
report("Logistic Regression", model.predict(X_test))

model = RandomForestClassifier(n_estimators=100, n_jobs=-1, random_state=42).fit(X_train, y_train)
report("Random Forest", model.predict(X_test))

# The last one never sees the labels. It only looks for unusual payments.
model = IsolationForest(contamination=0.02, random_state=42).fit(X_train)
report("Isolation Forest", model.predict(X_test) == -1)
