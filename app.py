import streamlit as st
import requests
from PIL import Image
import io

st.set_page_config(page_title="CropGuard AI", page_icon="🌿", layout="centered")

st.title("🌿 CropGuard AI")
st.subheader("Crop Disease Detection System")
st.write("Upload a plant leaf image to detect diseases instantly!")

uploaded_file = st.file_uploader("Choose a leaf image...", type=["jpg", "jpeg", "png"])

if uploaded_file is not None:
    image = Image.open(uploaded_file)
    st.image(image, caption="Uploaded Image", use_column_width=True)

    with st.spinner("Analyzing..."):
        files = {"file": uploaded_file.getvalue()}
        response = requests.post(
            "http://127.0.0.1:8000/predict",
            files={"file": ("image.jpg", uploaded_file.getvalue(), "image/jpeg")}
        )
        result = response.json()

    st.success("Analysis Complete!")

    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("🌱 Plant", result["plant"])
    with col2:
        st.metric("🦠 Disease", result["disease"])
    with col3:
        st.metric("📊 Confidence", f"{result['confidence']}%")

    if result["disease"].lower() == "healthy":
        st.balloons()
        st.success("✅ Your plant is healthy!")
    else:
        st.warning(f"⚠️ Disease detected: {result['disease']}")