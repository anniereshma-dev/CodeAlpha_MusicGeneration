import json
import numpy as np
import tensorflow as tf
import pretty_midi
import random
import wave

print("ISAI - AI Music Generation")

# Load trained model
model = tf.keras.models.load_model("melody_model.keras")

# Load notes dataset
with open("notes.json", "r") as file:
    notes = json.load(file)

notes = [int(note) for note in notes if 0 <= int(note) <= 127]

# Starting sequence
sequence_length = 50
start_index = random.randint(0, len(notes) - sequence_length)

pattern = notes[start_index:start_index + sequence_length]

generated_notes = []

print("Generating music...")

# Generate 300 notes
for _ in range(300):

    input_data = np.array([pattern[-sequence_length:]])

    prediction = model.predict(input_data, verbose=0)[0]

    next_note = int(np.argmax(prediction))

    generated_notes.append(next_note)

    pattern.append(next_note)

# Create MIDI file
midi = pretty_midi.PrettyMIDI()

instrument = pretty_midi.Instrument(program=0)

current_time = 0.0

for pitch in generated_notes:

    note = pretty_midi.Note(
        velocity=90,
        pitch=pitch,
        start=current_time,
        end=current_time + 0.4
    )

    instrument.notes.append(note)

    current_time += 0.4

midi.instruments.append(instrument)

midi.write("ISAI_generated_music.mid")

audio = midi.synthesize(fs=44100)

audio = np.clip(audio, -1, 1)
audio = (audio * 32767).astype(np.int16)

with wave.open("ISAI_generated_music.wav", "wb") as wav:
    wav.setnchannels(1)
    wav.setsampwidth(2)
    wav.setframerate(44100)
    wav.writeframes(audio.tobytes())

print("Music generated successfully!")
print("Saved as ISAI_generated_music.mid")
print("Saved as ISAI_generated_music.wav")