# 🎤 Voice-Controlled Notes App

## 💡 Overview
The **Voice-Controlled Notes App** is an offline Python application that lets users create notes using their voice.

It converts speech to text in real time and automatically saves every note with a timestamp — functioning like a personal voice notebook.

This project demonstrates how speech recognition systems work **without any cloud services or APIs**.

---

## 🚀 Features

### 🎙 Voice-to-Text Notes
- Speak naturally to create notes
- Converts speech into written text

### 💾 Automatic Saving
- Every note is saved with a timestamp
- Stored locally in a text file

### 📓 View Notes
- Display all saved notes in the terminal

### 🌐 Fully Offline
- Uses Vosk speech recognition
- No internet or external APIs required

---

## 🧠 Concepts & Technologies Used
- Python
- Offline speech recognition (Vosk)
- Audio input streaming
- Real-time data processing
- File storage & timestamps
- CLI menu-driven apps

---

## 📦 Installation

### 1️⃣ Install dependencies
```bash
pip install vosk sounddevice
