# 🎓 AI Student Performance Analysis & Prediction

An end-to-end Data Science project that analyzes student performance and predicts academic outcomes using Machine Learning, with an interactive Streamlit dashboard.

---

## 📌 Project Overview
This project focuses on analyzing student performance based on factors like gender, lunch type, and test preparation course. It also predicts the average student score using a Machine Learning model.

The goal is to understand how different factors impact student performance and provide data-driven insights.

---

## 🎯 Features
- 📊 Exploratory Data Analysis (EDA)
- 📈 Interactive visualizations
- 🤖 Machine Learning prediction (Random Forest)
- 🎛️ Dynamic dashboard with user inputs
- 📉 KPI metrics (average scores)
- 💡 Performance insights (Excellent / Average / Needs Improvement)

---

## 🧠 What I Have Done
- Collected and used a structured student dataset  
- Performed data cleaning and preprocessing  
- Created a new feature: **average score**  
- Applied one-hot encoding for categorical variables  
- Built and trained a **Random Forest Regression model**  
- Solved feature mismatch issues during deployment  
- Developed a dynamic dashboard using Streamlit  
- Implemented real-time prediction with user inputs  

---

## ⚙️ How It Works

### 🔹 Input Features
- Gender  
- Lunch Type  
- Test Preparation Course  

### 🔹 Output
- Predicted Average Score  

The model learns patterns from historical student data. When a user inputs new values, the system predicts performance based on learned relationships.

---

## 📊 Output
- Predicted student score  
- Dynamic graphs (filtered by gender)  
- KPI metrics (average scores)  
- Performance insights  
- Interactive dashboard  

---

## 🛠️ Tech Stack
- Python  
- Pandas, NumPy  
- Scikit-learn  
- Matplotlib, Seaborn  
- Streamlit  

---

## 📂 Project Structure
```
student-performance-analysis/
│── data/
│ └── students.csv
│── app.py
│── model.py
│── model.pkl
│── requirements.txt
│── README.md
│── .gitignore
```
---

## ⚙️ Installation & Setup

### 1️⃣ Clone Repository
```bash
git clone https://github.com/your-username/student-performance-analysis.git
cd student-performance-analysis
```
2️⃣ Install Dependencies
```
pip install -r requirements.txt
```
3️⃣ Train Model
```
python model.py
```
4️⃣ Run Application
```
streamlit run app.py
```
