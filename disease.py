import streamlit as st
import pickle
import numpy as np
import os

# Get the absolute path of the directory where the script is located
script_dir = os.path.dirname(os.path.abspath(__file__))
model_path = os.path.join(script_dir, 'knn_model.pkl')
scaler_path = os.path.join(script_dir, 'scaler.pkl')

# Set up page configuration
st.set_page_config(page_title="Disease Prediction App", layout="centered")

st.title("🩺 Disease Prediction Dashboard")
st.write("Enter the patient's metrics below to check the risk status.")


# 1. Load the trained components safely
@st.cache_resource
def load_model_and_scaler():
    with open(model_path, 'rb') as model_file:
        model = pickle.load(model_file)
    with open(scaler_path, 'rb') as scaler_file:
        scaler = pickle.load(scaler_file)
    return model, scaler

try:
    model, scaler = load_model_and_scaler()
except FileNotFoundError:
    st.error("Error: 'knn_model.pkl' or 'scaler.pkl' not found. Please make sure they are in the same directory as this script.")
    st.stop()


# 2. Build the User Interface Layout (Organized into 2 columns)
col1, col2 = st.columns(2)

with col1:
    age = st.number_input("Age", min_value=1, max_value=120, value=45)
    bmi = st.number_input("BMI (Body Mass Index)", min_value=10.0, max_value=60.0, value=25.0, step=0.1)
    blood_pressure = st.number_input("Blood Pressure (systolic)", min_value=50, max_value=250, value=120)
    glucose_level = st.number_input("Glucose Level", min_value=50, max_value=400, value=100)
    cholesterol = st.number_input("Cholesterol Level", min_value=100, max_value=500, value=200)

with col2:
    heart_rate = st.number_input("Heart Rate", min_value=40, max_value=200, value=75)
    physical_activity = st.number_input("Physical Activity (hours/week)", min_value=0.0, max_value=24.0, value=3.0, step=0.1)
    
    st.markdown("##### Lifestyle & History Factors")
    smoking = st.selectbox("Do you smoke?", options=[("No", 0), ("Yes", 1)], format_func=lambda x: x[0])[1]
    alcohol = st.selectbox("Do you consume alcohol regularly?", options=[("No", 0), ("Yes", 1)], format_func=lambda x: x[0])[1]
    family_history = st.selectbox("Family History of the Disease?", options=[("No", 0), ("Yes", 1)], format_func=lambda x: x[0])[1]

st.divider()

# 3. Handle Prediction Action
if st.button("Predict Status", type="primary", use_container_width=True):
    # Construct the input array strictly keeping the order of your 10 training features
    features = np.array([[
        age, bmi, blood_pressure, glucose_level, cholesterol, 
        heart_rate, smoking, alcohol, physical_activity, family_history
    ]])
    
    # Preprocess the features exactly like the training phase to avoid data leakage/skew
    scaled_features = scaler.transform(features)
    
    # Generate prediction
    prediction = model.predict(scaled_features)
    
    # Display distinct, structured visual results
    st.subheader("Analysis Verdict:")
    if prediction[0] == 1:
        st.error("🚨 High Risk: The model indicates a high probability of the presence of the disease. Please consult a medical professional.")
    else:
        st.success("✅ Normal/Low Risk: The model suggests a low likelihood of the disease based on these metrics.")