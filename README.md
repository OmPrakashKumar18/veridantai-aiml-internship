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
git clone https://github.com/your-username/your-repository.git
```

### Step 2: Navigate to the Project Directory

```bash
cd Iris-Flower-Classification
```

### Step 3: Install Required Libraries

```bash
pip install numpy pandas matplotlib seaborn scikit-learn jupyter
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
