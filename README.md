\# 🌿 CropGuard AI



An AI-powered crop disease detection system that identifies plant diseases from leaf images in real-time.



\## 🚀 Features

\- Detects diseases across 38 crop classes

\- 89.8% validation accuracy using EfficientNetB0 transfer learning

\- REST API built with FastAPI

\- Interactive web app built with Streamlit

\- Trained on 87,000+ plant images from PlantVillage dataset



\## 🛠️ Tech Stack

\- \*\*Model:\*\* EfficientNetB0 (Transfer Learning) - TensorFlow/Keras

\- \*\*Backend:\*\* FastAPI + Uvicorn

\- \*\*Frontend:\*\* Streamlit

\- \*\*Dataset:\*\* New Plant Diseases Dataset (Kaggle)



\## ▶️ How to Run



\### 1. Start the API

```bash

python -m uvicorn main:app --reload

```



\### 2. Start the Web App

```bash

python -m streamlit run app.py

```



Then open http://localhost:8501 and upload a leaf image!



\## 📊 Model Performance

\- Training Accuracy: 99.5%

\- Validation Accuracy: 89.8%

\- Classes: 38 (plant-disease combinations)

