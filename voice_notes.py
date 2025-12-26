import vosk
import sounddevice as sd
import json
import queue
from datetime import datetime

MODEL_PATH = "vosk-model-small-en-us-0.15"
NOTES_FILE = "notes.txt"

q = queue.Queue()

def callback(indata, frames, time, status):
    q.put(bytes(indata))

def record_note():
    model = vosk.Model(MODEL_PATH)
    rec = vosk.KaldiRecognizer(model, 16000)

    print("🎤 Speak your note... (Press Ctrl+C to stop)")
    with sd.RawInputStream(samplerate=16000, blocksize=8000, dtype='int16',
                           channels=1, callback=callback):
        try:
            while True:
                data = q.get()
                if rec.AcceptWaveform(data):
                    result = json.loads(rec.Result())
                    text = result.get("text", "")
                    if text:
                        save_note(text)
                        print("📝 Saved:", text)
        except KeyboardInterrupt:
            print("\nStopped recording.")

def save_note(text):
    with open(NOTES_FILE, "a", encoding="utf-8") as f:
        f.write(f"[{datetime.now()}] {text}\n")

def view_notes():
    try:
        with open(NOTES_FILE, "r", encoding="utf-8") as f:
            print("\n📓 Your Notes:\n")
            print(f.read())
    except:
        print("No notes yet.")

def main():
    print("🎤 Voice Notes App")
    while True:
        print("\n1. Record Note")
        print("2. View Notes")
        print("3. Exit")

        choice = input("Choose: ")
        if choice == "1":
            record_note()
        elif choice == "2":
            view_notes()
        elif choice == "3":
            break
        else:
            print("Invalid option.")

if __name__ == "__main__":
    main()
