
from pathlib import Path
import pretty_midi
import json

DATASET_PATH = Path("dataset/maestro/maestro-v2.0.0")

all_notes = []

midi_files = list(DATASET_PATH.rglob("*.midi"))
midi_files += list(DATASET_PATH.rglob("*.mid"))

print("🎹 MelodyAI - Fast Preprocessing")
print("Total MIDI files:", len(midi_files))

for index, file in enumerate(midi_files):

    try:
        midi = pretty_midi.PrettyMIDI(str(file))

        for instrument in midi.instruments:
            for n in instrument.notes:
                all_notes.append(str(n.pitch))

        if (index + 1) % 50 == 0:
            print(f"Processed {index + 1}/{len(midi_files)} files")

    except Exception as error:
        print("Skipped:", file.name)

with open("notes.json", "w") as output:
    json.dump(all_notes, output)

print("\nPreprocessing completed!")
print("Total notes:", len(all_notes))
print("Saved as notes.json")
