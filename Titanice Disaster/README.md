# 🚢 Titanic Survival Prediction (Machine Learning Project)

## 📌 Project Overview

This project focuses on predicting passenger survival from the famous
Titanic dataset using **Logistic Regression**. It demonstrates basic
data preprocessing, feature engineering, and model evaluation in Python.

------------------------------------------------------------------------

## 📊 Dataset

The dataset used is the Titanic dataset (`train.csv`), which contains
information about passengers such as:

-   Passenger Class (`Pclass`)
-   Age
-   Sex
-   Number of Siblings/Spouses (`SibSp`)
-   Number of Parents/Children (`Parch`)
-   Fare
-   Survival (`Survived`) → **Target Variable**

------------------------------------------------------------------------

## ⚙️ Technologies Used

-   Python 🐍
-   Pandas
-   NumPy
-   Seaborn
-   Matplotlib
-   Scikit-learn

------------------------------------------------------------------------

## 🧹 Data Preprocessing

Steps performed:

-   Dropped unnecessary columns:

    -   `PassengerId`, `Name`, `Ticket`, `Embarked`, `Cabin`

-   Converted categorical variable:

    -   `Sex` → Dummy variable (`male`)

-   Handled missing values:

    -   Filled missing `Age` values with mean

-   Checked for null values and data types

------------------------------------------------------------------------

## 🧠 Model Used

-   **Logistic Regression**

### Features (X):

-   `Pclass`
-   `Age`
-   `SibSp`
-   `Parch`
-   `Fare`
-   `male`

### Target (Y):

-   `Survived`

------------------------------------------------------------------------

## 🔀 Train-Test Split

-   80% Training Data
-   20% Testing Data
-   Random State: 42

------------------------------------------------------------------------

## 📈 Model Evaluation

### Accuracy

The model achieved a good accuracy score using:

``` python
accuracy_score(y_test, y_pred)
```

### Confusion Matrix

The confusion matrix shows:

-   ✅ Correct Predictions:

    -   92 non-survivors correctly identified
    -   53 survivors correctly identified

-   ❌ Misclassifications:

    -   13 non-survivors predicted as survivors
    -   21 survivors predicted as non-survivors

📌 **Conclusion:** The model performs well and provides a reasonable
prediction of survival outcomes.

------------------------------------------------------------------------

## 📊 Visualization

-   Boxplot for detecting outliers
-   Confusion matrix heatmap using Seaborn

------------------------------------------------------------------------

## 🚀 How to Run the Project

1.  Clone the repository:

``` bash
git clone <your-repo-link>
```

2.  Navigate to the project folder:

``` bash
cd <your-folder>
```

3.  Install dependencies:

``` bash
pip install pandas numpy matplotlib seaborn scikit-learn
```

4.  Run the notebook:

``` bash
jupyter notebook
```

------------------------------------------------------------------------

## 📌 Notes

-   This project is for **learning purposes only**
-   Dataset used is not cleaned extensively for production-level
    modeling

------------------------------------------------------------------------

## 👨‍💻 Author

**Jerick Comedia**

------------------------------------------------------------------------

## ⭐ Acknowledgment

Inspired by the classic Titanic dataset used in many beginner machine
learning projects.

------------------------------------------------------------------------
