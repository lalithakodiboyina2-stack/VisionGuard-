import streamlit as st
import cv2
import numpy as np
from PIL import Image

st.set_page_config(page_title="VisionGuard", layout="centered")
st.title("🛡️ VisionGuard - Real vs Fake Image Detector")
st.write("Offline AI - No API needed. Image upload chesi REAL or FAKE ani check cheyyandi")

uploaded_file = st.file_uploader("Choose an image...", type=["jpg", "jpeg", "png"])

if uploaded_file is not None:
    image = Image.open(uploaded_file)
    st.image(image, caption='Uploaded Image', use_container_width=True)
    
    img_array = np.array(image)
    gray = cv2.cvtColor(img_array, cv2.COLOR_RGB2GRAY)
    laplacian_var = cv2.Laplacian(gray, cv2.CV_64F).var()
    
    if laplacian_var < 100:
        st.error("⚠️ FAKE / AI Generated image undochu. Blur ekkuva undi.")
    else:
        st.success("✅ REAL image la undi. Sharpness bagundi.")
    
    st.info(f"Sharpness Score: {laplacian_var:.2f}")