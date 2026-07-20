# 🩺 Disease Prediction Dashboard

A user-friendly web application built with Streamlit that predicts the likelihood of a disease based on key health metrics. This tool uses a pre-trained K-Nearest Neighbors (KNN) model to provide a quick risk assessment.


[Streamlit](https://diseasepredictiondashboard.streamlit.app/)

---

## 🚀 Features

- **Interactive UI**: Clean and simple interface for entering patient data.
- **Real-time Prediction**: Instantly get a risk assessment after entering the metrics.
- **Clear Results**: The verdict is displayed in an easy-to-understand, color-coded format (Green for Low Risk, Red for High Risk).
- **Powered by Scikit-learn**: Utilizes a trained KNN model for classification.

---

## ⚙️ How It Works

The application operates in a straightforward manner:
1.  **Data Input**: The user enters values for 10 specific health and lifestyle metrics.
2.  **Data Preprocessing**: The input values are collected and formatted into a NumPy array. This array is then scaled using a pre-trained `StandardScaler` (`scaler.pkl`) to match the format of the data used to train the model.
3.  **Prediction**: The scaled data is passed to the pre-trained KNN model (`knn_model.pkl`).
4.  **Output**: The model predicts a binary outcome (0 for Low Risk, 1 for High Risk), and a corresponding message is displayed to the user.

---

## 📋 Input Features

The model requires the following 10 features for its prediction:

1.  **Age**: In years.
2.  **BMI**: Body Mass Index.
3.  **Blood Pressure**: Systolic value.
4.  **Glucose Level**: Blood glucose concentration.
5.  **Cholesterol Level**: Blood cholesterol concentration.
6.  **Heart Rate**: Beats per minute.
7.  **Physical Activity**: Hours per week.
8.  **Smoking**: Binary input (Yes/No).
9.  **Alcohol Consumption**: Binary input (Yes/No).
10. **Family History**: Binary input for a family history of the disease (Yes/No).

---

## 🛠️ Setup and Installation

To run this application on your local machine, follow these steps.

### Prerequisites
- Python 3.8+

### 1. Clone the Repository
```bash
git clone <your-repository-url>
cd <repository-folder>
```

### 2. Create a Virtual Environment (Recommended)
```bash
python -m venv venv
source venv/bin/activate  # On Windows, use `venv\Scripts\activate`
```

### 3. Install Dependencies
Create a `requirements.txt` file with the following content:
```txt
streamlit
scikit-learn
numpy
```
Then, install the packages:
```bash
pip install -r requirements.txt
```

### 4. Run the Application
Ensure that `disease.py`, `knn_model.pkl`, and `scaler.pkl` are all in the same directory. Then, run the following command:
```bash
streamlit run disease.py
```
The application will open in a new tab in your default web browser.
