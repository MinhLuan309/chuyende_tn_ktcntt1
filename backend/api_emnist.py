"""
API Backend cho ung dung nhan dang chu viet tay
Ho tro 47 classes: So (0-9) + Chu cai (A-Z, a-z distinct)
Su dung FastAPI va TensorFlow voi EMNIST Balanced Dataset
"""

import os
import sys

# Fix encoding cho Windows console
if sys.platform == 'win32':
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
    sys.stderr.reconfigure(encoding='utf-8', errors='replace')

import io
import base64
import numpy as np
from PIL import Image
from fastapi import FastAPI, File, UploadFile, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Dict
import tensorflow as tf

# Tat warning cua TensorFlow
os.environ['TF_CPP_MIN_LOG_LEVEL'] = '2'

# EMNIST Balanced: 47 classes mapping
EMNIST_LABELS = [
    '0', '1', '2', '3', '4', '5', '6', '7', '8', '9',
    'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J',
    'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T',
    'U', 'V', 'W', 'X', 'Y', 'Z',
    'a', 'b', 'd', 'e', 'f', 'g', 'h', 'n', 'q', 'r', 't'
]

NUM_CLASSES = 47

# Khoi tao FastAPI app
app = FastAPI(
    title="Handwritten Character Recognition API",
    description="API nhan dang chu so va chu cai viet tay su dung CNN va EMNIST Balanced",
    version="2.0.0"
)

# Cau hinh CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Duong dan den model
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_FILENAME = "emnist_model.h5"
model = None


def load_model():
    """Load model EMNIST da duoc huan luyen"""
    global model
    if model is None:
        original_cwd = os.getcwd()
        os.chdir(SCRIPT_DIR)
        try:
            print(f"Loading EMNIST model from: {MODEL_FILENAME}")
            model = tf.keras.models.load_model(MODEL_FILENAME)
            print(f"Model loaded successfully! Classes: {NUM_CLASSES}")
        finally:
            os.chdir(original_cwd)
    return model


class Base64ImageRequest(BaseModel):
    image: str


class PredictionResponse(BaseModel):
    predicted_label: str
    confidence_score: float
    all_probabilities: Dict[str, float]
    character_type: str  # 'digit', 'uppercase', 'lowercase'


def get_character_type(label: str) -> str:
    """Xac dinh loai ky tu"""
    if label.isdigit():
        return "digit"
    elif label.isupper():
        return "uppercase"
    else:
        return "lowercase"


def preprocess_image(image: Image.Image) -> np.ndarray:
    """
    Tien xu ly anh truoc khi dua vao model EMNIST

    Args:
        image: Anh PIL Image

    Returns:
        numpy array da chuan hoa (1, 28, 28, 1)
    """
    # Chuyen sang grayscale
    if image.mode != 'L':
        image = image.convert('L')

    # Resize ve 28x28
    image = image.resize((28, 28), Image.Resampling.LANCZOS)

    # Chuyen sang numpy array
    img_array = np.array(image)

    # EMNIST su dung nen den, chu trang
    # Neu anh co nen trang (gia tri trung binh cao), dao nguoc
    if np.mean(img_array) > 127:
        img_array = 255 - img_array

    # Chuan hoa ve [0, 1]
    img_array = img_array.astype('float32') / 255.0

    # Reshape cho model: (batch_size, height, width, channels)
    img_array = img_array.reshape(1, 28, 28, 1)

    return img_array


def predict_character(img_array: np.ndarray) -> tuple:
    """
    Du doan ky tu tu anh da xu ly

    Args:
        img_array: numpy array da chuan hoa

    Returns:
        tuple: (predicted_label, confidence_score, all_probabilities, character_type)
    """
    model = load_model()

    # Du doan
    predictions = model.predict(img_array, verbose=0)

    # Lay ket qua
    predicted_class = np.argmax(predictions[0])
    confidence = float(predictions[0][predicted_class]) * 100

    # Lay label tu mapping
    predicted_label = EMNIST_LABELS[predicted_class]

    # Lay top 10 xac suat cao nhat
    top_indices = np.argsort(predictions[0])[::-1][:10]
    all_probs = {
        EMNIST_LABELS[i]: float(predictions[0][i]) * 100
        for i in top_indices
    }

    # Xac dinh loai ky tu
    char_type = get_character_type(predicted_label)

    return predicted_label, confidence, all_probs, char_type


