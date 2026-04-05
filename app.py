import streamlit as st
import pandas as pd
import pickle
import matplotlib.pyplot as plt
import seaborn as sns

# Page config
st.set_page_config(page_title="Student Performance Dashboard", layout="wide")

# Load data
data = pd.read_csv("data/students.csv")

# Load model
model = pickle.load(open("model.pkl", "rb"))

# Title
st.title("🎓 AI Student Performance Dashboard")
st.markdown("Analyze and Predict Student Scores using Machine Learning")

# =======================
# SIDEBAR INPUTS
# =======================
st.sidebar.header("📥 Input Student Details")

gender = st.sidebar.selectbox("Gender", ["male", "female"])
lunch = st.sidebar.selectbox("Lunch", ["standard", "free/reduced"])
test_prep = st.sidebar.selectbox("Test Preparation", ["none", "completed"])

# =======================
# FILTER DATA (Dynamic Graphs)
# =======================
filtered_data = data[data["gender"] == gender]

# =======================
# KPI SECTION
# =======================
col1, col2, col3 = st.columns(3)

col1.metric("Avg Math", round(filtered_data["math score"].mean(), 2))
col2.metric("Avg Reading", round(filtered_data["reading score"].mean(), 2))
col3.metric("Avg Writing", round(filtered_data["writing score"].mean(), 2))

st.markdown("---")

# =======================
# GRAPHS (DYNAMIC)
# =======================
col1, col2 = st.columns(2)

with col1:
    fig, ax = plt.subplots()
    sns.histplot(filtered_data["math score"], bins=15, ax=ax)
    ax.set_title(f"{gender} - Math Score Distribution")
    st.pyplot(fig)

with col2:
    fig, ax = plt.subplots()
    sns.boxplot(x=filtered_data["math score"], ax=ax)
    ax.set_title(f"{gender} - Score Spread")
    st.pyplot(fig)

# =======================
# ML PREDICTION
# =======================
# Load model + columns
model, columns = pickle.load(open("model.pkl", "rb"))

# Create input
input_dict = {
    'gender_male': 1 if gender == "male" else 0,
    'gender_female': 1 if gender == "female" else 0,
    'lunch_standard': 1 if lunch == "standard" else 0,
    'lunch_free/reduced': 1 if lunch == "free/reduced" else 0,
    'test preparation course_none': 1 if test_prep == "none" else 0,
    'test preparation course_completed': 1 if test_prep == "completed" else 0
}

input_data = pd.DataFrame([input_dict])

# Align columns with training data
input_data = input_data.reindex(columns=columns, fill_value=0)

# Predict
prediction = model.predict(input_data)[0]

st.success(f"📊 Predicted Average Score: {prediction:.2f}")

# Insight
if prediction > 75:
    st.info("🌟 Excellent Performance Expected")
elif prediction > 50:
    st.warning("⚡ Average Performance")
else:
    st.error("⚠️ Needs Improvement")
# =======================
# FOOTER
# =======================
st.markdown("---")
st.markdown("👨‍💻 Built by Ritesh Gursal")