from fastapi import FastAPI, File, UploadFile
from fastapi.middleware.cors import CORSMiddleware
import tensorflow as tf
import numpy as np
from PIL import Image
import json
import io

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Load model and classes
model = tf.keras.models.load_model("cropguard_best.keras")
with open("classes.json") as f:
    classes = json.load(f)

@app.get("/")
def home():
    return {"message": "CropGuard AI is running!"}

@app.post("/predict")
async def predict(file: UploadFile = File(...)):
    # Read and preprocess image
    contents = await file.read()
    img = Image.open(io.BytesIO(contents)).convert("RGB")
    img = img.resize((224, 224))
    img_array = np.array(img) / 255.0
    img_array = np.expand_dims(img_array, axis=0)

    # Predict
    predictions = model.predict(img_array)
    predicted_index = np.argmax(predictions[0])
    predicted_class = classes[predicted_index]
    confidence = float(predictions[0][predicted_index]) * 100

    # Format result
    parts = predicted_class.split("___")
    plant = parts[0].replace("_", " ")
    disease = parts[1].replace("_", " ") if len(parts) > 1 else "Unknown"

    return {
        "plant": plant,
        "disease": disease,
        "confidence": round(confidence, 2),
        "raw_class": predicted_class
    }