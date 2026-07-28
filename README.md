# Raxs AI - AI Powered Content Moderation System

Raxs AI is an AI-powered content moderation system that detects inappropriate (NSFW) content in both images and videos. The application analyzes uploaded images directly and processes videos frame by frame to determine whether the content is appropriate or inappropriate.

This project was developed as our **5th Semester Major Project** to understand the complete workflow of building an AI application—from collecting data and training a model to deploying it through a user-friendly interface.

---
# Project Demo

🎥 **Working Video**

> Drive Link: **(https://drive.google.com/file/d/1y2iEu0kL1osQsPN5nMQUCEy_10V0gnoy/view?usp=sharing)**

---

# About the Project

Most AI projects stop after training a model, but we wanted to build a complete application that people could actually use.

For this project, we:
- Collected and prepared our own dataset of nearly **3000 images**.
- Performed data cleaning and preprocessing.
- Trained a TensorFlow deep learning model.
- Built REST APIs using FastAPI for model inference.
- Designed a simple Streamlit interface for users.
- Connected the frontend with the backend to make the entire system work as a complete application.

This project helped us understand the complete AI development pipeline—from data preparation to deployment.

---
# Features

- Detects inappropriate content in images.
- Analyzes videos frame by frame.
- Displays prediction with confidence score.
- Simple and user-friendly interface.
- Upload images and videos directly from the browser.
- REST APIs built with FastAPI.
- Download prediction results as JSON.

---

# How to Use
### Image Analysis
1. Open the application.
2. Select **Image Analysis**.
3. Upload an image.
4. Click **Analyze**.
5. View the prediction and confidence score.
---
### Video Analysis

1. Select **Video Analysis**.
2. Upload a video.
3. The application extracts frames from the video.
4. Each frame is analyzed by the AI model.
5. The final prediction and analysis are displayed.

---

# Tech Stack

### Backend
- FastAPI
- TensorFlow
- OpenCV
- Uvicorn

### Frontend
- Streamlit

### Language
- Python

---

# Project Structure

```text
Raxs_Ai/
│
├── backend/
│   ├── app/
│   ├── models/
│   ├── requirements.txt
│   └── ...
│
├── frontend/
│   ├── app.py
│   ├── requirements.txt
│   └── ...
│
├── .gitignore
└── README.md
```

# Authors
- Nitin , Radhika , Pawan , Radhika

**Chandigarh Engineering College**
**B.Tech Computer Science Engineering**
---

## Note
This project was developed purely for educational purposes as part of our fifth-semester major project. The model predictions are based on the trained dataset and may not always be accurate in every real-world scenario.
