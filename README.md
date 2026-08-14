# Final Project: Emotion Detection Web Application

An AI-based web application built with **Python**, **Flask**, and **IBM Watson NLP library** that analyzes customer feedback and text statements to determine emotion scores and identify the dominant emotion.

---

## 📌 Project Overview

This project provides a web interface where users can enter text to receive a real-time emotion analysis. The backend communicates with the Watson NLP Emotion Detection service to evaluate text across five primary emotions:
* **Anger**
* **Disgust**
* **Fear**
* **Joy**
* **Sadness**

It processes the scores and returns both the detailed breakdown and the **dominant emotion**.

---

## 🚀 Features

* **Watson NLP Integration:** Sends requests to the Watson NLP API to fetch emotion predictions.
* **Flask Web Deployment:** Serves a dynamic user interface on local server port `5000`.
* **Error Handling:** Gracefully handles status code `400` errors and empty/blank user inputs by displaying appropriate error messages (`Invalid text! Please try again!`).
* **Unit Testing:** Verified using Python's built-in `unittest` framework (`test_emotion_detection.py`).
* **Static Code Analysis:** Formatted to comply with **PEP8** standards, achieving a `10.00/10` score on `pylint`.

---

## 🛠️ Project Structure

```text
EmotionDetection/
│
├── EmotionDetection/
│   ├── __init__.py            # Package initialization
│   └── emotion_detection.py   # Watson NLP API integration & logic
│
├── templates/
│   └── index.html             # Web Application Frontend
│
├── static/
│   └── mywebscript.js         # JavaScript frontend interaction
│
├── server.py                  # Flask web server & route handlers
├── test_emotion_detection.py  # Unit tests
└── README.md                  # Project documentation
