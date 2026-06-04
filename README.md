# codealpha_tasks

This repository contains 3 tasks, each located in a separate folder.

## 1. Chatbot for FAQs
A chat-based web application (built with Streamlit) designed to answer frequently asked questions.
- **Folder:** `Chatbot for FAQs`
- **Technologies:** Python, Streamlit, NLTK, Scikit-learn
- **How it works:** It loads predefined questions and answers from a `faqs.json` file. When you type a question, it uses NLTK (Natural Language Toolkit) to process your text by breaking it into words, making everything lowercase, and removing punctuation and stop words. It then uses scikit-learn to convert both your question and the known FAQs into mathematical representations (TF-IDF vectors) and compares them (using Cosine Similarity). It finds the closest matching question from its database and replies with the corresponding answer.

## 2. Language Translation Tool
A web application (built with Streamlit) that translates text from one language to another and reads it out loud to you.
- **Folder:** `Language Translation Tool`
- **Technologies:** Python, Streamlit, deep-translator, gTTS
- **How it works:** You select a source language (or set it to auto-detect) and a target language, then type in your text. It uses the `deep-translator` package to connect to Google Translate in the background and translate your text. Once translated, it uses `gTTS` (Google Text-to-Speech) to instantly generate an audio file (.mp3) of the translated text, which you can play right there in your browser to hear the correct pronunciation.

## 3. Object Detection and Tracking
A Python script that performs real-time computer vision by recognizing and tracking objects through a camera.
- **Folder:** `Object Detection and Tracking`
- **Technologies:** Python, Ultralytics (YOLO), OpenCV
- **How it works:** It uses OpenCV to turn on your computer's webcam (or read a video file) and capture video frame by frame. It feeds each frame into YOLOv8 (You Only Look Once), a state-of-the-art machine learning model for object detection. It specifically uses the "nano" model (`yolov8n.pt`), which is very fast and suitable for live video. It also tracks the recognized objects as they move across the screen (using the ByteTrack algorithm) and draws boxes and labels around them in the live video feed.
