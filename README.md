# 🌸 Iris Flower Classification Using Machine Learning

## 📌 Project Overview

The **Iris Flower Classification** project is a Machine Learning-based classification system designed to identify and predict the species of Iris flowers based on their physical measurements.

This project uses the famous Iris dataset, which contains 150 flower samples belonging to three different species. By analyzing four important features of each flower, a Logistic Regression classification model is trained to predict the correct flower species.

The main objective of this project is to understand the complete Machine Learning workflow, including data collection, data preprocessing, exploratory data analysis (EDA), data visualization, model training, prediction, and performance evaluation.

This project demonstrates the practical implementation of supervised Machine Learning using Python and Scikit-learn.

## 🎯 Project Objectives

- Understand the fundamentals of Machine Learning and supervised learning.
- Explore and analyze a real-world dataset.
- Perform Exploratory Data Analysis (EDA).
- Understand relationships between different flower measurements.
- Train a classification model using Logistic Regression.
- Predict the species of Iris flowers using input features.
- Evaluate model performance using accuracy.
- Gain practical experience with Python-based Machine Learning libraries.

## 📊 Dataset Description

The project uses the built-in **Iris Dataset** available in Scikit-learn.

The dataset consists of 150 samples divided equally among three Iris flower species.

### Flower Species

1. Iris Setosa
2. Iris Versicolor
3. Iris Virginica

### Dataset Features

The dataset contains four numerical input features:

| Feature | Description |
|---|---|
| Sepal Length | Length of the sepal in centimeters |
| Sepal Width | Width of the sepal in centimeters |
| Petal Length | Length of the petal in centimeters |
| Petal Width | Width of the petal in centimeters |

**Dataset Information:**
- Total Samples: 150
- Total Features: 4
- Target Classes: 3
- Dataset Type: Multiclass Classification
- Data Source: Scikit-learn Iris Dataset

## 🛠️ Technologies and Libraries Used

The following tools and technologies are used to develop this project:

### Programming Language
- Python – Main programming language used for implementation.

### Python Libraries

- **NumPy:** Used for numerical calculations and array operations.
- **Pandas:** Used for data manipulation and analysis.
- **Matplotlib:** Used for creating graphs and visualizations.
- **Seaborn:** Used for statistical data visualization.
- **Scikit-learn:** Used for dataset loading, splitting, model training, prediction, and evaluation.

### Development Environment
- Jupyter Notebook
- Visual Studio Code
- Git and GitHub

## 🤖 Machine Learning Algorithm

### Logistic Regression

Logistic Regression is a supervised Machine Learning algorithm commonly used for classification problems.

In this project, Logistic Regression is used to classify Iris flowers into three different species based on their sepal and petal measurements.

The algorithm learns patterns from the training dataset and uses those patterns to predict the species of previously unseen flower samples.

Although its name contains the word regression, Logistic Regression is primarily used for classification tasks.

## 🔄 Project Workflow

The project follows these major steps:

### 1. Import Required Libraries
Import all the necessary Python libraries, including NumPy, Pandas, Matplotlib, Seaborn, and Scikit-learn.

### 2. Load the Dataset
Load the Iris dataset using Scikit-learn's built-in dataset functionality.

### 3. Data Exploration
Understand the structure and characteristics of the dataset using:
- `shape`
- `head()`
- `describe()`
- `info()`
- Null value checking

### 4. Exploratory Data Analysis (EDA)
Analyze the dataset to understand the distribution of features and relationships between different flower measurements.

### 5. Data Visualization
Create graphical representations using Matplotlib and Seaborn to understand patterns and differences between flower species.

### 6. Train-Test Split
Divide the dataset into two parts:
- Training Data: 80%
- Testing Data: 20%

The training dataset is used to train the model, while the testing dataset is used to evaluate its performance on unseen samples.

### 7. Model Training
Train the Logistic Regression model using the training dataset.

### 8. Model Prediction
Use the trained model to predict the species of flowers from the testing dataset.

### 9. Model Evaluation
Evaluate the model by comparing predicted values with actual values and calculating classification accuracy.

## 📈 Model Performance

The Logistic Regression model achieved the following result:

