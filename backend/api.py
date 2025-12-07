"""
API Backend cho ung dung nhan dang chu so viet tay
Su dung FastAPI va TensorFlow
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
import tensorflow as tf

# Tat warning cua TensorFlow
os.environ['TF_CPP_MIN_LOG_LEVEL'] = '2'

# Khoi tao FastAPI app
app = FastAPI(
    title="Handwritten Digit Recognition API",
    description="API nhan dang chu so viet tay su dung CNN va MNIST",
    version="1.0.0"
)

# Cau hinh CORS cho phep Frontend goi API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Cho phep tat ca origins (development)
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Load model khi khoi dong server
# Su dung duong dan tuong doi de tranh loi Unicode tren Windows
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_FILENAME = "handwritten_model.h5"
model = None


def load_model():
    """Load model CNN da duoc huan luyen"""
    global model
    if model is None:
        # Chuyen working directory ve thu muc chua script
        original_cwd = os.getcwd()
        os.chdir(SCRIPT_DIR)
        try:
            print(f"Loading model from: {MODEL_FILENAME}")
            model = tf.keras.models.load_model(MODEL_FILENAME)
            print("Model loaded successfully!")
        finally:
            os.chdir(original_cwd)
    return model


# Schema cho request body khi gui base64
class Base64ImageRequest(BaseModel):
    image: str  # Chuoi base64 cua anh


# Schema cho response
class PredictionResponse(BaseModel):
    predicted_label: str
    confidence_score: float
    all_probabilities: dict


def preprocess_image(image: Image.Image) -> np.ndarray:
    """
    Tien xu ly anh truoc khi dua vao model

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

    # Dao nguoc mau neu can (MNIST dung nen den, chu trang)
    # Neu anh co nen trang (gia tri trung binh cao), dao nguoc
    if np.mean(img_array) > 127:
        img_array = 255 - img_array

    # Chuan hoa ve [0, 1]
    img_array = img_array.astype('float32') / 255.0

    # Reshape cho model: (batch_size, height, width, channels)
    img_array = img_array.reshape(1, 28, 28, 1)

    return img_array


def predict_digit(img_array: np.ndarray) -> tuple:
    """
    Du doan chu so tu anh da xu ly

    Args:
        img_array: numpy array da chuan hoa

    Returns:
        tuple: (predicted_label, confidence_score, all_probabilities)
    """
    model = load_model()

    # Du doan
    predictions = model.predict(img_array, verbose=0)

    # Lay ket qua
    predicted_class = np.argmax(predictions[0])
    confidence = float(predictions[0][predicted_class]) * 100

    # Lay tat ca probabilities
    all_probs = {str(i): float(predictions[0][i]) * 100 for i in range(10)}

    return str(predicted_class), confidence, all_probs


@app.get("/")
async def root():
    """Endpoint goc - kiem tra API hoat dong"""
    return {
        "message": "Handwritten Digit Recognition API",
        "status": "running",
        "endpoints": {
            "POST /predict": "Nhan dang chu so tu file anh",
            "POST /predict/base64": "Nhan dang chu so tu chuoi base64"
        }
    }


@app.post("/predict", response_model=PredictionResponse)
async def predict_from_file(file: UploadFile = File(...)):
    """
    Nhan dang chu so tu file anh upload

    - **file**: File anh (PNG, JPG, JPEG)

    Returns:
        - predicted_label: Chu so duoc du doan (0-9)
        - confidence_score: Do tin cay (%)
        - all_probabilities: Xac suat cua tat ca cac so
    """
    # Kiem tra dinh dang file
    allowed_types = ["image/png", "image/jpeg", "image/jpg"]
    if file.content_type not in allowed_types:
        raise HTTPException(
            status_code=400,
            detail=f"Chi chap nhan file anh (PNG, JPG). Nhan duoc: {file.content_type}"
        )

    try:
        # Doc file anh
        contents = await file.read()
        image = Image.open(io.BytesIO(contents))

        # Tien xu ly
        img_array = preprocess_image(image)

        # Du doan
        label, confidence, all_probs = predict_digit(img_array)

        return PredictionResponse(
            predicted_label=label,
            confidence_score=round(confidence, 2),
            all_probabilities=all_probs
        )

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Loi xu ly anh: {str(e)}")


@app.post("/predict/base64", response_model=PredictionResponse)
async def predict_from_base64(request: Base64ImageRequest):
    """
    Nhan dang chu so tu chuoi base64

    - **image**: Chuoi base64 cua anh (co the co header data:image/png;base64,)

    Returns:
        - predicted_label: Chu so duoc du doan (0-9)
        - confidence_score: Do tin cay (%)
        - all_probabilities: Xac suat cua tat ca cac so
    """
    try:
        # Xu ly chuoi base64
        image_data = request.image

        # Loai bo header neu co (data:image/png;base64,...)
        if "," in image_data:
            image_data = image_data.split(",")[1]

        # Decode base64
        image_bytes = base64.b64decode(image_data)
        image = Image.open(io.BytesIO(image_bytes))

        # Tien xu ly
        img_array = preprocess_image(image)

        # Du doan
        label, confidence, all_probs = predict_digit(img_array)

        return PredictionResponse(
            predicted_label=label,
            confidence_score=round(confidence, 2),
            all_probabilities=all_probs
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
        "model_file": MODEL_FILENAME
    }


# Pre-load model khi khoi dong
@app.on_event("startup")
async def startup_event():
    """Load model khi server khoi dong"""
    load_model()


if __name__ == "__main__":
    import uvicorn
    print("Khoi dong API server...")
    print("API docs: http://localhost:8000/docs")
    uvicorn.run(app, host="0.0.0.0", port=8000)
