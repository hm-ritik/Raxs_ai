from fastapi import FastAPI, UploadFile, File
import cv2
import numpy as np
import tempfile
import os
from fastapi.middleware.cors import CORSMiddleware

from backend.app.predictor import predict_image, predict_video

app = FastAPI(
    title="Raxs AI Backend",
    version="1.0.0"
)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # We'll tighten this after deployment
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def home():

    return {
        "message": "Raxs AI Backend Running"
    }


@app.post("/predict/image")
async def image_prediction(file: UploadFile = File(...)):

    image_bytes = await file.read()

    np_array = np.frombuffer(image_bytes, np.uint8)

    image = cv2.imdecode(np_array, cv2.IMREAD_COLOR)

    result = predict_image(image)

    return result


@app.post("/predict/video")
async def video_prediction(file: UploadFile = File(...)):
    suffix = os.path.splitext(file.filename)[1]
    with tempfile.NamedTemporaryFile(delete=False, suffix=suffix) as temp:
        temp.write(await file.read())
        temp_path = temp.name
    try:
        result = predict_video(temp_path)
        return result
    finally:
        os.remove(temp_path)