| Evaluation Metric | Result |
|---|---|
| Algorithm | Logistic Regression |
| Dataset | Iris Dataset |
| Total Samples | 150 |
| Training Data | 80% |
| Testing Data | 20% |
| Model Accuracy | **96.67%** |

The model achieved an accuracy of 96.67%, demonstrating its ability to classify Iris flower species effectively on the test dataset.

## 📂 Project Structure

```text
Iris-Flower-Classification/
│
├── day01_iris.ipynb
│
├── README.md
│
└── requirements.txt
```

**File Description:**

- `day01_iris.ipynb` – Jupyter Notebook containing the complete implementation of the Iris Flower Classification project.
- `README.md` – Documentation describing the project, technologies, workflow, and results.
- `requirements.txt` – List of Python libraries required to execute the project.

## ⚙️ Installation and Setup

Follow these steps to run the project on your local machine.

### Step 1: Clone the Repository

```bash
git clone https://github.com/OmPrakashKumar18/veridantai-aiml-internship.git
```

### Step 2: Navigate to the Project Directory

```bash
cd veridantai-aiml-internship
```

### Step 3: Install Required Libraries

```bash
pip install -r requirements.txt
```

### Step 4: Launch Jupyter Notebook

```bash
jupyter notebook
```

### Step 5: Open the Notebook

Open `day01_iris.ipynb` and execute all cells sequentially.

Alternatively, open the notebook in Visual Studio Code with the Jupyter extension installed.

## 📦 Requirements

The project requires the following Python libraries:

```text
numpy
pandas
matplotlib
seaborn
scikit-learn
jupyter
```

## 💡 Key Learnings

Through this project, I gained practical experience in:

- Understanding supervised Machine Learning.
- Working with real-world datasets.
- Data exploration and preprocessing.
- Creating meaningful data visualizations.
- Splitting datasets into training and testing sets.
- Implementing Logistic Regression.
- Making predictions using a trained model.
- Evaluating classification model accuracy.
- Working with Python libraries used in Data Science and Machine Learning.

## 🚀 Future Improvements

This project can be extended in several ways:

- Implement additional classification algorithms such as Decision Tree, K-Nearest Neighbors, Random Forest, and Support Vector Machine.
- Compare the performance of different Machine Learning algorithms.
- Generate a confusion matrix and classification report.
- Perform hyperparameter tuning to improve model performance.
- Develop an interactive web application using Streamlit.
- Allow users to enter flower measurements and obtain real-time species predictions.

## 👨‍💻 Author

**Om Prakash Kumar**

Machine Learning | Python | Data Science

This project was developed as part of my AI/ML Internship learning journey at VeridantAI.

## ⭐ Acknowledgement

I would like to acknowledge Scikit-learn for providing the Iris dataset and the open-source Python community for developing the libraries that made this project possible.


# 🚢 DAY 02 — Titanic Survival Prediction | Data Cleaning, EDA & Machine Learning

### 📌 Project Overview

As part of my AI/ML Internship at **Veridant AI Solution Private Limited**, I worked on the Titanic Survival Prediction project to gain practical experience in the complete Machine Learning workflow.

The primary objective of this project was to analyze passenger information, handle missing data, discover meaningful patterns through Exploratory Data Analysis (EDA), and develop classification models to predict passenger survival.

This project demonstrates practical implementation of data preprocessing, statistical analysis, data visualization, feature engineering, model training, and performance evaluation using Python and Scikit-learn.

---

## 🎯 Project Objectives

- Understand and explore a real-world structured dataset.
- Identify and handle missing values using appropriate statistical techniques.
- Apply categorical feature encoding for machine learning.
- Perform Exploratory Data Analysis to identify survival patterns.
- Build and compare multiple classification algorithms.
- Evaluate model performance using accuracy, cross-validation, and confusion matrix.

---

## 📊 Dataset Description

| Attribute | Details |
|---|---|
| Dataset | Titanic Dataset |
| Data Source | Seaborn Library |
| Total Records | 891 Passengers |
| Original Features | 15 Columns |
| Target Variable | `survived` |
| Problem Type | Binary Classification |

**Target Variable:**
- `0` → Passenger did not survive.
- `1` → Passenger survived.

