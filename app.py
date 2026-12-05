
from flask import Flask, jsonify, send_file, request
from flask_cors import CORS
import tensorflow as tf
import numpy as np
import pretty_midi
import json
import random
import io
import wave

app = Flask(__name__)
CORS(app)

print("Loading ISAI AI model...")

# Load trained model
model = tf.keras.models.load_model("melody_model.keras")

# Load training notes
with open("notes.json", "r") as file:
    notes = json.load(file)

notes = [
    int(note)
    for note in notes
    if 0 <= int(note) <= 127
]

print("ISAI model loaded successfully!")


@app.route("/")
def home():
    return jsonify({
        "message": "Welcome to ISAI AI Music Studio!"
    })


@app.route("/generate", methods=["POST"])
def generate_music():

    # Receive selected mood from frontend
    data = request.get_json(silent=True) or {}
    mood = data.get("mood", "Peaceful Piano")

    print("Selected mood:", mood)

    sequence_length = 50

    start_index = random.randint(
        0, len(notes) - sequence_length
    )

    pattern = notes[
        start_index:start_index + sequence_length
    ]

    generated_notes = []

    # Generate notes using probability sampling
    for _ in range(300):

        input_data = np.array([
            pattern[-sequence_length:]
        ])

        prediction = model.predict(
            input_data,
            verbose=0
        )[0]

        # Make probabilities numerically safe
        prediction = np.asarray(
            prediction,
            dtype=np.float64
        )

        prediction = np.maximum(
            prediction,
            1e-12
        )

        prediction = prediction / np.sum(prediction)

        # Select notes based on probability
        next_note = int(
            np.random.choice(
                np.arange(48, 85),
                p=prediction[48:85] / np.sum(prediction[48:85])
            )
        )

        generated_notes.append(next_note)
        pattern.append(next_note)

    # Create MIDI music
    midi = pretty_midi.PrettyMIDI()

    instrument = pretty_midi.Instrument(
        program=0
    )

    current_time = 0.0

    for pitch in generated_notes:

        note = pretty_midi.Note(
            velocity=90,
            pitch=pitch,
            start=current_time,
            end=current_time + 0.3
        )

        instrument.notes.append(note)
        current_time += random.choice([0.3, 0.4, 0.5])

    midi.instruments.append(instrument)

    # Convert MIDI into WAV audio
    audio = midi.synthesize(fs=44100)

    audio = np.clip(audio, -1, 1)

    audio = (
        audio * 32767
    ).astype(np.int16)

    audio_buffer = io.BytesIO()

    with wave.open(audio_buffer, "wb") as wav:

        wav.setnchannels(1)
        wav.setsampwidth(2)
        wav.setframerate(44100)

        wav.writeframes(audio.tobytes())

    audio_buffer.seek(0)

    return send_file(
        audio_buffer,
        mimetype="audio/wav",
        as_attachment=True,
        download_name="ISAI_music.wav"
    )


if __name__ == "__main__":

    app.run(
        debug=True,
        port=5000
    )
