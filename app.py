
import sys
import pickle
import streamlit as st
from streamlit_option_menu import option_menu
from chatbot import get_gemini_response
import os
from utils.report_reader import extract_text_from_file, extract_medical_data

# Load ML models
model_dir = "models"
try:
    diabetes_model = pickle.load(open(os.path.join(model_dir, 'trained_model_diabetic.sav'), 'rb'))
    heart_model = pickle.load(open(os.path.join(model_dir, 'trained_model_heart.sav'), 'rb'))
    breast_model = pickle.load(open(os.path.join(model_dir, 'trained_model_breast.sav'), 'rb'))
except Exception as e:
    st.error(f"Error loading models: {e}")
    st.stop()

# Sidebar menu
with st.sidebar:
    selected = option_menu(
        'Multiple Disease Prediction',
        ['Diabetes Prediction', 'Heart Disease Prediction', 'Breast Cancer Prediction', 'CareBot'],
        icons=['activity', 'heart', 'person', 'robot'], default_index=0
    )

# --- Common Medical Report Upload Section ---
st.sidebar.subheader("📄 Upload Medical Report (optional)")
uploaded_file = st.sidebar.file_uploader("Upload PDF or Image", type=["pdf", "jpg", "jpeg", "png"])

extracted_data = {}
if uploaded_file:
    with st.spinner("Extracting data from report..."):
        text = extract_text_from_file(uploaded_file)
        extracted_data = extract_medical_data(text)
    st.sidebar.success("✅ Report processed successfully!")
    st.sidebar.write("**Detected Data:**", extracted_data)

# --- Pages ---

if selected == 'Diabetes Prediction':
    st.title('🩸 Diabetes Prediction System')
    col1, col2, col3 = st.columns(3)

    with col1:
        Pregnancies = st.text_input('Number of Pregnancies', extracted_data.get('pregnancies', ''))
    with col2:
        Glucose = st.text_input('Glucose Level', extracted_data.get('glucose', ''))
    with col3:
        BloodPressure = st.text_input('Blood Pressure', extracted_data.get('bloodpressure', ''))
    with col1:
        SkinThickness = st.text_input('Skin Thickness', extracted_data.get('skinthickness', ''))
    with col2:
        Insulin = st.text_input('Insulin Level', extracted_data.get('insulin', ''))
     
    with col3:
        BMI = st.text_input('BMI', extracted_data.get('bmi', ''))
    with col1:
        DiabetesPedigreeFunction = st.text_input('Diabetes Pedigree Function', extracted_data.get('diabetespedigreefunction', ''))
    with col2:
        Age = st.text_input('Age', extracted_data.get('age', ''))

    if st.button('🔍 Predict Diabetes'):
        input_data = [float(Pregnancies), float(Glucose), float(BloodPressure.split('/')[0]) if '/' in BloodPressure else float(BloodPressure),
                      float(SkinThickness), float(Insulin), float(BMI),
                      float(DiabetesPedigreeFunction), float(Age)]
        diab_pred = diabetes_model.predict([input_data])[0]
        st.success('The person is likely to have Diabetes.' if diab_pred == 1 else 'The person is not likely to have Diabetes.')

elif selected == 'Heart Disease Prediction':
    st.title('❤️ Heart Disease Prediction System')
    col1, col2, col3 = st.columns(3)
    with col1:
        age = st.text_input('Age', extracted_data.get('age', ''))
    with col2:
        sex = st.text_input('Sex (1=Male, 0=Female)', extracted_data.get('sex', ''))
    with col3:
        cp = st.text_input('Chest Pain Type (0–3)', extracted_data.get('cp', ''))
    with col1:
        trestbps = st.text_input('Resting Blood Pressure', extracted_data.get('trestbps', ''))
    with col2:
        chol = st.text_input('Cholesterol (mg/dl)', extracted_data.get('chol', ''))
    with col3:
        fbs = st.text_input('Fasting Blood Sugar > 120 (1=True, 0=False)', extracted_data.get('fbs', ''))
    with col1:
        restecg = st.text_input('Resting ECG (0–2)', extracted_data.get('restecg', ''))
    with col2:
        thalach = st.text_input('Max Heart Rate', extracted_data.get('thalach', ''))
    with col3:
        exang = st.text_input('Exercise Induced Angina', extracted_data.get('exang', ''))
    with col1:
        oldpeak = st.text_input('Oldpeak', extracted_data.get('oldpeak', ''))
    with col2:
        slope = st.text_input('Slope (0–2)', extracted_data.get('slope', ''))
    with col3:
        ca = st.text_input('Major Vessels (0–3)', extracted_data.get('ca', ''))
    with col1:
        thal = st.text_input('Thalassemia (1=Normal, 2=Fixed, 3=Reversible)', extracted_data.get('thal', ''))

    if st.button('🔍 Predict Heart Disease'):
        heart_input = [float(age), float(sex), float(cp), float(trestbps), float(chol),
                       float(fbs), float(restecg), float(thalach), float(exang),
                       float(oldpeak), float(slope), float(ca), float(thal)]
        heart_pred = heart_model.predict([heart_input])[0]
        st.success('The person is likely to have Heart Disease.' if heart_pred == 1 else 'The person is not likely to have Heart Disease.')

elif selected == 'Breast Cancer Prediction':
    st.title('🎗️ Breast Cancer Prediction System')
    features = {}
    col1, col2, col3 = st.columns(3)
    for i, feature in enumerate([
        "mean radius", "mean texture", "mean perimeter", "mean area", "mean smoothness",
        "mean compactness", "mean concavity", "mean concave points", "mean symmetry", "mean fractal dimension",
        "radius error", "texture error", "perimeter error", "area error", "smoothness error",
        "compactness error", "concavity error", "concave points error", "symmetry error", "fractal dimension error",
        "worst radius", "worst texture", "worst perimeter", "worst area", "worst smoothness",
        "worst compactness", "worst concavity", "worst concave points", "worst symmetry", "worst fractal dimension"
    ]):
        col = [col1, col2, col3][i % 3]
        features[feature] = col.text_input(feature.title(), extracted_data.get(feature, ''))

    if st.button('🔍 Predict Breast Cancer'):
        input_data = [float(features[k]) for k in features]
        cancer_pred = breast_model.predict([input_data])[0]
        st.success('The tumor is likely Malignant.' if cancer_pred == 1 else 'The tumor is likely Benign.')

elif selected == 'CareBot':
    st.title("🤖 CareBot")
    if "messages" not in st.session_state:
        st.session_state.messages = []
    for msg in st.session_state.messages:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])
    if prompt := st.chat_input("Ask CareBot anything..."):
        st.chat_message("user").markdown(prompt)
        st.session_state.messages.append({"role": "user", "content": prompt})
        response = get_gemini_response(prompt)
        with st.chat_message("assistant"):
            st.markdown(response)
        st.session_state.messages.append({"role": "assistant", "content": response})
