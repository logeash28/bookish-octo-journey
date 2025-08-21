from flask import Flask, request, jsonify
import speech_recognition as sr
import pyttsx3
import os

app = Flask(__name__)

@app.route('/')
def home():
    return "Revo AI Backend Running"

@app.route('/stt', methods=['POST'])
def stt():
    if 'audio' not in request.files:
        return jsonify({'error': 'No audio file provided'}), 400
    audio_file = request.files['audio']
    recognizer = sr.Recognizer()
    with sr.AudioFile(audio_file) as source:
        audio = recognizer.record(source)
    text = recognizer.recognize_google(audio)
    return jsonify({'text': text})

@app.route('/tts', methods=['POST'])
def tts():
    data = request.json
    text = data.get('text', '')
    engine = pyttsx3.init()
    engine.save_to_file(text, 'response.mp3')
    engine.runAndWait()
    return jsonify({'message': 'TTS complete', 'file': 'response.mp3'})

if __name__ == '__main__':
    app.run(debug=True)