The dataset contains passenger-related information, including age, gender, passenger class, ticket fare, family details, and embarkation location.

---

## 🧹 1. Data Cleaning & Preprocessing

Data cleaning was performed to improve data quality and prepare the dataset for machine learning.

### 🔍 Missing Value Analysis

Initially, missing values were identified across all dataset columns using Pandas.

The following preprocessing decisions were implemented:

| Feature | Missing Values | Treatment | Reason |
|---|---:|---|---|
| Age | 177 | Median Imputation | Median is less sensitive to extreme values than the mean. |
| Embarked | 2 | Mode Imputation | Mode represents the most frequently occurring category. |
| Deck | 688 | Dropped | A very large proportion of values were missing, making reliable imputation difficult. |
| Embark Town | 2 | Dropped | Redundant with the `embarked` feature, which already represents embarkation information. |

**Result:** All missing values in the retained dataset were successfully handled.

### ⚙️ Categorical Feature Encoding

Machine learning algorithms require numerical input, so categorical features were converted into numerical representations.

Techniques used:
- One-Hot Encoding
- `pandas.get_dummies()`
- Scikit-learn `OneHotEncoder`

Categorical features such as `sex` and `embarked` were encoded for model training.

### 🛠️ Feature Preparation

The selected input features included:
- Passenger Class
- Gender
- Age
- Number of Siblings/Spouses
- Number of Parents/Children
- Ticket Fare
- Embarkation Port

The target variable was `survived`.

Data preprocessing was integrated into Scikit-learn Pipelines to ensure consistent transformations during training and cross-validation.

---

## 📈 2. Exploratory Data Analysis (EDA)

Exploratory Data Analysis was performed to understand the relationship between passenger characteristics and survival outcomes.

Four visualizations were created using Matplotlib and Seaborn.

### 📊 Visualization 1: Survival by Gender

Analyzed survival distribution among male and female passengers.

**Key Finding:**
- Female survival rate: **74.20%**
- Male survival rate: **18.89%**

This indicates a substantial difference in survival rates between female and male passengers.

### 📊 Visualization 2: Survival by Passenger Class

Examined survival rates across First, Second, and Third passenger classes.

**Key Findings:**
- First Class: **62.96%**
- Second Class: **47.28%**
- Third Class: **24.24%**

First-class passengers had the highest survival rate, while third-class passengers had the lowest.

### 📊 Visualization 3: Age Distribution

Analyzed the distribution of passenger ages using a histogram with a KDE curve.

**Key Finding:**

The average passenger age was approximately **29.36 years**, providing an overview of the age distribution within the dataset.

### 📊 Visualization 4: Fare vs Survival

Used a box plot to compare ticket fares between passengers who survived and those who did not.

**Key Findings:**
- Average fare of survivors: **48.40**
- Average fare of non-survivors: **22.12**

Passengers who survived had a higher average ticket fare.

### 💡 Key EDA Insights

1. Gender was strongly associated with survival outcomes, with female passengers having a considerably higher survival rate.
2. Passenger class played an important role in survival patterns, with first-class passengers showing the highest survival rate.
3. The average age of passengers was approximately 29.36 years.
4. Passengers who survived had a higher average ticket fare compared to non-survivors.
5. Gender, passenger class, and ticket fare showed meaningful associations with passenger survival.

---

## 🤖 3. Machine Learning Model Development

After completing data preprocessing and EDA, two classification algorithms were implemented to predict passenger survival.

### Models Implemented

**1. Logistic Regression**

- Used as a baseline classification algorithm.
- Applied feature scaling to numerical variables.
- Used One-Hot Encoding for categorical variables.
- Trained using Scikit-learn Pipeline.

**2. Decision Tree Classifier**

- Implemented a tree-based classification algorithm.
- Used a maximum tree depth of 5.
- Applied categorical encoding through a preprocessing pipeline.
- Evaluated its ability to classify passenger survival.

### 🔀 Train-Test Split

The dataset was divided into training and testing subsets.

| Parameter | Value |
|---|---|
| Training Data | 80% |
| Testing Data | 20% |
| Random State | 42 |
| Stratification | Enabled |

Stratified sampling was used to maintain the distribution of survival classes in both datasets.

---

