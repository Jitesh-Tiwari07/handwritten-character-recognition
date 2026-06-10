import streamlit as st
import tensorflow as tf
import numpy as np
from PIL import Image
import os

# Page configuration
st.set_page_config(page_title="Handwritten Digit Recognizer", layout="centered")

st.title("🖐️ Handwritten Digit Recognizer")
st.markdown("Upload an image of a handwritten digit (0-9)")

# Load model
model_path = 'models/mnist_cnn.h5'

if os.path.exists(model_path):
    model = tf.keras.models.load_model(model_path)
else:
    st.error("Model not found! Please run `python src/train.py` first.")
    st.stop()

# File uploader
uploaded_file = st.file_uploader("Choose a handwritten digit image...", 
                                type=["png", "jpg", "jpeg", "bmp"])

if uploaded_file is not None:
    # Display image
    image = Image.open(uploaded_file).convert('L')
    st.image(image, caption='Uploaded Image', use_column_width=True)
    
    # Preprocess image
    img = image.resize((28, 28))
    img_array = np.array(img).reshape(1, 28, 28, 1).astype('float32') / 255.0
    
    # Predict
    prediction = model.predict(img_array)
    predicted_digit = np.argmax(prediction)
    confidence = np.max(prediction) * 100
    
    # Show result
    st.success(f"**Predicted Digit: {predicted_digit}**")
    st.info(f"Confidence: **{confidence:.2f}%**")
    
    # Show probabilities
    st.subheader("Probabilities:")
    prob_df = {str(i): f"{p*100:.2f}%" for i, p in enumerate(prediction[0])}
    st.bar_chart(prediction[0])