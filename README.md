🚀 Fraud Detection using Machine Learning

📌 Overview

Fraud detection isn’t just about building a model, it’s about handling imbalance, uncertainty, and evolving patterns.

In this project, I built a system combining supervised and unsupervised learning to simulate how real-world fraud detection systems operate.

👉 Focus: Detect both known fraud patterns and unknown anomalies

⚙️ Approach
🔹 Supervised Learning

Logistic Regression

Random Forest

✔ Detects known fraud patterns
✔ Higher precision

🔹 Unsupervised Learning

Isolation Forest

One-Class SVM

✔ Detects unknown or new fraud
✔ Higher recall

📊 Model Comparison

<img width="1084" height="632" alt="image" src="https://github.com/user-attachments/assets/5fcbbd0a-17d0-41fc-b20f-7dcffdefc9ed" />



📈 Key Results
Model	              Precision	      Recall	    F1 Score
Logistic Regression	0.85	           0.78	       0.81
Random Forest     	0.92	           0.88	       0.90
Isolation Forest  	0.30	           0.65	       0.41
One-Class SVM	      0.09	           0.61	       0.15

🧠 Key Insights

Accuracy (~99%) is misleading due to class imbalance

Precision vs Recall tradeoff is critical

Classification models → better for known fraud

Anomaly detection → better for unknown fraud

Best systems combine both


🛠️ Tech Stack

Python

Pandas

NumPy

Scikit-learn

Matplotlib
