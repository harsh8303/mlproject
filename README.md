<p align="center">
  <img src="images/banner.png" alt="Student Stress Level Predictor Banner" width="100%">
</p>

<h1 align="center"> Student Stress Level Predictor</h1>

<p align="center">
An End-to-End Machine Learning Classification Project for Predicting Student Stress Levels
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10-blue?logo=python">
  <img src="https://img.shields.io/badge/Framework-Flask-black?logo=flask">
  <img src="https://img.shields.io/badge/Model-AdaBoost-success">
  <img src="https://img.shields.io/badge/Machine%20Learning-Classification-orange">
</p>

---

#  Project Overview

The **Student Stress Level Predictor** is an end-to-end Machine Learning project that predicts whether a student's stress level is **Low**, **Medium**, or **High** using academic and lifestyle-related features.

The project demonstrates a complete Machine Learning workflow, including **data preprocessing**, **feature engineering**, **model training**, **model evaluation**, and **deployment** using a Flask web application.

---

#  Features

- End-to-End Machine Learning Pipeline
- Data Cleaning & Preprocessing
- Feature Engineering
- AdaBoost Classification Model
- Flask-based Web Application
- Interactive User Interface for Predictions

---

#  Machine Learning Model

### Algorithm Used

- **AdaBoost Classifier**

###  Model Performance

| Metric | Training | Testing |
|---------|----------|----------|
| Accuracy | **85.88%** | **82.00%** |
| Precision | **86.85%** | **82.40%** |
| Recall | **85.88%** | **82.00%** |
| F1 Score | **85.08%** | **80.54%** |

---

#  Features Used

- Sleep Hours
- Study Hours
- Screen Time
- Attendance
- Physical Activity
- Caffeine Intake
- Social Interaction
- Previous Exam Score
- Mood Level

---

#  Tech Stack

- Python
- Scikit-learn
- Flask
- Pandas
- NumPy
- Matplotlib

---

# 📂 Project Structure

```text
student-stress-prediction/
│
├── images/
│   ├── banner.png
│   ├── home.png
│   ├── prediction.png
│   └── result.png
│
├── templates/
├── app.py
├── regmodel.pkl
├── requirements.txt
├── student-stress-pred.ipynb
├── student_stress_1000_clean copy.csv
└── README.md
```

---

# Application Preview

## Home Page

<p align="center">
  <img src="images/home.png" width="90%" alt="Home Page">
</p>

---

##  Prediction Page

<p align="center">
  <img src="images/prediction.png" width="90%" alt="Prediction Page">
</p>

---

##  Prediction Result

<p align="center">
  <img src="images/result.png" width="90%" alt="Prediction Result">
</p>

---

# ⚙️ Installation

### Clone the repository

```bash
git clone https://github.com/harsh8303/student-stress-prediction.git
```

### Move to the project directory

```bash
cd student-stress-prediction
```

### Install dependencies

```bash
pip install -r requirements.txt
```

### Run the Flask application

```bash
python app.py
```

### Open your browser

```text
http://127.0.0.1:5000
```

---

#  Future Improvements

- Improve prediction accuracy using advanced ensemble models.
- Perform hyperparameter optimization.
- Deploy the application on Render or Railway.
- Add Explainable AI using SHAP or LIME.
- Train on larger real-world student datasets.

---

#  Author

**Harshit Sahu**

- **GitHub:** https://github.com/harsh8303
- **LinkedIn:** https://www.linkedin.com/in/harshit-sahu-67119530a/

---

##  Support

If you found this project useful, consider giving it a  on GitHub.