### MOdel Performance Comparison

| Model| CV Mean | CV Std | Test Accuracy | Precision | Recall | F1 Score | ROC-AUC |
|---|---:|---:|---:|---:|---:|---:|---:|
| Logistic Regression | 79.49% | 1.92% | 80.45% | 78.33% | 68.12% | 72.87% | 85.07%  |
| Tuned Decision Tree | 82.31% | 1.51% | 77.09% | 75.00% | 60.87% | 67.20% | 80.23%  | 
| Tuned Random Forest | 82.59% | 2.68% | 81.01% | 80.70% | 66.67% | 73.02% | 83.23%  |

### 🔍 Model Evaluation

- Logistic Regression achieved **80.45% test accuracy**.
- Decision Tree achieved **76.54% test accuracy**.
- Decision Tree achieved a higher mean cross-validation accuracy of **81.03%**.
- Logistic Regression achieved a mean cross-validation accuracy of **78.68%**.

**Observation:** Logistic Regression performed better on the selected test split, whereas Decision Tree demonstrated higher average accuracy across the five cross-validation folds.

This comparison helped me understand why evaluating a machine learning model using multiple performance metrics is important.

---

## 🎯 5. Confusion Matrix Analysis

Based on the 5-Fold Cross-Validation results, Decision Tree was selected as the final model for Day 2 because it achieved a higher mean CV accuracy of 81.03%, compared to 78.68% for Logistic Regression.

### Decision Tree Confusion Matrix

```text
[[97 13]
 [29 40]]
```

| Metric | Value |
|---|---:|
| True Negatives (TN) | 97 |
| False Positives (FP) | 13 |
| False Negatives (FN) | 29 |
| True Positives (TP) | 40 |

### Interpretation

- The model correctly predicted 97 passengers who did not survive.
- It correctly identified 40 passengers who survived.
- It incorrectly predicted 13 non-survivors as survivors.
- It failed to identify 29 actual survivors.

The Decision Tree achieved 76.54% test accuracy and 81.03% mean cross-validation accuracy. Therefore, it was selected based on its stronger cross-validation performance.

---

## 🧰 6. Technologies & Libraries Used

| Technology | Purpose |
|---|---|
| Python | Programming Language |
| Pandas | Data Manipulation and Analysis |
| NumPy | Numerical Operations |
| Matplotlib | Data Visualization |
| Seaborn | Statistical Visualization |
| Scikit-learn | Machine Learning and Model Evaluation |
| Jupyter Notebook | Interactive Development Environment |
| Git & GitHub | Version Control and Project Management |

---

## 🧠 7. Key Technical Skills Demonstrated

Through this project, I gained hands-on experience with:

- Data Loading and Exploration
- Missing Value Detection and Treatment
- Median and Mode Imputation
- Categorical Feature Encoding
- Feature Selection
- Exploratory Data Analysis
- Statistical Interpretation
- Data Visualization
- Logistic Regression
- Decision Tree Classification
- Train-Test Splitting
- Machine Learning Pipelines
- 5-Fold Cross-Validation
- Confusion Matrix Analysis
- Classification Report
- Model Performance Comparison
- Git and GitHub Version Control

---

## 📁 8. Project Structure

```text
veridantai-aiml-internship/
│
├── day01_iris.ipynb
├── day02_titanic.ipynb
├── day03_titanic_tuning.ipynb
│
├── titanic_model.joblib
├── requirements.txt
├── README.md
└── .gitignore
```

---

## 🏁 9. Final Conclusion

The Titanic Survival Prediction project provided practical exposure to the end-to-end Machine Learning workflow.

Starting from raw dataset exploration and missing value treatment, I performed data preprocessing, conducted Exploratory Data Analysis, developed two classification models, and evaluated their performance using test accuracy, 5-fold cross-validation, confusion matrix, and classification report.

Comparing Logistic Regression and Decision Tree helped me understand the importance of model selection and performance evaluation.

This project strengthened my understanding of Python-based data analysis and fundamental Machine Learning concepts while providing a practical foundation for working on real-world AI/ML problems.

**Project Status: ✅ Completed**

**Internship:** AI/ML Internship – Veridant AI Solution Private Limited


