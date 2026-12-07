import streamlit as st

from predict import predict

st.title("Iris Species Predictor 2")
st.write(
    "Enter the four measurements of an iris flower (in centimeters) and click "
    "**Predict** to find out whether it is a Setosa, Versicolor or Virginica."
)

sepal_length = st.number_input("Sepal length (cm)", min_value=0.0, max_value=10.0, value=5.1, step=0.1)
sepal_width = st.number_input("Sepal width (cm)", min_value=0.0, max_value=10.0, value=3.5, step=0.1)
petal_length = st.number_input("Petal length (cm)", min_value=0.0, max_value=10.0, value=1.4, step=0.1)
petal_width = st.number_input("Petal width (cm)", min_value=0.0, max_value=10.0, value=0.2, step=0.1)

if st.button("Predict"):
    # Same order as the training data
    features = [sepal_length, sepal_width, petal_length, petal_width]
    species = predict(features)
    st.success(f"Predicted species: {species}")
