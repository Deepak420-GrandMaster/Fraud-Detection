# Fraud Detection

![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white) ![scikit-learn](https://img.shields.io/badge/scikit--learn-F7931E?logo=scikitlearn&logoColor=white) ![TensorFlow](https://img.shields.io/badge/TensorFlow-FF6F00?logo=tensorflow&logoColor=white) ![MIT License](https://img.shields.io/badge/MIT%20License-green)

Which model is best at spotting stolen credit cards? I compared five of them on **284,807 real card payments**. Only 492 of those were fraud, which is about 1 in 580.

![Precision and recall of five models](images/model-comparison.png)

**Jump to:** [Why accuracy lies](#why-accuracy-lies) · [Results](#results) · [What I learned](#what-i-learned) · [Run it](#run-it)

## Why accuracy lies

A model that says "nothing is fraud" would be right 99.8% of the time and catch nobody. So I measure two other things:

- **Precision:** when the alarm rings, how often is it really fraud?
- **Recall:** out of all the fraud, how much did we catch?

## Results

Every model was tested on the same 56,962 payments it had never seen. 98 of them were fraud.

| Model | Learns from labels? | Precision | Recall | F1 |
|---|---|---|---|---|
| **Random Forest** | Yes | 0.97 | 0.77 | **0.86** |
| Neural network | Yes | 0.88 | 0.78 | 0.83 |
| Logistic Regression | Yes | 0.86 | 0.60 | 0.71 |
| One-Class SVM | No | 0.09 | 0.61 | 0.15 |
| Isolation Forest | No | 0.07 | 0.78 | 0.12 |

<details>
<summary><b>What that means in real payments</b></summary>

<br>

| Model | Fraud caught | Fraud missed | False alarms |
|---|---|---|---|
| Random Forest | 75 | 23 | 2 |
| Logistic Regression | 59 | 39 | 10 |
| Isolation Forest | 76 | 22 | 1,081 |

Random Forest and Isolation Forest catch almost the same amount of fraud. But Isolation Forest also bothers 1,081 honest customers.

</details>

<details>
<summary><b>I also tried K-Means. It did not work</b></summary>

<br>

K-Means split the payments into two groups, but the groups had little to do with fraud. Its precision was 0.003. I kept it in the notebook because a failed idea is still useful to know about.

</details>

## What I learned

- **Labels matter.** Models that learn from past fraud raise far fewer false alarms.
- **Models without labels still have a job.** They can flag strange payments that don't look like any fraud we have seen before.
- **A real system would use both,** and a person would check the alarms from the second group.

## Run it

1. Download `creditcard.csv` from [Kaggle](https://www.kaggle.com/datasets/mlg-ulb/creditcardfraud) and put it in this folder.
2. Install the tools: `pip install pandas numpy scikit-learn tensorflow seaborn matplotlib`
3. Run `python compare_models.py`

| File | What it does |
|---|---|
| `fraud_detection_ml_learning.py` | The notebook as a script: neural network, Isolation Forest, K-Means and One-Class SVM |
| `compare_models.py` | Trains Random Forest, Logistic Regression and Isolation Forest on the same split |
| `Fraud Detection ML Learning - Colab.pdf` | The notebook with its results |

## License

MIT. See [LICENSE](LICENSE).

---

<p align="center">
  👨‍💻 <b>Created by Deepak Prajapati</b><br>
  <a href="https://deepak420-grandmaster.github.io/Deepak_Prajapati_portfolio.github.io/">Portfolio</a> · <a href="https://www.linkedin.com/in/deepak-prajapati-695963204">LinkedIn</a> · <a href="https://github.com/Deepak420-GrandMaster">GitHub</a>
</p>
