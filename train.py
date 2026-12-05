import json
import numpy as np
import tensorflow as tf
from tensorflow.keras import layers, models

print("🎹 MelodyAI - Model Training Started!")

# Load notes
with open("notes.json", "r") as file:
    notes = json.load(file)

notes = [int(note) for note in notes if 0 <= int(note) <= 127]

print("Total notes loaded:", len(notes))

# Prepare sequences
sequence_length = 50
step = 5

sequences = []
targets = []

for i in range(0, len(notes) - sequence_length, step):
    sequences.append(notes[i:i + sequence_length])
    targets.append(notes[i + sequence_length])

# Limit training data
sequences = sequences[:100000]
targets = targets[:100000]

X = np.array(sequences, dtype=np.int32)
y = np.array(targets, dtype=np.int32)

print("Training samples:", len(X))

# Build LSTM model
model = models.Sequential([
    layers.Input(shape=(sequence_length,)),
    layers.Embedding(input_dim=128, output_dim=64),
    layers.LSTM(128),
    layers.Dense(128, activation="softmax")
])

model.compile(
    optimizer="adam",
    loss="sparse_categorical_crossentropy",
    metrics=["accuracy"]
)

model.summary()

# Train model
model.fit(
    X,
    y,
    epochs=10,
    batch_size=64,
    validation_split=0.1
)

# Save model
model.save("melody_model.keras")

print("Training completed!")
print("Model saved as melody_model.keras")