# 🚢 Day 3 – Titanic Survival Prediction
### Feature Engineering | Random Forest | Hyperparameter Optimization

---

## 🎯 Project Overview

As part of my AI/ML Internship, Day 3 focused on developing and optimizing a Machine Learning classification pipeline using the Titanic Survival Prediction dataset.

The objective was to improve predictive performance through feature engineering, structured data preprocessing, model comparison, and hyperparameter tuning.

The project involved implementing multiple classification algorithms, evaluating their performance using cross-validation, and selecting the most suitable model based on comprehensive evaluation metrics.

---

## 🛠️ Technology Stack

- **Programming Language:** Python
- **Libraries:** Pandas, NumPy, Matplotlib, Seaborn
- **Machine Learning:** Scikit-learn
- **Model Optimization:** GridSearchCV
- **Model Persistence:** Joblib
- **Development Environment:** Jupyter Notebook

---

## ⚙️ Machine Learning Workflow

```mermaid
flowchart TD
    A["Titanic Dataset"] --> B["Data Preprocessing"]
    B --> C["Feature Engineering"]
    C --> D["Pipeline & ColumnTransformer"]
    D --> E["Model Training"]
    E --> F["5-Fold Stratified Cross Validation"]
    F --> G["GridSearchCV Optimization"]
    G --> H["Model Evaluation"]
    H --> I["Final Random Forest Model"]
    I --> J["Model Saving & Prediction"]
```

---

## 🔍 1. Feature Engineering

Created three additional features to improve the predictive capabilities of the models.

| Engineered Feature | Description |
|---|---|
| `family_size` | Total number of family members travelling together, including the passenger. |
| `is_alone` | Identifies whether a passenger was travelling alone. |
| `fare_per_person` | Calculates the individual fare based on family size. |

These features provide additional information about passenger demographics and travelling patterns.

---

## 🧹 2. Data Preprocessing & Pipeline Development

Implemented a structured preprocessing workflow using Scikit-learn.

**Key Implementations:**
- Handled missing numerical values using Median Imputation.
- Handled missing categorical values using Most Frequent Imputation.
- Applied StandardScaler for numerical features.
- Used OneHotEncoder for categorical variables.
- Combined preprocessing steps using Pipeline and ColumnTransformer.

**Important:** Integrated preprocessing within the cross-validation pipeline to prevent data leakage between training and validation folds.

---

## 🤖 3. Model Development & Comparison

Implemented and compared three Machine Learning classification algorithms:

1. Logistic Regression
2. Decision Tree Classifier
3. Random Forest Classifier

Used **5-Fold Stratified Cross-Validation** to evaluate model performance and measure consistency across validation folds.

---

## 🎛️ 4. Hyperparameter Optimization – GridSearchCV

Applied GridSearchCV to optimize Decision Tree and Random Forest models.

### 🌳 Random Forest – Best Parameters

| Parameter | Best Value |
|---|---:|
| n_estimators | 200 |
| max_depth | 10 |
| min_samples_split | 2 |
| min_samples_leaf | 2 |

**Best Cross-Validation Accuracy: 82.59%**

### 🌱 Decision Tree – Best Parameters

| Parameter | Best Value |
|---|---:|
| max_depth | 5 |

**Best Cross-Validation Accuracy: 82.31%**

---

## 📊 5. Model Performance Comparison

Evaluated the models using multiple performance metrics to understand their predictive effectiveness.

| Model | CV Mean | CV Std | Test Accuracy | F1 Score | ROC-AUC |
|---|---:|---:|---:|---:|---:|
| Logistic Regression | 79.49% | 1.92% | 80.45% | 72.87% | **85.07%** |
| Tuned Decision Tree | 82.31% | **1.51%** | 77.09% | 67.20% | 80.23% |
| Tuned Random Forest | **82.59%** | 2.68% | **81.01%** | **73.02%** | 83.23% |

### 📈 Evaluation Metrics

- **Accuracy:** Measures the overall percentage of correct predictions.
- **Precision:** Measures how many predicted survivors actually survived.
- **Recall:** Measures how many actual survivors were correctly identified.
- **F1 Score:** Balances precision and recall.
- **ROC-AUC:** Measures the model's ability to distinguish between survival classes.

