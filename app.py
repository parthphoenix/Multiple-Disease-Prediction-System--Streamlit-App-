import os
import pickle
import streamlit as st
from streamlit_option_menu import option_menu

# Set page configuration
st.set_page_config(page_title="Health Assistant",
                   layout="wide",
                   page_icon="🧑‍⚕️")  # keep or change as you prefer

# getting the working directory of the app.py
working_dir = os.path.dirname(os.path.abspath(__file__))

def load_model_from_models_dir(filename):
    """
    Helper to build a safe path to the models/ folder (relative to working_dir),
    open the file in binary mode and return the loaded model.
    Raises FileNotFoundError or pickle.UnpicklingError to be handled by caller.
    """
    model_path = os.path.join(working_dir, "models", filename)
    if not os.path.exists(model_path):
        raise FileNotFoundError(f"Model file not found: {model_path}")
    with open(model_path, "rb") as f:
        model = pickle.load(f)
    return model

# Attempt to load the saved models with clear error handling
diabetes_model = None
heart_disease_model = None
parkinsons_model = None

load_errors = []

try:
    diabetes_model = load_model_from_models_dir("diabetes_model.sav")
except Exception as e:
    load_errors.append(f"Diabetes model: {e}")

try:
    heart_disease_model = load_model_from_models_dir("heart_disease_model.sav")
except Exception as e:
    load_errors.append(f"Heart disease model: {e}")

try:
    parkinsons_model = load_model_from_models_dir("parkinsons_model.sav")
except Exception as e:
    load_errors.append(f"Parkinsons model: {e}")

if load_errors:
    # Show a concise error panel at the top of the app so you know what's missing
    st.sidebar.error("Model load issues detected. See details below.")
    for err in load_errors:
        st.sidebar.write("- " + str(err))

# sidebar for navigation
with st.sidebar:
    selected = option_menu('Multiple Disease Prediction System',
                           ['Diabetes Prediction',
                            'Heart Disease Prediction',
                            'Parkinsons Prediction'],
                           menu_icon='hospital-fill',
                           icons=['activity', 'heart', 'person'],
                           default_index=0)

# Utility: convert user inputs to floats, with validation
def parse_floats(input_list):
    try:
        return [float(x) for x in input_list]
    except Exception as e:
        raise ValueError("All inputs must be numeric. " + str(e))

# Diabetes Prediction Page
if selected == 'Diabetes Prediction':
    st.title('Diabetes Prediction using ML')

    # check model presence
    if diabetes_model is None:
        st.error("Diabetes model is not loaded. Please place 'diabetes_model.sav' in the models/ folder.")
    else:
        col1, col2, col3 = st.columns(3)

        with col1:
            Pregnancies = st.text_input('Number of Pregnancies')
        with col2:
            Glucose = st.text_input('Glucose Level')
        with col3:
            BloodPressure = st.text_input('Blood Pressure value')
        with col1:
            SkinThickness = st.text_input('Skin Thickness value')
        with col2:
            Insulin = st.text_input('Insulin Level')
        with col3:
            BMI = st.text_input('BMI value')
        with col1:
            DiabetesPedigreeFunction = st.text_input('Diabetes Pedigree Function value')
        with col2:
            Age = st.text_input('Age of the Person')

        diab_diagnosis = ''

        if st.button('Diabetes Test Result'):
            try:
                user_input = [Pregnancies, Glucose, BloodPressure, SkinThickness, Insulin,
                              BMI, DiabetesPedigreeFunction, Age]
                user_input = parse_floats(user_input)
                diab_prediction = diabetes_model.predict([user_input])
                diab_diagnosis = 'The person is diabetic' if diab_prediction[0] == 1 else 'The person is not diabetic'
                st.success(diab_diagnosis)
            except ValueError as ve:
                st.error(str(ve))
            except Exception as e:
                st.error("Prediction error: " + str(e))

