import os

import requests
import streamlit as st

API_URL = os.getenv("API_URL", "http://api:8000").rstrip("/")

st.set_page_config(page_title="Iris Full-Stack Classifier", page_icon="🌸")
st.title("🌸 Iris Species Classifier")
st.write(
    "Enter the four Iris flower measurements in centimetres to predict the species "
    "(**Setosa**, **Versicolor**, or **Virginica**)."
)

with st.form("iris_form"):
    col1, col2 = st.columns(2)
    with col1:
        sepal_length = st.number_input(
            "Sepal length (cm)", min_value=0.0, max_value=10.0, value=5.1, step=0.1
        )
        petal_length = st.number_input(
            "Petal length (cm)", min_value=0.0, max_value=10.0, value=1.4, step=0.1
        )
    with col2:
        sepal_width = st.number_input(
            "Sepal width (cm)", min_value=0.0, max_value=10.0, value=3.5, step=0.1
        )
        petal_width = st.number_input(
            "Petal width (cm)", min_value=0.0, max_value=10.0, value=0.2, step=0.1
        )

    submitted = st.form_submit_button("Predict Species", use_container_width=True)

if submitted:
    payload = {
        "feature_array": [
            float(sepal_length),
            float(sepal_width),
            float(petal_length),
            float(petal_width),
        ]
    }
    try:
        response = requests.post(f"{API_URL}/predict", json=payload, timeout=10)
        response.raise_for_status()
        prediction = response.json()["prediction"]
        species = str(prediction["class_name"])
        class_id = prediction.get("class_id", prediction.get("class_id "))

        st.success(f"Predicted Species: **{species.capitalize()}** (Class ID: `{class_id}`)")
    except requests.RequestException as exc:
        st.error(f"Failed to get prediction from API (`{API_URL}/predict`): {exc}")