---

## 🏆 6. Final Model Selection

Selected **Tuned Random Forest Classifier** as the final model based on its overall performance.

### Key Performance Highlights

- 🥇 **82.59%** Cross-Validation Accuracy
- 🎯 **81.01%** Test Accuracy
- 📊 **73.02%** F1 Score

Although Logistic Regression achieved a higher ROC-AUC of 85.07%, Tuned Random Forest demonstrated the strongest overall balance across cross-validation accuracy, test accuracy, and F1 score.

---

## 🔬 7. Feature Importance & Model Interpretability

### Top 10 Feature Importance

The following table shows the top 10 features contributing to the Tuned Random Forest model's predictions.

| Rank | Feature | Importance |
|---:|---|---:|
| 1 | Sex (Female) | 0.187823 |
| 2 | Sex (Male) | 0.174756 |
| 3 | Fare per Person | 0.157631 |
| 4 | Fare | 0.140724 |
| 5 | Age | 0.132174 |
| 6 | Passenger Class (Pclass) | 0.072478 |
| 7 | Family Size | 0.042613 |
| 8 | SibSp | 0.021528 |
| 9 | Parch | 0.020948 |
| 10 | Embarked (S) | 0.017870 |

### Key Observations

- Gender was the most influential factor, with female and male categories having the highest feature importance.
- Fare per Person, Fare, and Age also played important roles in survival predictions.
- Passenger Class and Family Size contributed to the model's predictions, while SibSp, Parch, and Embarked (S) had comparatively lower importance.

---

## 📉 8. ROC Curve Analysis

Compared the classification performance of all three models using ROC curves.

| Model | ROC-AUC |
|---|---:|
| Logistic Regression | 0.8507 |
| Tuned Random Forest | 0.8323 |
| Tuned Decision Tree | 0.8023 |

Logistic Regression achieved the highest ROC-AUC, while Tuned Random Forest achieved the highest cross-validation accuracy and test accuracy.

---

## 💾 9. Model Saving & Prediction Function

- Saved the trained Random Forest pipeline using Joblib.
- Model filename: `titanic_model.joblib`
- Developed a reusable `predict_passenger()` function.
- Generated survival predictions and probability scores for individual passenger records.

### 🧪 Sample Prediction Results

| Passenger | Predicted Survival Probability | Prediction |
|---|---:|---|
| Passenger 1 | 97.13% | Likely to Survive |
| Passenger 2 | 16.95% | Likely to Not Survive |

---

## 📚 10. Key Learning Outcomes

Through this task, I gained practical experience in:

- Feature Engineering and Data Transformation.
- Building leakage-safe Machine Learning Pipelines.
- Stratified Cross-Validation.
- Hyperparameter Optimization using GridSearchCV.
- Classification Model Evaluation.
- Model Interpretability using Feature Importance.
- ROC Curve Analysis.
- Saving and Reusing Trained ML Pipelines.

---

## Day 3 – Daily Standup Update

**Completed Today:**
- Implemented feature engineering and preprocessing using Pipeline and ColumnTransformer.
- Compared Logistic Regression, Decision Tree, and Random Forest using 5-Fold Cross Validation.
- Performed hyperparameter tuning using GridSearchCV.
- Evaluated models using Accuracy, Precision, Recall, F1 Score, and ROC-AUC.
- Analyzed Top 10 Feature Importances.
- Saved the final Random Forest pipeline using Joblib.
- Tested survival predictions on two passengers.

**Final Model:** Tuned Random Forest

**CV Mean Accuracy:** 82.59%

**Test Accuracy:** 81.01%

**Status:** Day 3 tasks completed; final documentation and repository verification in progress.

## 📂 Project Deliverables

| Deliverable | File |
|---|---|
| Day 3 Jupyter Notebook | `day03_titanic_tuning.ipynb` |
| Trained ML Pipeline | `titanic_model.joblib` |

### 🔗 Project Notebook

[View Day 3 – Titanic Survival Prediction](day03_titanic_tuning.ipynb)

---

**Internship Project:** Veridant AI Solution Private Limited  
**Task:** Day 3 – Feature Engineering, Random Forest & Hyperparameter Tuning