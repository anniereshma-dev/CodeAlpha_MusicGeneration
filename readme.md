
# 🎵 ISAI – AI Music Generation System

### Let AI Speak Through Music

ISAI is an AI-powered music generation web application that creates piano melodies using a trained deep learning model. It combines a Python-based AI model with a Flask backend and a web-based frontend to generate and play music.

## ✨ Features

- AI-powered piano melody generation
- Multiple mood selection options
- Deep learning-based music generation
- Real-time music generation through a web interface
- Audio playback directly in the browser
- Download generated music as WAV audio
- Simple and user-friendly interface

## 🛠️ Technologies Used

### Frontend
- HTML
- CSS
- JavaScript

### Backend
- Python
- Flask
- Flask-CORS

### AI / Machine Learning
- TensorFlow
- NumPy
- PrettyMIDI

### Dataset
- MAESTRO Dataset

## 🧠 How It Works

1. MIDI files from the MAESTRO dataset are processed to extract musical notes.
2. The extracted notes are stored in a JSON file.
3. An LSTM-based deep learning model is trained on the note sequences.
4. The trained model predicts new musical notes.
5. PrettyMIDI converts the generated notes into MIDI data.
6. The generated music is converted into WAV audio.
7. Flask sends the audio to the frontend.
8. Users can listen to and download their generated music.

## 📂 Project Structure

```text
CodeAlpha_MusicGeneration/
│
├── dataset/
│   └── maestro/
│       └── maestro-v2.0.0/
│
├── preprocess.py
├── notes.json
├── train.py
├── melody_model.keras
├── generate.py
├── app.py
│
├── index.html
├── style.css
├── script.js
│
├── ISAI_generated_music.mid
├── ISAI_generated_music.wav
│
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Navigate to the Project Folder

```bash
cd CodeAlpha_MusicGeneration
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

**Windows PowerShell:**

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install Required Libraries

```bash
pip install tensorflow flask flask-cors numpy pretty_midi
```

### 6. Run the Flask Backend

```bash
python app.py
```

### 7. Open the Frontend

Open `index.html` in your web browser.

Make sure the Flask server is running before generating music.

## 🚀 Future Improvements

- Generate different musical styles based on selected moods.
- Improve melody quality and musical structure.
- Add multiple instruments.
- Generate longer musical compositions.
- Improve rhythm and harmony generation.

## 👩‍💻 Developed By

**Annie Reshma R.**

Artificial Intelligence and Machine Learning Student

**Project:** CodeAlpha AI Internship – AI Music Generation

## ❤️ Acknowledgement

Developed as part of the CodeAlpha Artificial Intelligence Internship.

---

**ISAI – Let AI Speak Through Music.** 🎶
