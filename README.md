# Predicting Digital Banking Usage Using Supervised Machine Learning

**A Customer Financial Profile Approach**

University of Rwanda — College of Science and Technology — School of Science
Department of Mathematics, Y3 Applied Mathematics

**Author:** HABIMANA Vedaste
**Registration Number:** 223003380

---

## Project Overview

This project applies supervised machine learning to predict whether a bank customer uses digital banking services, based on their financial profile (Annual Income, Account Balance, Credit Score, Loan Amount, Loan Repayment Amount, and Customer Tenure).

The workflow includes:
- Exploratory Data Analysis (EDA)
- Data preprocessing (encoding, scaling, train/test split)
- Training and comparing 5 classification models: Logistic Regression, Decision Tree, Random Forest, KNN, and SVM
- Model evaluation (Accuracy, Precision, Recall, F1-Score, ROC-AUC)
- Feature importance analysis
- Hyperparameter tuning of the best-performing model

## Key Result

**Logistic Regression** was the best-performing model, achieving **55% accuracy** and **ROC-AUC of 0.565** — only marginally better than random guessing. This suggests the available financial features have a weak relationship with digital banking adoption in this dataset (see full discussion in the report).

## Repository Structure

```
.
├── data/
│   └── Dataset7_Banking.xlsx          # Raw dataset (1000 customers, 8 columns)
├── notebooks/
│   └── Digital_Banking.ipynb          # Full analysis notebook (EDA + ML)
├── scripts/
│   ├── 01_data_analysis.py            # Standalone EDA script
│   └── 02_machine_learning.py         # Standalone ML modeling script
├── outputs/
│   └── figures/                       # All generated charts (EDA + model evaluation)
├── reports/
│   └── Digital_Banking_Project_Report.docx   # Full written project report
├── requirements.txt
└── README.md
```

## How to Run

1. Clone the repository:
   ```bash
   git clone https://github.com/<your-username>/digital-banking-prediction.git
   cd digital-banking-prediction
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Run the EDA script:
   ```bash
   cd scripts
   python 01_data_analysis.py
   ```

4. Run the ML modeling script:
   ```bash
   python 02_machine_learning.py
   ```

   Or open `notebooks/Digital_Banking.ipynb` in Jupyter to run everything interactively.

## Dataset

| Column | Description |
|---|---|
| CustomerID | Unique customer identifier (dropped before modeling) |
| AnnualIncome | Customer's annual income |
| AccountBalance | Current account balance |
| CreditScore | Customer's credit score |
| LoanAmount | Total loan amount taken |
| LoanRepaymentAmount | Amount repaid towards loan |
| CustomerTenure | Length of relationship with the bank |
| DigitalBankingUsage | **Target variable** — Yes/No |

## Results Summary

| Model | Accuracy | Precision | Recall | F1-Score | ROC-AUC |
|---|---|---|---|---|---|
| **Logistic Regression** | **0.55** | 0.549 | 0.657 | 0.598 | **0.565** |
| SVM | 0.53 | 0.533 | 0.637 | 0.580 | 0.560 |
| Decision Tree | 0.53 | 0.533 | 0.627 | 0.577 | 0.528 |
| KNN | 0.46 | 0.471 | 0.471 | 0.471 | 0.478 |
| Random Forest | 0.45 | 0.463 | 0.490 | 0.476 | 0.472 |

Full methodology, visuals, and discussion are available in the [project report](reports/Digital_Banking_Project_Report.docx).

## License

This project is for academic purposes (University of Rwanda coursework).