# Heart Disease Prediction Page
if selected == 'Heart Disease Prediction':
    st.title('Heart Disease Prediction using ML')

    if heart_disease_model is None:
        st.error("Heart disease model is not loaded. Please place 'heart_disease_model.sav' in the models/ folder.")
    else:
        col1, col2, col3 = st.columns(3)
        with col1:
            age = st.text_input('Age')
        with col2:
            sex = st.text_input('Sex')
        with col3:
            cp = st.text_input('Chest Pain types')
        with col1:
            trestbps = st.text_input('Resting Blood Pressure')
        with col2:
            chol = st.text_input('Serum Cholestoral in mg/dl')
        with col3:
            fbs = st.text_input('Fasting Blood Sugar > 120 mg/dl')
        with col1:
            restecg = st.text_input('Resting Electrocardiographic results')
        with col2:
            thalach = st.text_input('Maximum Heart Rate achieved')
        with col3:
            exang = st.text_input('Exercise Induced Angina')
        with col1:
            oldpeak = st.text_input('ST depression induced by exercise')
        with col2:
            slope = st.text_input('Slope of the peak exercise ST segment')
        with col3:
            ca = st.text_input('Major vessels colored by flourosopy')
        with col1:
            thal = st.text_input('thal: 0 = normal; 1 = fixed defect; 2 = reversable defect')

        heart_diagnosis = ''

        if st.button('Heart Disease Test Result'):
            try:
                user_input = [age, sex, cp, trestbps, chol, fbs, restecg, thalach, exang, oldpeak, slope, ca, thal]
                user_input = parse_floats(user_input)
                heart_prediction = heart_disease_model.predict([user_input])
                heart_diagnosis = 'The person is having heart disease' if heart_prediction[0] == 1 else 'The person does not have any heart disease'
                st.success(heart_diagnosis)
            except ValueError as ve:
                st.error(str(ve))
            except Exception as e:
                st.error("Prediction error: " + str(e))

# Parkinson's Prediction Page
if selected == "Parkinsons Prediction":
    st.title("Parkinson's Disease Prediction using ML")

    if parkinsons_model is None:
        st.error("Parkinsons model is not loaded. Please place 'parkinsons_model.sav' in the models/ folder.")
    else:
        col1, col2, col3, col4, col5 = st.columns(5)
        with col1:
            fo = st.text_input('MDVP:Fo(Hz)')
        with col2:
            fhi = st.text_input('MDVP:Fhi(Hz)')
        with col3:
            flo = st.text_input('MDVP:Flo(Hz)')
        with col4:
            Jitter_percent = st.text_input('MDVP:Jitter(%)')
        with col5:
            Jitter_Abs = st.text_input('MDVP:Jitter(Abs)')
        with col1:
            RAP = st.text_input('MDVP:RAP')
        with col2:
            PPQ = st.text_input('MDVP:PPQ')
        with col3:
            DDP = st.text_input('Jitter:DDP')
        with col4:
            Shimmer = st.text_input('MDVP:Shimmer')
        with col5:
            Shimmer_dB = st.text_input('MDVP:Shimmer(dB)')
        with col1:
            APQ3 = st.text_input('Shimmer:APQ3')
        with col2:
            APQ5 = st.text_input('Shimmer:APQ5')
        with col3:
            APQ = st.text_input('MDVP:APQ')
        with col4:
            DDA = st.text_input('Shimmer:DDA')
        with col5:
            NHR = st.text_input('NHR')
        with col1:
            HNR = st.text_input('HNR')
        with col2:
            RPDE = st.text_input('RPDE')
        with col3:
            DFA = st.text_input('DFA')
        with col4:
            spread1 = st.text_input('spread1')
        with col5:
            spread2 = st.text_input('spread2')
        with col1:
            D2 = st.text_input('D2')
        with col2:
            PPE = st.text_input('PPE')

        parkinsons_diagnosis = ''

        if st.button("Parkinson's Test Result"):
            try:
                user_input = [fo, fhi, flo, Jitter_percent, Jitter_Abs,
                              RAP, PPQ, DDP, Shimmer, Shimmer_dB, APQ3, APQ5,
                              APQ, DDA, NHR, HNR, RPDE, DFA, spread1, spread2, D2, PPE]
                user_input = parse_floats(user_input)
                parkinsons_prediction = parkinsons_model.predict([user_input])
                parkinsons_diagnosis = "The person has Parkinson's disease" if parkinsons_prediction[0] == 1 else "The person does not have Parkinson's disease"
                st.success(parkinsons_diagnosis)
            except ValueError as ve:
                st.error(str(ve))
            except Exception as e:
                st.error("Prediction error: " + str(e))

