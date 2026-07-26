from pathlib import Path
import cv2
import numpy as np
from tensorflow.keras.models import load_model


MODEL_PATH = Path(__file__).parent.parent / "models" / "final_model.keras"

IMG_HEIGHT = 224
IMG_WIDTH = 224

model = load_model(MODEL_PATH)

def preprocess_image(img_array):
    img = cv2.resize(img_array, (IMG_WIDTH, IMG_HEIGHT))
    img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    img = img.astype(np.float32) / 255.0
    img = np.expand_dims(img, axis=0)
    return img

def predict_image(img_array):
    processed_img = preprocess_image(img_array)
    prediction = float(model.predict(processed_img, verbose=0)[0][0])
    label = "Nude" if prediction > 0.5 else "Safe"
    confidence = prediction if prediction > 0.5 else 1 - prediction
    return {
        "class": label,
        "confidence": round(confidence * 100, 2),
        "prediction": prediction,
        "is_nude": prediction > 0.5
    }

def predict_video(video_path, frame_interval=10, threshold=0.2):
    cap = cv2.VideoCapture(video_path)
    if not cap.isOpened():
        return {
            "error": "Could not open video file."
        }

    total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    fps = cap.get(cv2.CAP_PROP_FPS)

    analyzed = 0
    nude_frames = 0

    frame_predictions = []

    frame_number = 0

    while True:

        ret, frame = cap.read()

        if not ret:
            break

        frame_number += 1

        if frame_number % frame_interval != 0:
            continue

        analyzed += 1

        result = predict_image(frame)

        frame_predictions.append({
            "frame": frame_number,
            "prediction": result["prediction"],
            "class": result["class"],
            "confidence": result["confidence"]
        })

        if result["is_nude"]:
            nude_frames += 1

    cap.release()

    nude_ratio = nude_frames / max(analyzed, 1)

    final_class = "Nude" if nude_ratio > threshold else "Safe"

    return {

        "class": final_class,

        "nude_ratio": round(nude_ratio, 3),

        "frames_analyzed": analyzed,

        "nude_frames": nude_frames,

        "total_frames": total_frames,

        "frame_predictions": frame_predictions
    }


if __name__ == "__main__":

    print("\nBackend Predictor Ready ✅")