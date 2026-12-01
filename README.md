<div align="center">
  <h1>🛒 Customer Purchase Predictor (Random Forest Classifier)</h1>
  <p>A supervised Machine Learning classification model that predicts whether a customer is likely to purchase a product based on their <b>Age</b>, <b>Gender</b>, and <b>Estimated Salary</b>.</p>

  <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/Scikit--Learn-F7931E?style=for-the-badge&logo=scikit-learn&logoColor=white" />
  <img src="https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white" />
  <img src="https://img.shields.io/badge/Algorithm-Random_Forest-10B981?style=for-the-badge" />
</div>

---

## 🎯 Problem Statement

Predict whether a person is likely to purchase a product (`1 = Yes`, `0 = No`) using demographic and financial features:
- **Age**
- **Gender** (encoded via `LabelEncoder`)
- **Estimated Salary**

---

## ⚙️ How It Works

1. **Data Preparation:** Loads customer records (`age`, `gender`, `estimated_salary`, `purchased`) into a Pandas DataFrame.
2. **Preprocessing:** Converts categorical `gender` values (`m`/`f`) into numerical form using `LabelEncoder`.
3. **Train-Test Split:** Splits the dataset into 80% training and 20% testing sets (`random_state=42`).
4. **Model Training:** Trains a `RandomForestClassifier` with `100` decision trees (`n_estimators=100`).
5. **Interactive Prediction:** Takes real-time user input from the terminal (Age, Gender, Salary) and outputs whether the customer is likely to buy the product.

---

## 🛠️ Tech Stack

- **Language:** Python 3
- **Data Manipulation:** `pandas`
- **Machine Learning:** `scikit-learn` (`RandomForestClassifier`, `train_test_split`, `LabelEncoder`, `accuracy_score`)

---

## 🚀 Installation & Usage

### 1. Clone the repository
```bash
git clone [https://github.com/KiafAhmadKhan/Use-a-ramdom-forest-clasifier-wheather-a-person-is-likely-to-purchase-a--product-or-not.git](https://github.com/KiafAhmadKhan/Use-a-ramdom-forest-clasifier-wheather-a-person-is-likely-to-purchase-a--product-or-not.git)
cd Use-a-ramdom-forest-clasifier-wheather-a-person-is-likely-to-purchase-a--product-or-not


## 🚀 Installation & Usage

```bash
git clone [https://github.com/KiafAhmadKhan/Use-a-ramdom-forest-clasifier-wheather-a-person-is-likely-to-purchase-a--product-or-not.git](https://github.com/KiafAhmadKhan/Use-a-ramdom-forest-clasifier-wheather-a-person-is-likely-to-purchase-a--product-or-not.git)
cd Use-a-ramdom-forest-clasifier-wheather-a-person-is-likely-to-purchase-a--product-or-not
pip install pandas scikit-learn
python main.py
