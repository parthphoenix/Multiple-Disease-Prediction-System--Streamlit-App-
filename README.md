Multiple Disease Prediction System (Streamlit App)

This project is an interactive Machine Learning–powered health screening tool built using Streamlit.
It enables users to input basic medical attributes and receive predictions for:

Diabetes

Heart Disease

Parkinson’s Disease

The application integrates three pre-trained ML models and provides a clean, user-friendly interface for rapid, on-device health assessments.

Project Summary

This Streamlit application combines multiple disease-specific classification models into a single unified interface.
Each model is loaded dynamically from a dedicated models/ directory, and the app validates user inputs before using the models for prediction.

The system includes:

A sidebar-based navigation menu

Three dedicated prediction modules

Structured numeric input handling

Exception-safe model loading

Clear diagnostic output messages

This project demonstrates skills in machine learning, model deployment, data validation, and modern Python UI development.

Features
1. Diabetes Prediction

Uses medical factors such as pregnancies, glucose levels, BMI, age, and more to classify whether the user is likely diabetic.

2. Heart Disease Prediction

Predicts heart disease risk using attributes including cholesterol, blood pressure, maximum heart rate, chest pain type, and more.

3. Parkinson’s Disease Prediction

Accepts 22 vocal and waveform features (e.g., jitter, shimmer, HNR, RPDE) to detect Parkinson’s likelihood.

4. Robust Model Loading

The app:

Searches for .sav model files inside a models/ folder

Validates existence

Handles missing files gracefully

5. Clean UI with Streamlit

Sidebar navigation

Organized input fields using column layout

Instant predictions

Error handling for incorrect inputs

Tech Stack

Frontend/UI:

Streamlit

Streamlit Option Menu

Backend:

Python 3.x

Pickle (Model loading)

Machine Learning:

Pre-trained classification models (.sav)

Scikit-learn pipeline outputs

File Structure:

project/
│
├── app.py
├── models/
│   ├── diabetes_model.sav
│   ├── heart_disease_model.sav
│   └── parkinsons_model.sav
└── README.md

How to Run the App Locally
1. Clone the Repository
git clone https://github.com/<parthphoenix>/<Multiple-Disease-Prediction-System--Streamlit-App->.git
cd <Multiple-Disease-Prediction-System--Streamlit-App->

2. Install Dependencies

Create a virtual environment (recommended):

pip install -r requirements.txt


Suggested requirements:

streamlit
streamlit-option-menu
scikit-learn
numpy
pandas

3. Run the Application
streamlit run app.py

4. Ensure Model Files Exist

Place the following inside the models/ folder:

diabetes_model.sav

heart_disease_model.sav

parkinsons_model.sav

Usage

Launch the app (streamlit run app.py).

Choose a prediction type from the sidebar.

Enter numerical medical parameters in the input fields.

Click the prediction button.

View real-time model results and feedback.

Model Information

Each .sav file contains a pre-trained ML classifier stored via Pickle.
Your uploaded code includes safe loading routines to prevent crashes if files are missing.

Error Handling

The app includes:

Input validation for numeric values

Missing-model detection

Graceful exception handling with user-friendly messages

Sidebar warnings for unresolved model load issues