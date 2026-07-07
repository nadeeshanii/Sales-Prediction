# 📊 Sales Prediction using Machine Learning

## 📌 Project Overview

This project is a beginner-friendly Machine Learning application that predicts sales based on advertising budgets. It uses the **Linear Regression** algorithm to learn the relationship between advertising spending and sales from historical data.

The application also includes a simple **Streamlit** web interface where users can enter advertising budgets and receive a predicted sales value.

---

## 🎯 Objective

To predict expected sales using advertising budgets for:

* 📺 TV Advertising
* 📻 Radio Advertising
* 📰 Newspaper Advertising

---

## 🛠️ Technologies Used

* Python
* Pandas
* NumPy
* Scikit-learn
* Streamlit
* Joblib

---

## 📂 Project Structure

```text
SalesPrediction/
│
├── data/
│   └── advertising.csv
│
├── models/
│   └── sales_model.pkl
│
├── train_model.py
├── app.py
├── requirements.txt
├── README.md
└── .gitignore
```

---

## 📊 Dataset

The project uses the **Advertising** dataset, which contains historical advertising spending and corresponding sales values.

### Features (Input)

* TV Advertising Budget
* Radio Advertising Budget
* Newspaper Advertising Budget

### Target (Output)

* Sales

---

## 🤖 Machine Learning Model

This project uses the **Linear Regression** algorithm.

The model:

1. Loads the advertising dataset.
2. Splits the data into training and testing sets.
3. Trains a Linear Regression model.
4. Evaluates the model's performance.
5. Saves the trained model for future predictions.

---

## 🚀 How to Run the Project

### 1. Create and activate a virtual environment

```bash
python -m venv venv
```

Windows:

```bash
.\venv\Scripts\activate
```

---

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

---

### 3. Train the Machine Learning model

```bash
python train_model.py
```

This creates:

```text
models/sales_model.pkl
```

---

### 4. Run the Streamlit application

```bash
streamlit run app.py
```

Open your browser and visit:

```text
http://localhost:8501
```

---

## 💡 How It Works

1. The user enters advertising budgets for TV, Radio, and Newspaper.
2. The trained Machine Learning model processes the inputs.
3. The model predicts the expected sales based on patterns learned from historical data.
4. The predicted sales value is displayed in the web application.

---

## 📈 Future Improvements

* Add interactive charts and visualizations.
* Compare multiple Machine Learning algorithms.
* Upload CSV files for batch predictions.
* Deploy the application online.
* Improve the user interface with additional styling.

---

## 👩‍💻 Author

**Nadeeshani Wijebandara**

Machine Learning Beginner Project
