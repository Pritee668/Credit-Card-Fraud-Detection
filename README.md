# Credit Card Fraud Detection

This project focuses on detecting fraudulent credit card transactions using **Machine Learning techniques**.  
We built and evaluated models to classify transactions as fraud or non-fraud, handling class imbalance effectively to improve accuracy and reliability.

---

## Features

- **Data Preprocessing:**

  - Efficient data loading using Pandas
  - Handled large datasets with memory optimization
  - Feature scaling with StandardScaler for better model performance

- **Exploratory Data Analysis (EDA):**

  - Fraud vs Non-Fraud count visualization (class imbalance)
  - Scatter plots to identify behavioral differences (e.g., distance from home vs fraud)
  - Correlation heatmap to understand feature dependencies

- **Handling Class Imbalance:**

  - Applied `class_weight="balanced"` in Random Forest
  - Penalized misclassification of fraud cases to improve detection

- **Models Used:**

  - Random Forest Classifier
  - XGBoost
  - LightGBM

- **Evaluation Metrics:**
  - Confusion Matrix (True/False Positives & Negatives)
  - Precision-Recall Curve
  - ROC AUC Score

---

## Results

- Successfully detected fraudulent transactions despite class imbalance
- Achieved strong predictive performance using **Random Forest and XGBoost**
- ROC AUC score and Precision-Recall curves demonstrated reliable fraud detection

---

## Tech Stack

- **Programming Language:** Python
- **Libraries:** Pandas, NumPy, Scikit-learn, Matplotlib, Seaborn
- **Algorithms:** Random Forest, XGBoost, LightGBM

---

## Team Members

- Pritee Gupta
- Jenil Ranbir
- Chabungbam Manmohan

---

## Future Scope

- Deploy as a **real-time fraud detection system** with a web interface
- Experiment with **deep learning models** for higher accuracy
- Integration with **financial APIs** for live monitoring

---

## Web Interface (Future Work)

- Planned to build a simple web app for real-time transaction checks.

---

### Thank You!

This project was created as part of a Machine Learning study on **Fraud Detection Systems**.