@app.get("/")
async def root():
    """Endpoint goc - thong tin API"""
    return {
        "message": "Handwritten Character Recognition API",
        "version": "2.0.0",
        "dataset": "EMNIST Balanced",
        "classes": NUM_CLASSES,
        "supported_characters": {
            "digits": "0-9 (10 classes)",
            "uppercase": "A-Z (26 classes)",
            "lowercase": "a, b, d, e, f, g, h, n, q, r, t (11 classes)"
        },
        "endpoints": {
            "POST /predict": "Nhan dang ky tu tu file anh",
            "POST /predict/base64": "Nhan dang ky tu tu chuoi base64",
            "GET /labels": "Lay danh sach cac labels",
            "GET /health": "Kiem tra trang thai server"
        }
    }


@app.get("/labels")
async def get_labels():
    """Lay danh sach cac labels"""
    return {
        "total_classes": NUM_CLASSES,
        "labels": EMNIST_LABELS,
        "breakdown": {
            "digits": EMNIST_LABELS[:10],
            "uppercase": EMNIST_LABELS[10:36],
            "lowercase": EMNIST_LABELS[36:]
        }
    }


@app.post("/predict", response_model=PredictionResponse)
async def predict_from_file(file: UploadFile = File(...)):
    """
    Nhan dang ky tu tu file anh upload

    - **file**: File anh (PNG, JPG, JPEG)

    Returns:
        - predicted_label: Ky tu duoc du doan
        - confidence_score: Do tin cay (%)
        - all_probabilities: Top 10 xac suat cao nhat
        - character_type: Loai ky tu (digit/uppercase/lowercase)
    """
    allowed_types = ["image/png", "image/jpeg", "image/jpg"]
    if file.content_type not in allowed_types:
        raise HTTPException(
            status_code=400,
            detail=f"Chi chap nhan file anh (PNG, JPG). Nhan duoc: {file.content_type}"
        )

    try:
        contents = await file.read()
        image = Image.open(io.BytesIO(contents))
        img_array = preprocess_image(image)
        label, confidence, all_probs, char_type = predict_character(img_array)

        return PredictionResponse(
            predicted_label=label,
            confidence_score=round(confidence, 2),
            all_probabilities=all_probs,
            character_type=char_type
        )

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Loi xu ly anh: {str(e)}")


@app.post("/predict/base64", response_model=PredictionResponse)
async def predict_from_base64(request: Base64ImageRequest):
    """
    Nhan dang ky tu tu chuoi base64

    - **image**: Chuoi base64 cua anh

    Returns:
        - predicted_label: Ky tu duoc du doan
        - confidence_score: Do tin cay (%)
        - all_probabilities: Top 10 xac suat cao nhat
        - character_type: Loai ky tu (digit/uppercase/lowercase)
    """
    try:
        image_data = request.image

        # Loai bo header neu co
        if "," in image_data:
            image_data = image_data.split(",")[1]

        # Decode base64
        image_bytes = base64.b64decode(image_data)
        image = Image.open(io.BytesIO(image_bytes))

        # Tien xu ly va du doan
        img_array = preprocess_image(image)
        label, confidence, all_probs, char_type = predict_character(img_array)

        return PredictionResponse(
            predicted_label=label,
            confidence_score=round(confidence, 2),
            all_probabilities=all_probs,
            character_type=char_type
        )

    except base64.binascii.Error:
        raise HTTPException(status_code=400, detail="Chuoi base64 khong hop le")
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Loi xu ly anh: {str(e)}")


@app.get("/health")
async def health_check():
    """Kiem tra trang thai server va model"""
    model_loaded = model is not None
    return {
        "status": "healthy",
        "model_loaded": model_loaded,
        "model_file": MODEL_FILENAME,
        "num_classes": NUM_CLASSES
    }


@app.on_event("startup")
async def startup_event():
    """Load model khi server khoi dong"""
    load_model()


if __name__ == "__main__":
    import uvicorn
    print("Khoi dong API server...")
    print("API docs: http://localhost:8000/docs")
    print(f"Model: EMNIST Balanced - {NUM_CLASSES} classes")
    uvicorn.run(app, host="0.0.0.0", port=8000)
